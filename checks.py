"""Consistency checks on Dataset.xlsx (transcribed in dataset.csv). Run replay.py first: checks 3-5
read compare.csv and not_reproduced.csv, and check 10 reads figure_comparison.csv (make_overlays.py).

Each numbered block prints one observation used in the README.
"""
import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

import replay

HERE = Path(__file__).resolve().parent
METALS = ["Zn (μg/g)", "Fe (μg/g)", "Cu (μg/g)", "Mg (μg/g)", "Pb (ng/g)", "Cd (ng/g)"]
LETTER = dict(zip(METALS, "BCDEFG"))
SHEETS = ["ERITHROCYTES C.MYDAS", "ERITHROCYTES L.OLIVACEA", "PLASMA C.MYDAS", "PLASMA L.OLIVACEA"]

rows = list(csv.DictReader(open(HERE / "dataset.csv", encoding="utf-8")))
text = {(r["sheet"], m, int(r["row"])): r[m] for r in rows for m in METALS}
value = {k: float(v) for k, v in text.items()}


def col(sheet, metal, group=None):
    return np.array([float(r[metal]) for r in rows if r["sheet"] == sheet and (group is None or r["group"] == group)])


def decimals(t):
    return len(t.split(".")[1]) if "." in t else 0


def short(t):            # written with 1-3 decimals (a long repr such as 29.250000000000004 is not)
    return 1 <= decimals(t) <= 3


def segment_cells(label):
    sheet, metal, seed, mean, sd, segs = replay.COLUMNS[label]
    out = []
    for r0, r1, k0, st in segs:
        out += [(r, k0 + st * (r - r0)) for r in range(r0, r1 + 1)]
    return out


def stream(seed, n=200):
    return np.random.RandomState(seed).standard_normal(n)


print("1. Transcription. dataset.csv against the screen's replay kit (rngdetect_replay_kit/published_values.csv):")
kit = HERE / "rngdetect_replay_kit" / "published_values.csv"
if kit.exists():
    n = bad = 0
    for r in csv.DictReader(open(kit, encoding="utf-8")):
        m = re.match(r".*\[(.+)\] ([A-G])(\d+)", r["location"])
        sheet, letter, row = m.group(1), m.group(2), int(m.group(3))
        metal = METALS["BCDEFG".index(letter)]
        n += 1
        bad += abs(value[(sheet, metal, row)] - float(r["published"])) > 1e-9
    print(f"   {n} kit values, {bad} differ from dataset.csv")
else:
    print("   (kit folder not present)")

print("\n2. Precision. Cells written with 1-3 decimals ('short') against full-precision cells, by sheet,")
print("   in the rows of the reproduced segments and in the other rows:")
seg_rows = {}
for label, (sheet, metal, *_rest) in replay.COLUMNS.items():
    for r, k in segment_cells(label):
        seg_rows.setdefault(sheet, set()).add(r)
for sheet in SHEETS:
    rs = seg_rows[sheet]
    parts = []
    for metal in METALS:
        cells_in = [text[(sheet, metal, r)] for r in sorted(rs)]
        cells_out = [t for (s, m, r), t in text.items() if s == sheet and m == metal and r not in rs]
        parts.append(f"{metal.split()[0]} {sum(map(short, cells_in))}/{len(cells_in)} | "
                     f"{sum(map(short, cells_out))}/{len(cells_out)}")
    print(f"   {sheet} (segment rows {min(rs)}-{max(rs)} | other rows): " + "; ".join(parts))

print("\n3. Chance level. The same constants and the same row-to-draw maps, with the streams of seeds")
print("   1000-1999 instead of each column's seed, reproduce on average this many cells per column:")
tot_true = 0
nulls = []
for label, (sheet, metal, seed, mean, sd, segs) in replay.COLUMNS.items():
    cells = segment_cells(label)
    true = sum(abs(round(mean + sd * stream(seed)[k], 2) - value[(sheet, metal, r)]) < 1e-9 for r, k in cells)
    null = []
    for s in range(1000, 2000):
        z = stream(s, 80)
        null.append(sum(abs(round(mean + sd * z[k], 2) - value[(sheet, metal, r)]) < 1e-9 for r, k in cells))
    tot_true += true
    nulls.append(np.mean(null))
    print(f"   {label}: {true} cells with seed {seed}; other seeds mean {np.mean(null):.3f}, max {max(null)}")
