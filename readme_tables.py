"""Print the README's tables (markdown/HTML) from compare.csv, not_reproduced.csv and replay.COLUMNS.
Run replay.py first."""
import csv
from pathlib import Path

import replay

HERE = Path(__file__).resolve().parent
cells = {}
for name in ("compare.csv", "not_reproduced.csv"):
    for r in csv.DictReader(open(HERE / name, encoding="utf-8")):
        r["ok"] = name == "compare.csv"
        cells[(r["sheet"], r["metal"], int(r["row"]))] = r


def shown(r):
    g = float(r["generated"])
    return (r["published"], f"{g:.2f}") if r["ok"] else (r["published"], f"{g:.3f}*")


def wide(sheet, metals, rows):
    out = ["<table>", "<tr><th rowspan=\"2\">row</th><th rowspan=\"2\">sample</th>"
           + "".join(f"<th colspan=\"2\">{m}</th>" for m in metals) + "</tr>",
           "<tr>" + "<th>published</th><th>generated</th>" * len(metals) + "</tr>"]
    for row in rows:
        if row is None:
            out.append(f"<tr><td colspan=\"{2 + 2 * len(metals)}\">rows omitted; see compare.csv</td></tr>")
            continue
        sample = next(cells[(sheet, m, row)]["sample"] for m in metals if (sheet, m, row) in cells)
        tds = "".join("<td>{}</td><td>{}</td>".format(*shown(cells[(sheet, m, row)])) for m in metals)
        out.append(f"<tr><td>{row}</td><td>{sample}</td>{tds}</tr>")
    out.append("</table>")
    return "\n".join(out)


METALS4 = ["Fe (μg/g)", "Mg (μg/g)", "Pb (ng/g)", "Cd (ng/g)"]
print("**PLASMA C.MYDAS**\n")
print(wide("PLASMA C.MYDAS", METALS4, [12, 13, 14, None, 54, 55, 56]))
print("\n**PLASMA L.OLIVACEA**\n")
print(wide("PLASMA L.OLIVACEA", METALS4, [42, 43, 44, None, 96, 97, 98]))
print("\n**ERITHROCYTES sheets** (first three cells of each segment)\n")
print("| sheet | column | rows | draws | published | generated |")
print("|---|---|---|---|---|---|")
for label, (sheet, metal, seed, mean, sd, segs) in replay.COLUMNS.items():
    if not sheet.startswith("ERITHROCYTES"):
        continue
    for r0, r1, k0, st in segs:
        rs = list(range(r0, min(r1, r0 + 2) + 1))
        pubs = ", ".join(shown(cells[(sheet, metal, r)])[0] for r in rs)
        gens = ", ".join(shown(cells[(sheet, metal, r)])[1] for r in rs)
        print(f"| {sheet} | {metal} | {rs[0]}-{rs[-1]} | {k0}-{k0 + st * (rs[-1] - r0)} | {pubs} | {gens} |")

print("\n**Blocks by seed**\n")
print("| seed | generator | segments | cells reproduced | cells examined | draws used | where (sheet, column: rows) |")
print("|---|---|---|---|---|---|---|")
tot = [0, 0, 0]
for label, (sheet, metal, seed, mean, sd, segs) in sorted(replay.COLUMNS.items(), key=lambda kv: kv[1][2]):
    rep = sum(1 for k, r in cells.items() if k[0] == sheet and k[1] == metal and r["ok"])
    allc = sum(1 for k in cells if k[0] == sheet and k[1] == metal)
    draws = sorted({k0 + st * (r - r0) for r0, r1, k0, st in segs for r in range(r0, r1 + 1)})
    ranges, start = [], draws[0]
    for a, b in zip(draws, draws[1:] + [None]):
        if b != a + 1:
            ranges.append(f"{start}-{a}" if a != start else f"{a}")
            start = b
    rows = ", ".join(f"{r0}-{r1}" for r0, r1, k0, st in segs)
    print(f"| {seed} | NumPy legacy `normal` | {len(segs)} | {rep} | {allc} | {', '.join(ranges)} | "
          f"{sheet}, {metal}: {rows} |")
    tot[0] += len(segs); tot[1] += rep; tot[2] += allc
print(f"| **total** | | {tot[0]} | {tot[1]} | {tot[2]} | | |")

print("\n**Figure 3 compared with Dataset.xlsx**\n")
print("| panel | bars | bars with reproduced cells | bar top and cap within 1.5 px of the sheet's mean and mean + SE | largest difference (px) | 1 px |")
print("|---|---|---|---|---|---|")
fr = list(csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8")))
for panel in dict.fromkeys(r["panel"] for r in fr):
    rs = [r for r in fr if r["panel"] == panel]
    ok = sum(abs(float(r["bar_diff_px"])) <= 1.5 and abs(float(r["cap_diff_px"])) <= 1.5 for r in rs)
    big = max(max(abs(float(r["bar_diff_px"])), abs(float(r["cap_diff_px"]))) for r in rs)
    unit = rs[0]["metal"].split()[1].strip("()")
    print(f"| Fig. {rs[0]['figure']} {panel} | {len(rs)} | {sum(int(r['reproduced_cells']) > 0 for r in rs)} | "
          f"{ok} of {len(rs)} | {big:.1f} | {rs[0]['one_pixel']} {unit} |")
