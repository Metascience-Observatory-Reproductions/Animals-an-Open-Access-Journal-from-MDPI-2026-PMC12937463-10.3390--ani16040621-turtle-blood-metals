"""Regenerate the Dataset.xlsx cells that equal seeded NumPy normal draws, and compare every cell.

Each column below was drawn with its own seed: np.random.seed(seed); np.random.normal(mean, sd, n),
which in NumPy's legacy RandomState is exactly mean + sd * z for the standard-normal stream z.
A segment maps sheet rows to stream positions (0-based draws after seeding): row r takes draw
first_draw + step * (r - first_row). A cell is reproduced when the generated value rounded to two
decimals equals the published value.

Writes compare.csv (the reproduced cells) and not_reproduced.csv (the other cells of the same
segments) and exits non-zero unless each column reproduces exactly the number of cells listed in
EXPECTED. NumPy only.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# label: (sheet, column, seed, mean, sd, [(first_row, last_row, first_draw, step), ...])
COLUMNS = {
    "ERY-CM-Pb": ("ERITHROCYTES C.MYDAS", "Pb (ng/g)", 7, 48.738, 24.553,
                  [(25, 29, 50, -1), (31, 32, 43, -1), (37, 76, 0, 1)]),
    "ERY-CM-Cd": ("ERITHROCYTES C.MYDAS", "Cd (ng/g)", 42, 280.38, 147.416,
                  [(25, 29, 0, 1), (30, 31, 6, 1), (40, 42, 16, 1), (69, 70, 35, 1)]),
    "ERY-LO-Pb": ("ERITHROCYTES L.OLIVACEA", "Pb (ng/g)", 123, 42.589, 15.555, [(25, 44, 24, 1)]),
    "ERY-LO-Cd": ("ERITHROCYTES L.OLIVACEA", "Cd (ng/g)", 21, 2915.855, 895.957, [(25, 69, 0, 1)]),
    "PLA-CM-Fe": ("PLASMA C.MYDAS", "Fe (μg/g)", 707, 44.596, 13.767, [(12, 56, 0, 1)]),
    "PLA-CM-Mg": ("PLASMA C.MYDAS", "Mg (μg/g)", 0, 699.2398, 136.5498, [(12, 56, 0, 1)]),
    "PLA-CM-Pb": ("PLASMA C.MYDAS", "Pb (ng/g)", 2, 93.7901, 24.3857, [(12, 56, 0, 1)]),
    "PLA-CM-Cd": ("PLASMA C.MYDAS", "Cd (ng/g)", 1, 94.4788, 26.8585, [(12, 56, 0, 1)]),
    "PLA-LO-Fe": ("PLASMA L.OLIVACEA", "Fe (μg/g)", 202, 19.998, 15.893, [(42, 105, 0, 1)]),
    "PLA-LO-Mg": ("PLASMA L.OLIVACEA", "Mg (μg/g)", 404, 718.5146, 114.7372,
                  [(42, 68, 0, 1), (69, 105, 28, 1)]),
    "PLA-LO-Pb": ("PLASMA L.OLIVACEA", "Pb (ng/g)", 505, 129.5426, 58.2338, [(39, 105, 0, 1)]),
    "PLA-LO-Cd": ("PLASMA L.OLIVACEA", "Cd (ng/g)", 606, 756.617, 300.841, [(39, 105, 0, 1)]),
}

# reproduced cells per column (replay.py fails if any count differs)
EXPECTED = {"ERY-CM-Pb": 23, "ERY-CM-Cd": 12, "ERY-LO-Pb": 16, "ERY-LO-Cd": 8, "PLA-CM-Fe": 43,
            "PLA-CM-Mg": 39, "PLA-CM-Pb": 45, "PLA-CM-Cd": 45, "PLA-LO-Fe": 23, "PLA-LO-Mg": 39,
            "PLA-LO-Pb": 45, "PLA-LO-Cd": 38}


def load_dataset():
    cells = {}
    with open(HERE / "dataset.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for col in ("Zn (μg/g)", "Fe (μg/g)", "Cu (μg/g)", "Mg (μg/g)", "Pb (ng/g)", "Cd (ng/g)"):
                cells[(row["sheet"], col, int(row["row"]))] = (row["sample"], row[col])
    return cells


def diff_text(pub, gen):
    d = pub - gen
    return "0" if d == 0 else f"{d:.2e}"


def main():
    cells = load_dataset()
    header = ["column", "sheet", "metal", "row", "sample", "seed", "draw", "published", "generated", "diff"]
    rep_rows, other_rows = [], []
    ok = True
    total_rep = total = 0
    for label, (sheet, col, seed, mean, sd, segments) in COLUMNS.items():
        n_draws = max(max(k0, k0 + st * (r1 - r0)) for r0, r1, k0, st in segments) + 1
        np.random.seed(seed)
        x = np.random.normal(mean, sd, n_draws)          # = mean + sd * standard_normal(n_draws)
        n_rep = n_all = 0
        for r0, r1, k0, st in segments:
            for r in range(r0, r1 + 1):
                k = k0 + st * (r - r0)
                sample, text = cells[(sheet, col, r)]
                pub = float(text)
                gen = float(x[k])
                row = [label, sheet, col, r, sample, seed, k, text, repr(gen), diff_text(pub, gen)]
                if abs(round(gen, 2) - pub) < 1e-9:
                    n_rep += 1
                    rep_rows.append(row)
                else:
                    other_rows.append(row)
                n_all += 1
        segs = ", ".join(f"rows {r0}-{r1} = draws {k0}-{k0 + st * (r1 - r0)}" for r0, r1, k0, st in segments)
        print(f"{label:10s} {sheet} {col}: seed {seed}, {mean} + {sd} * z; {segs}: "
              f"{n_rep} of {n_all} cells reproduced")
        if n_rep != EXPECTED[label]:
            ok = False
            print(f"  MISMATCH: expected {EXPECTED[label]} reproduced cells")
        total_rep += n_rep
        total += n_all
    for name, rows in (("compare.csv", rep_rows), ("not_reproduced.csv", other_rows)):
        with open(HERE / name, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)
    claimed = sum(EXPECTED.values())
    print(f"compare.csv: {len(rep_rows)} reproduced cells; not_reproduced.csv: {len(other_rows)} other cells "
          f"of the same segments")
    print(f"{total_rep} of {claimed} claimed cells reproduced ({total} cells in 12 columns examined)")
    sys.exit(0 if ok and total_rep == claimed else 1)


if __name__ == "__main__":
    main()