print(f"   total {tot_true} cells; other seeds {sum(nulls):.2f} per seed on average")

print("\n4. The 190 non-matching cells inside the segments (not_reproduced.csv), compared with the draw at")
print("   their own position:")
other = list(csv.DictReader(open(HERE / "not_reproduced.csv", encoding="utf-8")))


def classify(pub, gen):
    d = round(pub - round(gen, 2), 2)
    if gen < 0 < pub:
        return "negative draw, positive cell"
    if d != 0 and abs(d - round(d)) < 1e-9:
        return "whole-number difference (decimals kept)"
    if abs(pub - gen) < 1:
        return "within 1 unit"
    return "other"


kinds = {}
for r in other:
    kinds.setdefault(classify(float(r["published"]), float(r["generated"])), []).append(r)
for kind, rs in kinds.items():
    print(f"   {kind}: {len(rs)}")
whole = kinds.get("whole-number difference (decimals kept)", [])
diffs = sorted({round(float(r["published"]) - round(float(r["generated"]), 2)) for r in whole})
print(f"   whole-number differences seen: {diffs}")
by_label = {}
for r in whole:
    by_label[r["column"]] = by_label.get(r["column"], 0) + 1
print(f"   by column: {by_label}")
# chance rate: the same test against the draw five positions further on
n_null = n_tot = 0
for label, (sheet, metal, seed, mean, sd, segs) in replay.COLUMNS.items():
    z = stream(seed)
    for r, k in segment_cells(label):
        pub = value[(sheet, metal, r)]
        if abs(round(mean + sd * z[k], 2) - pub) < 1e-9:
            continue
        n_tot += 1
        n_null += classify(pub, mean + sd * z[k + 5]) == "whole-number difference (decimals kept)"
print(f"   against the draw 5 positions later instead: {n_null} of {n_tot} cells show a whole-number difference")
near = kinds.get("within 1 unit", [])
by_label = {}
for r in near:
    by_label[r["column"]] = by_label.get(r["column"], 0) + 1
print(f"   within 1 unit, by column: {by_label}")

print("\n5. Out-of-place matches. Short cells of the 12 columns outside the claimed cells that equal a draw")
print("   (positions 0-199) of the column's own seed and constants, against the same search with seed + 1000:")
claimed = {(r["sheet"], r["metal"], int(r["row"])) for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}
tot = tot_null = 0
for label, (sheet, metal, seed, mean, sd, segs) in replay.COLUMNS.items():
    cells = [(r, v) for (s, m, r), v in value.items() if s == sheet and m == metal
             and short(text[(s, m, r)]) and (s, m, r) not in claimed]
    g = np.round(mean + sd * stream(seed), 2)
    g0 = np.round(mean + sd * stream(seed + 1000), 2)
    hits = [(r, int(np.where(np.abs(g - v) < 1e-9)[0][0])) for r, v in cells if np.any(np.abs(g - v) < 1e-9)]
    nh = sum(np.any(np.abs(g0 - v) < 1e-9) for r, v in cells)
    tot += len(hits)
    tot_null += nh
    if hits:
        print(f"   {label}: {len(hits)} of {len(cells)} (row:draw {' '.join(f'{r}:{k}' for r, k in hits)}); "
              f"seed + 1000: {nh}")
print(f"   total {tot}; with seed + 1000: {tot_null}")

print("\n6. Two versions of the L. olivacea plasma samples. The 'males and females' sheet repeats samples 1-37 of")
print("   PLASMA L.OLIVACEA (females = samples 1-19, males = 20-37); cells that differ:")
pl = {int(r["sample"]): r for r in rows if r["sheet"] == "PLASMA L.OLIVACEA"}
mf = [r for r in rows if r["sheet"] == "males and females"]
ndiff = 0
for r in mf:
    s = int(r["sample"]) + (19 if r["group"] == "Males LO" else 0)
    for m in METALS:
        if r[m] != pl[s][m]:
            ndiff += 1
            print(f"   sample {s} ({r['group']} {r['sample']}) {m}: sexes sheet {r[m]}, plasma sheet row "
                  f"{pl[s]['row']} {pl[s][m]}")
