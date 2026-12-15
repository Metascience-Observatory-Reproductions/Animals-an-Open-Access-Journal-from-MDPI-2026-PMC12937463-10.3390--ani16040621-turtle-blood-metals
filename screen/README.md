# Screens and seed search

| path | what |
|---|---|
| `first_screen/unflagged.csv` | eight two-decimal column runs the original screen did not report (input) |
| `first_screen/unflagged.csv.json` | `rngdetect screen` (CPU, standard passes) of that file: one hit, seed 21 on `ERIT_LOL_G_25_69` (now in `replay.py`) |
| `seed_search.py`, `seed_search_input.csv`, `seed_search_output.txt` | pair-model seed search over NumPy legacy normal seeds (same eight runs); found seeds 7, 21, 42 and 202; stopped by a time limit after seed 11323 |
| `leftover_columns.csv` | the cells still unexplained after `replay.py` (input) |
| `out_standard/` | `rngdetect screen` (CPU, standard passes, 23 sequences, 53 s) of `leftover_columns.csv`: one hit, seed 21 again on the first 6 cells of L. olivacea cell-concentrate Cd |
| `out_deep_timeout/` | the same with `--deep`; stopped by the screen's 600 s per-file timeout, with the same single hit |

Commands (from the rngdetect repository):
`python -m rngdetect.cli screen <repo>/screen/leftover_columns.csv --jobs 1 --out <repo>/screen/out_standard`
(and `--deep --out <repo>/screen/out_deep_timeout`).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
