"""Draw the Dataset.xlsx means +/- SE on the published Figure 3 and compare the bars.

Figure 3 ("Values are expressed as mean +/- SE") is a raster image in two parts:
sources/animals-16-00621-g003a.jpg (Mg, Fe, Zn) and sources/animals-16-00621-g003b.jpg
(Cu, Cd, Pb), from the PMC Open Access copy of the article (PMC12937463.1). Each panel has four
bars: cell concentrates L. olivacea, cell concentrates C. mydas, plasma L. olivacea, plasma
C. mydas, with an upward error bar.

Calibration uses only each panel's own labelled gridlines: the pixel rows of the top labelled
gridline and of the zero line (constants below, measured on the images). Nothing is fitted to the
data. The script reads each published bar top (the bar's upper outline, 12 px left of the bar
centre) and error-bar cap (top of the vertical error line at the bar centre) and converts them
with that calibration; one pixel is the reading accuracy.

Writes overlays/figure_3a_overlay.png, overlays/figure_3b_overlay.png and figure_comparison.csv.
Needs numpy, matplotlib and Pillow (matplotlib installs Pillow).
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
OUT = HERE / "overlays"
DRAW_TICK_CHECK = False      # True draws a short mark at every labelled tick (calibration check)

# Panel calibration: (pixel row, value) of the top labelled gridline and of the zero line,
# measured as the centre of the one- or two-pixel line on the image; plus the other labels for
# the tick check. Bar centres (pixel columns) are the centres of the bars' fills at the zero line.
PANELS = {
    "3a": ("animals-16-00621-g003a.jpg", [
        dict(metal="Mg (μg/g)", title="Magnesium", top=(72.5, 900), zero=(412.5, 0),
             labels=[0, 300, 600, 900], bars=[181.5, 340.5, 499.0, 658.0]),
        dict(metal="Fe (μg/g)", title="Iron", top=(661.5, 2500), zero=(1001.0, 0),
             labels=[0, 500, 1000, 1500, 2000, 2500], bars=[181.5, 340.5, 499.5, 658.0]),
        dict(metal="Zn (μg/g)", title="Zinc", top=(1251.0, 60), zero=(1601.5, 0),
             labels=[0, 20, 40, 60], bars=[181.0, 339.0, 498.0, 656.0]),
    ]),
    "3b": ("animals-16-00621-g003b.jpg", [
        dict(metal="Cu (μg/g)", title="Copper", top=(95.0, 7.5), zero=(435.5, 0),
             labels=[0, 2.5, 5, 7.5], bars=[176.0, 335.5, 495.0, 654.5]),
        dict(metal="Cd (ng/g)", title="Cadmium", top=(672.0, 4000), zero=(1005.5, 0),
             labels=[0, 1000, 2000, 3000, 4000], bars=[180.0, 336.5, 493.5, 650.0]),
        dict(metal="Pb (ng/g)", title="Lead", top=(1267.5, 150), zero=(1602.5, 0),
             labels=[0, 50, 100, 150], bars=[182.0, 338.5, 495.5, 652.5]),
    ]),
}
GROUPS = [("cell concentrates", "L. olivacea", "ERITHROCYTES L.OLIVACEA"),
          ("cell concentrates", "C. mydas", "ERITHROCYTES C.MYDAS"),
          ("plasma", "L. olivacea", "PLASMA L.OLIVACEA"),
          ("plasma", "C. mydas", "PLASMA C.MYDAS")]


def load():
    data = {}
    with open(HERE / "dataset.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for k, v in row.items():
                if "(" in k:
                    data.setdefault((row["sheet"], k), []).append(float(v))
    reproduced = {}
    with open(HERE / "compare.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            key = (row["sheet"], row["metal"])
            reproduced[key] = reproduced.get(key, 0) + 1
    return data, reproduced


def calib(p):
    (y1, v1), (y0, v0) = p["top"], p["zero"]
    to_y = lambda v: y0 + (v - v0) * (y1 - y0) / (v1 - v0)      # noqa: E731
    to_v = lambda y: v0 + (y - y0) * (v1 - v0) / (y1 - y0)      # noqa: E731
    return to_y, to_v, abs((v1 - v0) / (y1 - y0))


def read_bar(gray, x, zero_y, panel_top):
    """Published bar top (first dark row of the outline left of the error bar) and cap row."""
    col = gray[int(panel_top):int(zero_y) - 1, int(round(x)) - 12]
    dark = np.where(col < 110)[0]
    top = panel_top + dark[0] if len(dark) else zero_y
    # error bar: contiguous dark run at the centre column, upward from the bar top
    cx = int(round(x))
    y = int(top) - 1
    while y > panel_top and gray[y, cx - 1:cx + 2].min() < 140:
        y -= 1
    cap = y + 1
    return float(top), float(cap)


def main():
    data, reproduced = load()
    OUT.mkdir(exist_ok=True)
    rows = []
    for fig, (fname, panels) in PANELS.items():
        img = Image.open(SRC / fname).convert("RGB")
        gray = np.asarray(img.convert("L")).astype(int)
        H, W = gray.shape
        fig_rows = []
        fig_m, axes = plt.subplots(1, 2, figsize=(2 * W / 100, H / 100 + 0.9), dpi=100)
        for ax in axes:
            ax.imshow(img)
            ax.set_xlim(0, W)
            ax.set_ylim(H, 0)
            ax.axis("off")
        ax = axes[1]
        for p in panels:
            to_y, to_v, per_px = calib(p)
            panel_top = p["top"][0] - 5
            if DRAW_TICK_CHECK:
                for v in p["labels"]:
                    ax.plot([70, 100], [to_y(v)] * 2, color="lime", lw=1)
            for (matrix, species, sheet), x in zip(GROUPS, p["bars"]):
                vals = np.array(data[(sheet, p["metal"])])
                n = len(vals)
                mean = vals.mean()
                se = vals.std(ddof=1) / np.sqrt(n)
                n_rep = reproduced.get((sheet, p["metal"]), 0)
                top_px, cap_px = read_bar(gray, x, p["zero"][0], panel_top)
                pub_mean, pub_cap = to_v(top_px), to_v(cap_px)
                colour = "red" if n_rep else "blue"
                ax.plot([x - 14, x + 14], [to_y(mean + se)] * 2, color=colour, lw=1.6)
                ax.plot([x, x], [to_y(mean), to_y(mean + se)], color=colour, lw=1.2)
                ax.plot(x, to_y(mean), marker="o", ms=11, mfc="none", mec=colour, mew=1.8)
                fig_rows.append(dict(
                    figure="3" + ("a" if fig == "3a" else "b"), panel=p["title"], metal=p["metal"],
                    matrix=matrix, species=species, sheet=sheet, n=n,
                    reproduced_cells=n_rep, file_mean=f"{mean:.4g}", file_se=f"{se:.4g}",
                    file_mean_plus_se=f"{mean + se:.4g}", published_bar_top=f"{pub_mean:.4g}",
                    published_cap=f"{pub_cap:.4g}", one_pixel=f"{per_px:.3g}",
                    bar_diff_px=f"{(top_px - to_y(mean)):+.1f}",
                    cap_diff_px=f"{(cap_px - to_y(mean + se)):+.1f}"))
        rows += fig_rows
        agree = sum(abs(float(r["bar_diff_px"])) <= 1.5 and abs(float(r["cap_diff_px"])) <= 1.5
                    for r in fig_rows)
        titles = ", ".join(p["title"] for p in panels)
        axes[0].set_title(f"Fig. {fig} ({titles}), as published", fontsize=13)
        axes[1].set_title(f"Fig. {fig}: {agree} of {len(fig_rows)} bars and error bars equal the "
                          f"Dataset.xlsx mean ± SE (±1.5 px)", fontsize=13)
        handles = [plt.Line2D([], [], color="red", marker="o", mfc="none", ms=9, lw=1.4,
                              label="mean ± SE of a Dataset.xlsx column with reproduced cells"),
                   plt.Line2D([], [], color="blue", marker="o", mfc="none", ms=9, lw=1.4,
                              label="mean ± SE of a Dataset.xlsx column without reproduced cells")]
        fig_m.legend(handles=handles, loc="lower center", ncol=2, fontsize=11, frameon=False)
        fig_m.subplots_adjust(left=0.005, right=0.995, top=0.965, bottom=0.035, wspace=0.01)
        fig_m.savefig(OUT / f"figure_{fig}_overlay.png", dpi=100)
        plt.close(fig_m)
        print(f"overlays/figure_{fig}_overlay.png: {agree} of {len(fig_rows)} bars within 1.5 px")
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"figure_comparison.csv: {len(rows)} bars")


if __name__ == "__main__":
    main()