print(f"   {ndiff} cells differ")

print("\n7. Table 2 (mean ± SE, μg/g; Cd and Pb converted from ng/g) recomputed from the 'males and females' sheet")
print("   and from PLASMA L.OLIVACEA samples 1-19 / 20-37:")
T2 = {"Females LO": {"Mg": "725.9 ± 39.83", "Fe": "22.82 ± 2.595", "Zn": "15.45 ± 3.204", "Cu": "4.445 ± 0.309",
                     "Cd": "0.828 ± 0.079", "Pb": "0.091 ± 0.004"},
      "Males LO": {"Mg": "740.5 ± 23.60", "Fe": "13.14 ± 1.636", "Zn": "8.241 ± 1.482", "Cu": "4.695 ± 0.420",
                   "Cd": "0.671 ± 0.065", "Pb": "0.166 ± 0.009"}}
t2_counts = [0, 0]
for grp, samples in (("Females LO", range(1, 20)), ("Males LO", range(20, 38))):
    for m in ["Mg (μg/g)", "Fe (μg/g)", "Zn (μg/g)", "Cu (μg/g)", "Cd (ng/g)", "Pb (ng/g)"]:
        f = 1000.0 if "ng" in m else 1.0
        a = col("males and females", m, grp) / f
        b = np.array([float(pl[s][m]) for s in samples]) / f
        se = lambda x: x.std(ddof=1) / np.sqrt(len(x))  # noqa: E731
        pm, ps = T2[grp][m.split()[0]].split(" ± ")
        unit = lambda t: 10.0 ** -decimals(t)  # noqa: E731
        ok_m = abs(a.mean() - float(pm)) <= unit(pm) + 1e-12
        ok_s = abs(se(a) - float(ps)) <= unit(ps) + 1e-12
        t2_counts[0] += ok_m; t2_counts[1] += ok_s
        print(f"   {grp} {m.split()[0]}: published {T2[grp][m.split()[0]]}; sexes sheet {a.mean():.4g} ± {se(a):.4g}; "
              f"plasma sheet {b.mean():.4g} ± {se(b):.4g}; sexes sheet within one unit of the last printed digit: "
              f"mean {'yes' if ok_m else 'no'}, SE {'yes' if ok_s else 'no'}")
print(f"   sexes sheet within one unit of the last printed digit: {t2_counts[0]} of 12 means, {t2_counts[1]} of 12 SEs")
print("   Results text: Fe females '22.82 ± 2.591'; Pb males '0.166 ± 0.019'.")

print("\n8. Table S2 p-values recomputed from the sheets (t: Student's t-test; MW: Mann-Whitney):")
S2 = [("cell concentrates, C. mydas vs L. olivacea", "ERITHROCYTES C.MYDAS", "ERITHROCYTES L.OLIVACEA",
       {"Mg": "0.119 (a)", "Fe": "0.065 (a)", "Zn": "0.003 (a)", "Cu": "<0.001 (a)", "Cd": "<0.001 (a)", "Pb": "0.635 (b)"}),
      ("plasma, C. mydas vs L. olivacea", "PLASMA C.MYDAS", "PLASMA L.OLIVACEA",
       {"Mg": "0.334 (a)", "Fe": "<0.001 (a)", "Zn": "<0.001 (a)", "Cu": "<0.001 (a)", "Cd": "<0.001 (b)", "Pb": "0.062 (b)"}),
      ("C. mydas, cell concentrates vs plasma", "ERITHROCYTES C.MYDAS", "PLASMA C.MYDAS",
       {"Mg": "<0.001 (a)", "Fe": "<0.001 (a)", "Zn": "0.004 (a)", "Cu": "<0.001 (a)", "Cd": "0.001 (a)", "Pb": "0.013 (a)"}),
      ("L. olivacea, cell concentrates vs plasma", "ERITHROCYTES L.OLIVACEA", "PLASMA L.OLIVACEA",
       {"Mg": "<0.001 (a)", "Fe": "<0.001 (a)", "Zn": "<0.001 (a)", "Cu": "<0.001 (a)", "Cd": "<0.001 (b)", "Pb": "<0.001 (b)"}),
      ("plasma L. olivacea, males vs females", ("males and females", "Males LO"), ("males and females", "Females LO"),
       {"Mg": "0.714 (a)", "Fe": "<0.001 (b)", "Zn": "0.095 (b)", "Cu": "0.641 (a)", "Cd": "0.189 (a)", "Pb": "<0.001 (a)"})]
