"""Rebuild dataset.csv from the supplementary workbook.

Reads sources/Dataset.xlsx (from the article's supplementary file animals-16-00621-s001.zip,
https://www.mdpi.com/article/10.3390/ani16040621/s1) and writes one row per sample row of each
sheet, with the sheet's own column headers. Values are written exactly as stored (repr of the
float), so dataset.csv keeps every stored digit. Needs openpyxl (not in requirements.txt: only
this script uses it).
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
SHEETS = ["ERITHROCYTES C.MYDAS", "ERITHROCYTES L.OLIVACEA", "PLASMA L.OLIVACEA",
          "PLASMA C.MYDAS", "males and females"]
COLS = "BCDEFG"


def main():
    wb = openpyxl.load_workbook(HERE / "sources" / "Dataset.xlsx")
    header = None
    rows = []
    for name in SHEETS:
        ws = wb[name]
        group = ""
        for r in range(1, ws.max_row + 1):
            a = ws[f"A{r}"].value
            if isinstance(a, str) and a.strip() in ("Females LO", "Males LO"):
                group = a.strip()
            if isinstance(a, str) and "(" in str(ws[f"B{r}"].value or ""):
                h = [ws[f"{c}{r}"].value for c in COLS]
                header = header or h
                assert h == header, (name, r, h)
            if not isinstance(a, int):
                continue
            vals = [ws[f"{c}{r}"].value for c in COLS]
            rows.append([name, group, r, a] + [repr(v) if isinstance(v, float) else str(v) for v in vals])
    with open(HERE / "dataset.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sheet", "group", "row", "sample"] + header)
        w.writerows(rows)
    print(f"dataset.csv: {len(rows)} sample rows from {len(SHEETS)} sheets; columns {header}")
    p = wb.properties
    print(f"workbook document properties: created {p.created:%Y-%m-%d}, last modified {p.modified:%Y-%m-%d}")


if __name__ == "__main__":
    main()
