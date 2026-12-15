# Reproducing data in "Metal Concentrations (Mg, Fe, Zn, Cu, Cd, Pb) in the Plasma and Cell Concentrates of Chelonia mydas and Lepidochelys olivacea from Costa Rica" with a random number generator

**Summary**

- 376 per-turtle metal concentrations in the supplementary workbook `Dataset.xlsx` equal seeded NumPy normal draws, `np.random.seed(s); np.random.normal(mean, sd, n)`, rounded to two decimals. They lie in 12 columns (Fe, Mg, Pb and Cd of the plasma sheets; Pb and Cd of the cell-concentrate sheets), each with its own seed: 0, 1, 2, 7, 21, 42, 123, 202, 404, 505, 606, 707.
- In those columns each sheet row takes the draw at its own stream position (for example PLASMA C.MYDAS rows 12-56 = draws 0-44). Three of the 12 columns reproduce in 43-45 of their 45 cells; across all 12, 190 cells of the same rows do not match. Of those, 38 differ from the draw at their position by a whole number (10, 100, 200 ...) with the decimals unchanged, and 63 lie within 1 unit of it.
- The paper presents the workbook's values as measured blood metal concentrations of 55 + 71 green turtles and 101 + 65 olive ridleys sampled in 2003-2004 and analysed in 2020. It does not say any value was simulated, imputed or replaced.
- Figure 3 (mean ± SE per metal, matrix and species) plots the workbook's column means, including the generated cells: 23 of 24 bars and error bars agree within 1.5 pixels.

## Paper