for name, s1, s2, pub in S2:
    parts = []
    for m in METALS:
        x = col(*s1, m) if isinstance(s1, tuple) else col(s1, m)
        y = col(*s2, m) if isinstance(s2, tuple) else col(s2, m)
        x = col(s1[0], m, s1[1]) if isinstance(s1, tuple) else x
        y = col(s2[0], m, s2[1]) if isinstance(s2, tuple) else y
        t = stats.ttest_ind(x, y).pvalue
        w = stats.mannwhitneyu(x, y).pvalue
        parts.append(f"{m.split()[0]} pub {pub[m.split()[0]]}: t {t:.3g}, MW {w:.3g}")
    print(f"   {name}: " + "; ".join(parts))

print("\n9. Whole blood (Tables 3, 4, S1; 'considering a hematocrit of 30%'): 0.3 x cell-concentrate mean +")
print("   0.7 x plasma mean from the sheets, against the published means (μg/g; Cd, Pb from ng/g):")
WB = {"C. mydas": {"Mg": "553.3", "Fe": "666.6", "Zn": "34.84", "Cu": "5.401", "Cd": "0.139", "Pb": "0.079"},
      "L. olivacea": {"Mg": "594.2", "Fe": "647.7", "Zn": "27.70", "Cu": "3.997", "Cd": "1.409", "Pb": "0.102"}}
for sp, (e, p) in {"C. mydas": ("ERITHROCYTES C.MYDAS", "PLASMA C.MYDAS"),
                   "L. olivacea": ("ERITHROCYTES L.OLIVACEA", "PLASMA L.OLIVACEA")}.items():
    parts = []
    for m in ["Mg (μg/g)", "Fe (μg/g)", "Zn (μg/g)", "Cu (μg/g)", "Cd (ng/g)", "Pb (ng/g)"]:
        f = 1000.0 if "ng" in m else 1.0
        w = (0.3 * col(e, m).mean() + 0.7 * col(p, m).mean()) / f
        pub = float(WB[sp][m.split()[0]])
        parts.append(f"{m.split()[0]} {w:.4g} (pub {WB[sp][m.split()[0]]}, {100 * (w - pub) / pub:+.2f}%)")
    print(f"   {sp}: " + "; ".join(parts))

print("\n10. Figure 3 against the sheets (figure_comparison.csv, from make_overlays.py):")
fc = HERE / "figure_comparison.csv"
if fc.exists():
    fr = list(csv.DictReader(open(fc, encoding="utf-8")))
    ok = [r for r in fr if abs(float(r["bar_diff_px"])) <= 1.5 and abs(float(r["cap_diff_px"])) <= 1.5]
    print(f"   {len(ok)} of {len(fr)} bars: bar top and error-bar cap within 1.5 px of the sheet mean and mean + SE")
    for r in fr:
        if r not in ok:
            print(f"   off: {r['panel']} {r['matrix']} {r['species']}: bar {r['bar_diff_px']} px, cap {r['cap_diff_px']} px "
                  f"(1 px = {r['one_pixel']} {r['metal'].split()[1]})")
    nrep = sum(int(r["reproduced_cells"]) > 0 for r in fr)
    print(f"   {nrep} of the bars average a column that contains reproduced cells")

print("\n11. Negative draws. Generated values below zero at the claimed segments' positions, and the cells there:")
neg = []
for label, (sheet, metal, seed, mean, sd, segs) in replay.COLUMNS.items():
    z = stream(seed)
    for r, k in segment_cells(label):
        g = mean + sd * z[k]
        if g < 0:
            neg.append(f"{label} row {r} draw {k}: {g:.2f} -> {text[(sheet, metal, r)]}")
print("   " + "\n   ".join(neg))
print(f"   {len(neg)} negative draws; no cell of the sheets is negative: "
      f"{min(value.values()) >= 0} (smallest {min(value.values())})")
print("   Results: 'All the metals were present at detectable concentrations in all the samples analyzed.'")
