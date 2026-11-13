"""Regenerate the S1 File scores of PMC11785303 from np.random.seed(0).

Paper: "Effects of project-based learning on EFL learners' writing performance", PLOS ONE 2025,
20(1): e0317518. https://doi.org/10.1371/journal.pone.0317518

The supplementary workbook (S1 Raw data, pone.0317518.s001.xlsx, transcribed in
pbl_writing_scores.csv) has 23 students and six score columns. This script regenerates all
23 x 6 = 138 cells as np.random.normal(mean, sd, 23) rounded to 2 decimals, where (mean, sd) are
the values printed in the paper's Table 1, after 138 earlier draws from the same seed that
do not appear in the workbook.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# (mean, SD) per column, exactly as printed in Table 1 ("Descriptive statistics ...")
TABLE1 = {
    "Pretest 1": (31.62, 3.150),
    "Pretest 2": (33.23, 2.166),
    "Pretest 3": (31.31, 1.750),
    "posttest 1": (43.08, 2.465),
    "posttest 2": (42.62, 3.150),
    "posttest 3": (43.62, 3.525),
}
N = 23
SKIPPED = 138   # draws taken before the first column; 138 = 6 x 23

np.random.seed(0)
np.random.normal(0, 1, SKIPPED)                       # stream positions 0-137: not in the workbook
gen = {col: np.random.normal(mean, sd, N)             # positions 138-275, in column order
       for col, (mean, sd) in TABLE1.items()}

rows = list(csv.DictReader(open(HERE / "pbl_writing_scores.csv", encoding="utf-8")))
assert len(rows) == N

out, ok, n = [], 0, 0
per_col = {c: 0 for c in TABLE1}
for i, r in enumerate(rows):
    rec = {"student's code": r["student's code"]}
    for col in TABLE1:
        pub = float(r[col])
        g = float(gen[col][i])
        d = pub - g
        hit = f"{g:.2f}" == f"{pub:.2f}"          # the printed value is the generated one to 2 decimals
        ok += hit
        n += 1
        per_col[col] += hit
        rec[f"{col}_published"] = r[col]
        rec[f"{col}_generated"] = repr(g)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col, k in per_col.items():
    print(f"{col}: {k} of {N} cells reproduced")
print(f"\n{ok} of {n} cells reproduced (rounded to 2 decimals, as printed).")
sys.exit(0 if ok == n else 1)