Cecilia Rudelli, Gloria Isani, Micaela Fabbri, Angelica Lembo, Mario Santoro, Giulia Andreani. "Metal Concentrations (Mg, Fe, Zn, Cu, Cd, Pb) in the Plasma and Cell Concentrates of Chelonia mydas and Lepidochelys olivacea from Costa Rica". *Animals* 16(4), 621 (2026). DOI: [10.3390/ani16040621](https://doi.org/10.3390/ani16040621). Europe PMC: [PMC12937463](https://europepmc.org/article/PMC/PMC12937463).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the article's supplementary file `animals-16-00621-s001.zip` from [https://www.mdpi.com/article/10.3390/ani16040621/s1](https://www.mdpi.com/article/10.3390/ani16040621/s1) (also on the [Europe PMC page](https://europepmc.org/article/PMC/PMC12937463)) and open `Dataset.xlsx` inside it. The reproduced cells are in sheet `PLASMA C.MYDAS`, columns C, E, F, G (`Fe (μg/g)`, `Mg (μg/g)`, `Pb (ng/g)`, `Cd (ng/g)`), cells C12:G56; sheet `PLASMA L.OLIVACEA`, columns C and E, rows 42-105, and columns F and G, rows 39-105; sheet `ERITHROCYTES L.OLIVACEA`, column F (`Pb (ng/g)`) rows 25-44 and column G (`Cd (ng/g)`) rows 25-69; sheet `ERITHROCYTES C.MYDAS`, columns F and G, rows 25-76. `compare.csv` lists every reproduced cell by sheet and row. `dataset.csv` in this repository is a transcription of all five sheets (one line per sheet row, the stored values unrounded), so you can check it against the workbook.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Animals-an-Open-Access-Journal-from-MDPI-2026-PMC12937463-10.3390--ani16040621-turtle-blood-metals.git
   cd Animals-an-Open-Access-Journal-from-MDPI-2026-PMC12937463-10.3390--ani16040621-turtle-blood-metals
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions. `replay.R` repeats the replay in base R (R 4.x, no packages).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   ERY-CM-Pb  ERITHROCYTES C.MYDAS Pb (ng/g): seed 7, 48.738 + 24.553 * z; rows 25-29 = draws 50-46, rows 31-32 = draws 43-42, rows 37-76 = draws 0-39: 23 of 47 cells reproduced
   ERY-CM-Cd  ERITHROCYTES C.MYDAS Cd (ng/g): seed 42, 280.38 + 147.416 * z; rows 25-29 = draws 0-4, rows 30-31 = draws 6-7, rows 40-42 = draws 16-18, rows 69-70 = draws 35-36: 12 of 12 cells reproduced
   ERY-LO-Pb  ERITHROCYTES L.OLIVACEA Pb (ng/g): seed 123, 42.589 + 15.555 * z; rows 25-44 = draws 24-43: 16 of 20 cells reproduced
   ERY-LO-Cd  ERITHROCYTES L.OLIVACEA Cd (ng/g): seed 21, 2915.855 + 895.957 * z; rows 25-69 = draws 0-44: 8 of 45 cells reproduced
   PLA-CM-Fe  PLASMA C.MYDAS Fe (μg/g): seed 707, 44.596 + 13.767 * z; rows 12-56 = draws 0-44: 43 of 45 cells reproduced
   PLA-CM-Mg  PLASMA C.MYDAS Mg (μg/g): seed 0, 699.2398 + 136.5498 * z; rows 12-56 = draws 0-44: 39 of 45 cells reproduced
   PLA-CM-Pb  PLASMA C.MYDAS Pb (ng/g): seed 2, 93.7901 + 24.3857 * z; rows 12-56 = draws 0-44: 45 of 45 cells reproduced
   PLA-CM-Cd  PLASMA C.MYDAS Cd (ng/g): seed 1, 94.4788 + 26.8585 * z; rows 12-56 = draws 0-44: 45 of 45 cells reproduced
   PLA-LO-Fe  PLASMA L.OLIVACEA Fe (μg/g): seed 202, 19.998 + 15.893 * z; rows 42-105 = draws 0-63: 23 of 64 cells reproduced
   PLA-LO-Mg  PLASMA L.OLIVACEA Mg (μg/g): seed 404, 718.5146 + 114.7372 * z; rows 42-68 = draws 0-26, rows 69-105 = draws 28-64: 39 of 64 cells reproduced
   PLA-LO-Pb  PLASMA L.OLIVACEA Pb (ng/g): seed 505, 129.5426 + 58.2338 * z; rows 39-105 = draws 0-66: 45 of 67 cells reproduced
   PLA-LO-Cd  PLASMA L.OLIVACEA Cd (ng/g): seed 606, 756.617 + 300.841 * z; rows 39-105 = draws 0-66: 38 of 67 cells reproduced
   compare.csv: 376 reproduced cells; not_reproduced.csv: 190 other cells of the same segments
   376 of 376 claimed cells reproduced (566 cells in 12 columns examined)
   ```
   Success is the last line `376 of 376 claimed cells reproduced` and exit status 0. It writes `compare.csv` (published, generated and diff for every reproduced cell) and `not_reproduced.csv` (the same for the other cells of those rows).
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(2)
   x = np.random.normal(93.7901, 24.3857, 5)
   print([round(float(v), 2) for v in x])
   ```
   It prints `[83.63, 92.42, 41.7, 133.79, 50.06]`, the lead concentrations of C. mydas plasma samples 8-12 in sheet `PLASMA C.MYDAS`, column `Pb (ng/g)`:

   | printed | 83.63 | 92.42 | 41.7 | 133.79 | 50.06 |
   |---|---|---|---|---|---|
   | cell | F12 | F13 | F14 | F15 | F16 |
   | published | 83.63 | 92.42 | 41.7 | 133.79 | 50.06 |
6. **The other language.** `Rscript replay.R` rebuilds NumPy's stream from R's own Mersenne Twister and ends with `376 of 376 claimed cells reproduced in R (566 cells in 12 columns examined)`.

## Dataset

`Dataset.xlsx` has five sheets: `ERITHROCYTES C.MYDAS` (71 samples), `ERITHROCYTES L.OLIVACEA` (65), `PLASMA L.OLIVACEA` (101), `PLASMA C.MYDAS` (55) and `males and females` (19 females and 18 males, repeating L. olivacea plasma samples 1-37). Each has six columns, `Zn (μg/g)`, `Fe (μg/g)`, `Cu (μg/g)`, `Mg (μg/g)`, `Pb (ng/g)` and `Cd (ng/g)`, with Excel `AVERAGE` and `STDEV` rows below. The article itself does not name the workbook; it is one of the files in the supplementary zip. Its document properties give created 2020-10-05 and last modified 2025-12-24 (printed by `transcribe_xlsx.py`); the article was received on 24 December 2025.

What the paper says about these samples and values:

- 2.1 Sample Collection: "Seventy-one cell concentrates and 55 plasma samples from female green turtles" and "65 cell concentrates and 101 plasma samples from the olive ridleys"; "it was possible to differentiate 19 plasma samples coming from females and 18 coming from males".
- 2.2 Metal Analysis: "The metal concentration analysis was carried out in 2020." and "The metal concentrations in plasma and cell concentrates are expressed in μg/g on a dry weight (d.w.) basis for Mg, Fe, Zn and Cu and in ng/g on a d.w. basis for Cd and Pb."
- 2.3 Statistical Analysis: "Statistical analyses were carried out using R 4.2.1".
- 3 Results: "All the metals were present at detectable concentrations in all the samples analyzed."
- Figure 3 legend: "Values are expressed as mean ± SE in µg/g d.w. for Mg, Fe, Zn and Cu and in ng/g d.w. for Cd and Pb."
- Data Availability Statement: "Data is contained within the article or Supplementary Materials."

The Methods, legends and data statement do not mention simulation, random numbers, imputation or replaced values.

## Finding

```python
import numpy as np

cells = {}   # (sheet, column, row) -> value

# PLASMA C.MYDAS, rows 12-56 (samples 8-52): one seed per metal, draws 0-44
for column, seed, mean, sd in [("Fe (μg/g)", 707, 44.596, 13.767),
                               ("Mg (μg/g)", 0, 699.2398, 136.5498),
                               ("Pb (ng/g)", 2, 93.7901, 24.3857),
                               ("Cd (ng/g)", 1, 94.4788, 26.8585)]:
    np.random.seed(seed)
    x = np.random.normal(mean, sd, 45)
    for i in range(45):
        cells[("PLASMA C.MYDAS", column, 12 + i)] = round(float(x[i]), 2)

# PLASMA L.OLIVACEA, Fe: rows 42-105 (samples 38-101) = draws 0-63
np.random.seed(202)
x = np.random.normal(19.998, 15.893, 64)
for i in range(64):
    cells[("PLASMA L.OLIVACEA", "Fe (μg/g)", 42 + i)] = round(float(x[i]), 2)

# PLASMA L.OLIVACEA, Mg: rows 42-68 = draws 0-26; draw 27 is not used; rows 69-105 = draws 28-64
np.random.seed(404)
x = np.random.normal(718.5146, 114.7372, 65)
for i in range(27):
    cells[("PLASMA L.OLIVACEA", "Mg (μg/g)", 42 + i)] = round(float(x[i]), 2)
for i in range(37):
    cells[("PLASMA L.OLIVACEA", "Mg (μg/g)", 69 + i)] = round(float(x[28 + i]), 2)

# PLASMA L.OLIVACEA, Pb and Cd: rows 39-105 (samples 35-101) = draws 0-66
for column, seed, mean, sd in [("Pb (ng/g)", 505, 129.5426, 58.2338),
                               ("Cd (ng/g)", 606, 756.617, 300.841)]:
    np.random.seed(seed)
    x = np.random.normal(mean, sd, 67)
    for i in range(67):
        cells[("PLASMA L.OLIVACEA", column, 39 + i)] = round(float(x[i]), 2)

# ERITHROCYTES L.OLIVACEA, Pb: rows 25-44 (samples 21-40) = draws 24-43
np.random.seed(123)
x = np.random.normal(42.589, 15.555, 44)
for i in range(20):
    cells[("ERITHROCYTES L.OLIVACEA", "Pb (ng/g)", 25 + i)] = round(float(x[24 + i]), 2)

# ERITHROCYTES L.OLIVACEA, Cd: rows 25-69 (samples 21-65) = draws 0-44
np.random.seed(21)
x = np.random.normal(2915.855, 895.957, 45)
for i in range(45):
    cells[("ERITHROCYTES L.OLIVACEA", "Cd (ng/g)", 25 + i)] = round(float(x[i]), 2)

# ERITHROCYTES C.MYDAS, Pb: rows 37-76 = draws 0-39; rows 25-29 = draws 50 down to 46;
# rows 31-32 = draws 43 and 42
np.random.seed(7)
x = np.random.normal(48.738, 24.553, 51)
for i in range(40):
    cells[("ERITHROCYTES C.MYDAS", "Pb (ng/g)", 37 + i)] = round(float(x[i]), 2)
for i in range(5):
    cells[("ERITHROCYTES C.MYDAS", "Pb (ng/g)", 25 + i)] = round(float(x[50 - i]), 2)
for i in range(2):
    cells[("ERITHROCYTES C.MYDAS", "Pb (ng/g)", 31 + i)] = round(float(x[43 - i]), 2)

# ERITHROCYTES C.MYDAS, Cd: rows 25-29 = draws 0-4, rows 30-31 = draws 6-7,
# rows 40-42 = draws 16-18, rows 69-70 = draws 35-36
np.random.seed(42)
x = np.random.normal(280.38, 147.416, 37)
for first_row, first_draw, n in [(25, 0, 5), (30, 6, 2), (40, 16, 3), (69, 35, 2)]:
    for i in range(n):
        cells[("ERITHROCYTES C.MYDAS", "Cd (ng/g)", first_row + i)] = round(float(x[first_draw + i]), 2)

print(len(cells), "cells written")
```

- **Distributions.** Every column is a normal with its own mean and SD (for example 699.2398 + 136.5498 z for C. mydas plasma Mg, 2915.855 + 895.957 z for L. olivacea cell-concentrate Cd), rounded to two decimals. The program writes 566 cells; 376 of them equal the workbook, the 376 in `compare.csv`.
- **Stream positions.** Each column is seeded separately. Ten columns start with draw 0 in their first reproduced row; the L. olivacea cell-concentrate Pb column starts at draw 24 in row 25; in the L. olivacea plasma Mg column draw 27 is skipped from row 69 on. In the C. mydas cell-concentrate Pb column draw 0 is in row 37, and rows 25-29 hold draws 50-46 in reverse order.
- **Derived values.** None: every reproduced cell is one draw.
- The paper does not say that any values were simulated.

"How to reproduce" above shows how to run and check this.

## Published vs generated values

Generated values are rounded as printed; `*` marks a cell of the same rows that does not reproduce (its generated value is shown to three decimals). Full lists: `compare.csv` (376 cells), `not_reproduced.csv` (190 cells).

**PLASMA C.MYDAS**

<table>
<tr><th rowspan="2">row</th><th rowspan="2">sample</th><th colspan="2">Fe (μg/g)</th><th colspan="2">Mg (μg/g)</th><th colspan="2">Pb (ng/g)</th><th colspan="2">Cd (ng/g)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>12</td><td>8</td><td>38.4</td><td>38.40</td><td>940.12</td><td>940.12</td><td>83.63</td><td>83.63</td><td>138.11</td><td>138.11</td></tr>
<tr><td>13</td><td>9</td><td>26.16</td><td>26.16</td><td>753.88</td><td>753.88</td><td>92.42</td><td>92.42</td><td>78.05</td><td>78.05</td></tr>
<tr><td>14</td><td>10</td><td>49.96</td><td>49.96</td><td>832.89</td><td>832.89</td><td>41.7</td><td>41.70</td><td>80.29</td><td>80.29</td></tr>
<tr><td colspan="10">rows omitted; see compare.csv</td></tr>
<tr><td>54</td><td>50</td><td>20.1</td><td>20.10</td><td>566.25</td><td>466.249*</td><td>48.24</td><td>48.24</td><td>74.41</td><td>74.41</td></tr>
<tr><td>55</td><td>51</td><td>42.84</td><td>42.84</td><td>965.62</td><td>965.62</td><td>136.01</td><td>136.01</td><td>139.94</td><td>139.94</td></tr>
<tr><td>56</td><td>52</td><td>23.6</td><td>23.60</td><td>849.65</td><td>629.647*</td><td>129.58</td><td>129.58</td><td>95.84</td><td>95.84</td></tr>
</table>

**PLASMA L.OLIVACEA**

<table>
<tr><th rowspan="2">row</th><th rowspan="2">sample</th><th colspan="2">Fe (μg/g)</th><th colspan="2">Mg (μg/g)</th><th colspan="2">Pb (ng/g)</th><th colspan="2">Cd (ng/g)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>42</td><td>38</td><td>8.6</td><td>8.303*</td><td>582.82</td><td>582.82</td><td>94.48</td><td>94.48</td><td>1496.24</td><td>1496.24</td></tr>
<tr><td>43</td><td>39</td><td>6.33</td><td>6.33</td><td>871.97</td><td>871.97</td><td>72.16</td><td>72.16</td><td>898.64</td><td>898.64</td></tr>
<tr><td>44</td><td>40</td><td>5.32</td><td>5.32</td><td>682.45</td><td>682.45</td><td>110.16</td><td>110.16</td><td>1037.12</td><td>1037.009*</td></tr>
<tr><td colspan="10">rows omitted; see compare.csv</td></tr>
<tr><td>96</td><td>92</td><td>16.45</td><td>29.592*</td><td>623.09</td><td>623.056*</td><td>124.13</td><td>124.426*</td><td>656.44</td><td>656.44</td></tr>
<tr><td>97</td><td>93</td><td>29.59</td><td>29.966*</td><td>796.43</td><td>596.435*</td><td>102.62</td><td>102.62</td><td>775.5</td><td>775.50</td></tr>
<tr><td>98</td><td>94</td><td>19.99</td><td>52.766*</td><td>822.77</td><td>822.432*</td><td>147.02</td><td>147.02</td><td>343.01</td><td>343.01</td></tr>
</table>

**ERITHROCYTES sheets** (first three cells of each segment)

| sheet | column | rows | draws | published | generated |
|---|---|---|---|---|---|
| ERITHROCYTES C.MYDAS | Pb (ng/g) | 25-27 | 50-48 | 95.68, 35.86, 55.35 | 95.68, 35.86, 55.35 |
| ERITHROCYTES C.MYDAS | Pb (ng/g) | 31-32 | 43-42 | 30.25, 62.69 | 30.25, 62.69 |
| ERITHROCYTES C.MYDAS | Pb (ng/g) | 37-39 | 0-2 | 90.25, 37.3, 49.54 | 90.25, 37.30, 49.54 |
| ERITHROCYTES C.MYDAS | Cd (ng/g) | 25-27 | 0-2 | 353.6, 260, 375.86 | 353.60, 260.00, 375.86 |
| ERITHROCYTES C.MYDAS | Cd (ng/g) | 30-31 | 6-7 | 513.18, 393.51 | 513.18, 393.51 |
| ERITHROCYTES C.MYDAS | Cd (ng/g) | 40-42 | 16-18 | 131.07, 326.71, 146.52 | 131.07, 326.71, 146.52 |
| ERITHROCYTES C.MYDAS | Cd (ng/g) | 69-70 | 35-36 | 100.41, 311.17 | 100.41, 311.17 |
| ERITHROCYTES L.OLIVACEA | Pb (ng/g) | 25-27 | 24-26 | 23.08, 32.67, 56.7 | 23.08, 32.67, 56.70 |
| ERITHROCYTES L.OLIVACEA | Cd (ng/g) | 25-27 | 0-2 | 2869.3, 2816.23, 3849.26 | 2869.30, 2816.23, 3849.26 |

## Figure 3 compared with Dataset.xlsx

`make_overlays.py` recomputes each bar's mean and SE from `dataset.csv` (all rows, reproduced cells included), calibrates each panel on its own labelled gridlines, and reads the published bar top and error-bar cap off the image.

| panel | bars | bars with reproduced cells | bar top and cap within 1.5 px of the sheet's mean and mean + SE | largest difference (px) | 1 px |
|---|---|---|---|---|---|
| Fig. 3a Magnesium | 4 | 2 | 3 of 4 | 2.0 | 2.65 μg/g |
| Fig. 3a Iron | 4 | 2 | 4 of 4 | 1.2 | 7.36 μg/g |
| Fig. 3a Zinc | 4 | 0 | 4 of 4 | 1.3 | 0.171 μg/g |
| Fig. 3b Copper | 4 | 0 | 4 of 4 | 1.0 | 0.022 μg/g |
| Fig. 3b Cadmium | 4 | 4 | 4 of 4 | 0.8 | 12 ng/g |
| Fig. 3b Lead | 4 | 4 | 4 of 4 | 0.8 | 0.448 ng/g |

- **Magnesium, Iron, Cadmium, Lead:** the bars plot the workbook's column means and SEs, with the reproduced cells included. The one bar outside 1.5 px is L. olivacea plasma Mg, drawn 2.0 px (about 5 μg/g) below the sheet mean of 743.8; its error-bar cap agrees (0.3 px).
- **Zinc, Copper:** no reproduced cells; the bars also equal the sheet means and SEs.
- The two iron plasma bars are 2-6 px tall, so their agreement only bounds them to within about 7 μg/g.

## Figure overlays

Each image shows the published panels (left) and the same panels with the workbook's mean (open circle) and mean + SE (cap) drawn on top (right): red for a column that contains reproduced cells, blue for a column without.

![Fig. 3a: published, and with the Dataset.xlsx values drawn on top](overlays/figure_3a_overlay.png)

Fig. 3a of Rudelli et al. 2026 (CC BY 4.0), with the Dataset.xlsx values drawn on top.

![Fig. 3b: published, and with the Dataset.xlsx values drawn on top](overlays/figure_3b_overlay.png)

Fig. 3b of Rudelli et al. 2026 (CC BY 4.0), with the Dataset.xlsx values drawn on top.

## Blocks by seed

All blocks are NumPy legacy `normal` draws, with 12 seeds, one per column.

| seed | generator | segments | cells reproduced | cells examined | draws used | where (sheet, column: rows) |
|---|---|---|---|---|---|---|
| 0 | NumPy legacy `normal` | 1 | 39 | 45 | 0-44 | PLASMA C.MYDAS, Mg (μg/g): 12-56 |
| 1 | NumPy legacy `normal` | 1 | 45 | 45 | 0-44 | PLASMA C.MYDAS, Cd (ng/g): 12-56 |
| 2 | NumPy legacy `normal` | 1 | 45 | 45 | 0-44 | PLASMA C.MYDAS, Pb (ng/g): 12-56 |
| 7 | NumPy legacy `normal` | 3 | 23 | 47 | 0-39, 42-43, 46-50 | ERITHROCYTES C.MYDAS, Pb (ng/g): 25-29, 31-32, 37-76 |
| 21 | NumPy legacy `normal` | 1 | 8 | 45 | 0-44 | ERITHROCYTES L.OLIVACEA, Cd (ng/g): 25-69 |
| 42 | NumPy legacy `normal` | 4 | 12 | 12 | 0-4, 6-7, 16-18, 35-36 | ERITHROCYTES C.MYDAS, Cd (ng/g): 25-29, 30-31, 40-42, 69-70 |
| 123 | NumPy legacy `normal` | 1 | 16 | 20 | 24-43 | ERITHROCYTES L.OLIVACEA, Pb (ng/g): 25-44 |
| 202 | NumPy legacy `normal` | 1 | 23 | 64 | 0-63 | PLASMA L.OLIVACEA, Fe (μg/g): 42-105 |
| 404 | NumPy legacy `normal` | 2 | 39 | 64 | 0-26, 28-64 | PLASMA L.OLIVACEA, Mg (μg/g): 42-68, 69-105 |
| 505 | NumPy legacy `normal` | 1 | 45 | 67 | 0-66 | PLASMA L.OLIVACEA, Pb (ng/g): 39-105 |
| 606 | NumPy legacy `normal` | 1 | 38 | 67 | 0-66 | PLASMA L.OLIVACEA, Cd (ng/g): 39-105 |
| 707 | NumPy legacy `normal` | 1 | 43 | 45 | 0-44 | PLASMA C.MYDAS, Fe (μg/g): 12-56 |
| **total** | | 18 | 376 | 566 | | |

The seeds follow patterns: 0, 1, 2 and 202-707 for the plasma columns, 7, 21, 42 and 123 for the cell-concentrate columns; no seed is used twice. The four C. mydas plasma columns use draws 0-44 for the same 45 rows (samples 8-52).

## Supporting observations (`python checks.py`)

1. **Transcription.** The 216 values listed in the screen's replay kit equal `dataset.csv` (0 differ).
2. **Precision.** In the reproduced rows, the Pb and Cd columns of the cell-concentrate sheets are written with two decimals in 47/48 and 45/45 cells, while Zn, Fe, Cu and Mg of the same rows are full-precision numbers (0-2 short cells per column). In PLASMA C.MYDAS rows 12-56, Fe, Mg, Pb and Cd are short in 45/45 cells and Zn and Cu in 4/45 and 1/45. Outside those rows 0-7 cells per column are short, many of them simple fractions such as 12.75 or 1562.5.
3. **Chance level.** With the same constants and row-to-draw maps but the streams of seeds 1000-1999, the 12 columns reproduce 0.05 cells per seed in total (at most 1 in any column), against 376 with their own seeds.
4. **The 190 non-matching cells** in the same rows, against the draw at their own position: 38 differ by a whole number with the two decimals unchanged (differences -287, -100, -60, -40, -20, -10, -9, -1, 1, 3, 9, 10, 20, 50, 100, 200, 220, 300; for example C. mydas plasma Mg row 42, draw 720.40, cell 820.40); against the draw five positions later only 3 of 190 do. 63 lie within 1 unit of the draw (19 of them in L. olivacea cell-concentrate Cd). 8 are at positions where the draw is negative (check 11). 81 differ otherwise.
5. **Out-of-place matches.** 25 more short cells of these columns equal a draw of the column's seed at another position (14 in C. mydas cell-concentrate Cd, e.g. rows 45-53 hold draws 25, 19, 27, 20, 28, 21, 30, 31, 23), against 2 with seed + 1000.
6. **Two versions of 37 samples.** The `males and females` sheet repeats L. olivacea plasma samples 1-37, but 18 cells differ from PLASMA L.OLIVACEA: Pb and Cd of samples 1-4 and 35-37, Cd of sample 6, Pb of sample 13, Zn of samples 11 and 24. In the plasma sheet, Pb of samples 35-37 (rows 39-41) is draws 0-2 of seed 505 and Cd of samples 36-37 is draws 1-2 of seed 606, all reproduced; the sexes sheet holds other two-decimal values there.
7. **Table 2** (mean ± SE by sex): 11 of 12 means agree with the `males and females` sheet within one unit of the last printed digit (not Cu males, 4.689 vs "4.695"). Female Pb is 0.0909 μg/g from that sheet ("0.091") and 0.108 from the plasma sheet. Only 4 of 12 SEs agree (e.g. Mg females 31.5 vs "39.83", Pb females 0.0056 vs "0.004").
8. **Table S2 p-values.** Recomputed from the sheets with the test the table names, some published values agree (Mg cell concentrates, t-test 0.12 vs "0.119"; Fe cell concentrates 0.065; males vs females Mg 0.714 and Cu 0.64) and others do not, among them several for columns with reproduced cells: plasma Pb, C. mydas vs L. olivacea, "0.062 (b)" against Mann-Whitney 2.1e-7; C. mydas Pb, cell concentrates vs plasma, "0.013 (a)" against t-test 7.3e-15; males vs females Cd "0.189 (a)" against 0.096.
9. **Whole blood** (Tables 3, 4, S1). 0.3 × cell-concentrate mean + 0.7 × plasma mean gives C. mydas Zn and Cd and L. olivacea Fe and Cd within 0.2% of the published means, but not C. mydas Mg (587.4 vs "553.3", +6.2%), C. mydas Fe (635.6 vs "666.6") or L. olivacea Zn (25.57 vs "27.70").
10. **Figure 3.** 23 of 24 bars agree with the sheet means and SEs within 1.5 px (section above).
11. **Negative draws.** At 8 reproduced-segment positions the draw is negative (e.g. L. olivacea plasma Fe row 62, draw -8.45); each of those cells holds a positive two-decimal value (4.67 there). No cell in the workbook is negative, and the Results state "All the metals were present at detectable concentrations in all the samples analyzed."

## Not explained

- **The 190 non-matching cells of the reproduced rows** (check 4): whole-number differences, sub-unit differences and positive values at negative draws. Whether these are later edits of the drawn values is not established.
- **Unmatched two-decimal cells.** L. olivacea cell-concentrate Pb rows 45-69 (25 cells), most of C. mydas cell-concentrate Cd rows 32-76, C. mydas plasma rows 57-59 (samples 53-55, all four metals), scattered Zn cells of PLASMA L.OLIVACEA, and the 18 differing cells of the `males and females` sheet. A CPU `rngdetect` screen of these cells (`screen/out_standard/`; its `--deep` run stopped at the 600 s timeout) found only seed 21 again, and a NumPy-normal seed search from seed 0 to at least 11323, stopped by a time limit (`screen/seed_search_output.txt`), found no further seed.
- **Out-of-place matches** (check 5): values of the stream placed at other rows, partly in reverse or interleaved order.
- **The constants.** The means and SDs (e.g. 699.2398 and 136.5498) are not the mean and SD of the column's other values; their source is unknown.
- **Table 2 SEs, Table S2 p-values and the whole-blood values** that do not follow from the workbook (checks 7-9).

## Open checks

- Whether the laboratory's raw instrument records for the 2020 analysis agree with these columns.
- Earlier versions: no preprint or earlier article on these samples was found in Europe PMC; theses were not searched.
- The rows that hold full-precision values (for example PLASMA C.MYDAS rows 5-11) were not tested beyond the screens in `screen/`.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

## Technical notes

- Stream positions are 0-based draws of NumPy's legacy `RandomState` after `np.random.seed(seed)`. `np.random.normal(mean, sd, n)` returns `mean + sd * z` exactly, with `z` from the polar Box-Muller method (two 53-bit uniforms per pair of normals).
- The constants are fitted values, given to 3 or 4 decimals; the screen's own fits (see "Generator details") differ in the last digit for some blocks.
- The screen's kit ("Generator details") reproduces 206 of its 213 claimed values with free per-block fits; its block F8B2 (seed 606, draws 29-37) reproduces none at the printed precision. With one pair of constants for the whole column (756.617 + 300.841 z), `replay.py` reproduces draws 31-37 of that block (rows 70-76).
- Seed 42's draws 4 and 5 both give 245.86, so row 29 of the C. mydas cell-concentrate Cd column could be either.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [E | `np.random.seed(123)`, then `np.random.normal(42.584, 15.552, 34)` | — | 24–33 | 9 of 9 |
| F2B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(0)`, then `np.random.normal(699.24, 136.549, 24)` | — | 0–23 | 24 of 24 |
| F3B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(1)`, then `np.random.normal(94.4788, 26.8588, 45)` | — | 0–44 | 45 of 45 |
| F4B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(2)`, then `np.random.normal(93.7899, 24.3857, 45)` | — | 0–44 | 45 of 45 |
| F5B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(707)`, then `np.random.normal(44.595, 13.768, 28)` | — | 9–27 | 19 of 19 |
| F5B2 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(707)`, then `np.random.normal(44.596, 13.767, 45)` | — | 35–44 | 10 of 10 |
| F6B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(404)`, then `np.random.normal(718.515, 114.736, 9)` | — | 0–8 | 9 of 9 |
| F7B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(505)`, then `np.random.normal(129.541, 58.234, 34)` | — | 22–33 | 12 of 12 |
| F7B2 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(505)`, then `np.random.normal(129.542, 58.234, 11)` | — | 0–10 | 11 of 11 |
| F7B3 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(505)`, then `np.random.normal(129.542, 58.234, 46)` | — | 36–45 | 10 of 10 |
| F8B1 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(606)`, then `np.random.normal(756.617, 300.841, 19)` | — | 7–18 | 12 of 12 |
| F8B2 | PMC12937463.1/animals-16-00621-s001.zip.contents/Dataset.xlsx [P | `np.random.seed(606)`, then `np.random.normal(756.6218267083584, 300.9047762442639, 38)` | — | 29–37 | 0 of 7 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `dataset.csv` | all five sheets of `Dataset.xlsx`, one line per sample row, stored values |
| `replay.py` | NumPy replay; writes `compare.csv` and `not_reproduced.csv` |
| `replay.R` | the same replay in base R |
| `checks.py` | the numbered observations above (needs scipy) |
| `compare.csv` | 376 reproduced cells: published, generated, diff |
| `not_reproduced.csv` | 190 other cells of the same rows |
| `make_overlays.py`, `overlays/` | Figure 3 with the workbook's means ± SE drawn on top (needs the figure images in `sources/`) |
| `figure_comparison.csv` | per bar: sheet mean, SE, published bar top and cap read off the image |
| `readme_tables.py` | prints the tables in this README from the CSV files |
| `transcribe_xlsx.py` | rebuilds `dataset.csv` from the workbook (needs openpyxl) |
| `screen/` | `rngdetect` screens of the columns and the seed search (`seed_search.py`, its input and output) |
| `requirements.txt` | `numpy`, `scipy`, `matplotlib` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py
Rscript replay.R
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research received no external funding."
