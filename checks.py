"""Consistency checks on PMC11785303 that need no random-number generator.

Compares the S1 workbook (pbl_writing_scores.csv, 23 students) with the paper's Tables 1-5.
Run:  python checks.py
"""

import csv
import itertools
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "pbl_writing_scores.csv", encoding="utf-8")))
COLS = ["Pretest 1", "Pretest 2", "Pretest 3", "posttest 1", "posttest 2", "posttest 3"]
X = np.array([[float(r[c]) for c in COLS] for r in rows])
N, K = X.shape

# Table 1: mean, SD, N as printed ; Table 4: mean and standard error as printed
T1_MEAN = np.array([31.62, 33.23, 31.31, 43.08, 42.62, 43.62])
T1_SD = np.array([3.150, 2.166, 1.750, 2.465, 3.150, 3.525])
T4_MEAN = np.array([31.615, 33.231, 31.308, 43.077, 42.615, 43.615])
T4_SE = np.array([0.874, 0.601, 0.485, 0.684, 0.874, 0.978])

print(f"Workbook: {N} students x {K} columns; Table 1 prints N = 23 for every test.\n")

print("1. Table 1 means and SDs against the workbook's own statistics")
print(f"   {'column':<11}{'T1 mean':>9}{'data mean':>11}{'T1 SD':>8}{'data SD':>9}")
for j, c in enumerate(COLS):
    print(f"   {c:<11}{T1_MEAN[j]:>9.2f}{X[:, j].mean():>11.2f}{T1_SD[j]:>8.3f}{X[:, j].std(ddof=1):>9.3f}")
print(f"   columns whose mean and SD both match Table 1 to the printed digits: "
      f"{sum(abs(X[:, j].mean() - T1_MEAN[j]) < 0.005 and abs(X[:, j].std(ddof=1) - T1_SD[j]) < 0.0005 for j in range(K))} of {K}")
print(f"   largest |data mean - Table 1 mean| = {np.abs(X.mean(0) - T1_MEAN).max():.2f}; "
      f"largest |data SD - Table 1 SD| = {np.abs(X.std(0, ddof=1) - T1_SD).max():.3f}")

print("\n2. Table 4 (Estimates) implies N = 13, not 23")
print(f"   {'column':<11}{'SD/sqrt(13)':>12}{'SD/sqrt(23)':>12}{'T4 SE':>8}")
for j, c in enumerate(COLS):
    print(f"   {c:<11}{T1_SD[j] / 13 ** .5:>12.3f}{T1_SD[j] / 23 ** .5:>12.3f}{T4_SE[j]:>8.3f}")
print(f"   Table 4 SE equals Table 1 SD / sqrt(13) to 3 decimals in "
      f"{int((np.abs(T1_SD / 13 ** .5 - T4_SE) < 0.0006).sum())} of {K} columns "
      f"(with sqrt(23): {int((np.abs(T1_SD / 23 ** .5 - T4_SE) < 0.0006).sum())} of {K}).")
print("   Table 4 means times 13 (whole numbers if the 13 scores were whole numbers): "
      + ", ".join(f"{m * 13:.3f}" for m in T4_MEAN))
print("   Table 4 means times 23: " + ", ".join(f"{m * 23:.3f}" for m in T4_MEAN))
print("   Table 4 95% CI half-width / SE (t with 12 df = 2.179; with 22 df = 2.074): "
      + ", ".join(f"{h / s:.3f}" for h, s in zip([1.904, 1.309, 1.057, 1.490, 1.904, 2.130], T4_SE)))

print("\n3. Table 3 mean differences are multiples of 1/13")
t3 = [-1.615, .308, -11.462, -11.000, -12.000, 1.923, -9.846, -9.385, -10.385, -11.769, -11.308, -12.308, .462, -.538, -1.000]
print(f"   {sum(abs(d * 13 - round(d * 13)) < 0.007 for d in t3)} of {len(t3)} listed differences x 13 are whole numbers to 3-decimal rounding; "
      f"x 23: {sum(abs(d * 23 - round(d * 23)) < 0.012 for d in t3)} of {len(t3)}.")

print("\n4. Table 2 (within-subjects effects) from Table 4's means with N = 13, and from the workbook with N = 23")
EXACT13 = np.array([411, 432, 407, 560, 554, 567]) / 13   # Table 4 means as sums of 13 whole numbers over 13
for label, means, n in (("Table 4 means (as printed), N = 13", T4_MEAN, 13), ("Table 4 means as sum/13, N = 13", EXACT13, 13),
                        ("workbook, N = 23", X.mean(0), 23)):
    ss = n * ((means - means.mean()) ** 2).sum()
    print(f"   {label}: SS(time) = {ss:.3f}")
print("   Table 2 prints SS(time) = 2415.808, df 5, error SS 353.359, error df 60, F = 82.040.")
gm = X.mean()
ss_time = N * ((X.mean(0) - gm) ** 2).sum()
ss_subj = K * ((X.mean(1) - gm) ** 2).sum()
ss_err = ((X - gm) ** 2).sum() - ss_time - ss_subj
df_t, df_e = K - 1, (K - 1) * (N - 1)
F = (ss_time / df_t) / (ss_err / df_e)
print(f"   Workbook one-way repeated-measures ANOVA: SS(time) = {ss_time:.3f}, error SS = {ss_err:.3f}, "
      f"error df = {df_e}, F({df_t}, {df_e}) = {F:.3f}, p = {stats.f.sf(F, df_t, df_e):.2e}")
print("   Table 2 error df 60 = 5 x 12 (N = 13); the workbook gives 5 x 22 = 110 (N = 23). "
      "Table 5's error df 8 = 13 - 5 also implies N = 13.")

print("\n5. Pairwise mean differences, Pretest 1 vs the other tests: Table 3 against the workbook")
t3_row = [-1.615, .308, -11.462, -11.000, -12.000]
for j, t in zip(range(1, K), t3_row):
    d = X[:, 0].mean() - X[:, j].mean()
    r = stats.ttest_rel(X[:, 0], X[:, j])
    print(f"   Pretest 1 - {COLS[j]:<10} Table 3 {t:>8.3f}   workbook {d:>8.3f}   (paired t = {r.statistic:.2f}, p = {r.pvalue:.3f})")

print("\n6. Is there a set of 13 of the 23 students whose six means equal Table 4 (to 0.0005) or Table 1 (to 0.005)?")
idx = np.fromiter(itertools.chain.from_iterable(itertools.combinations(range(N), 13)), dtype=np.int8).reshape(-1, 13)
m4 = m1 = 0
for lo in range(0, len(idx), 200_000):
    sub = idx[lo:lo + 200_000]
    means = np.stack([X[sub, j].mean(1) for j in range(K)], axis=1)
    m4 += int((np.abs(means - T4_MEAN) < 0.0005).all(1).sum())
    m1 += int((np.abs(means - T1_MEAN) < 0.005).all(1).sum())
print(f"   {len(idx):,} subsets searched: {m4} match Table 4's means, {m1} match Table 1's means.")
print("   (Mean of all 23 against Table 1: "
      f"{int((np.abs(X.mean(0) - T1_MEAN) < 0.005).sum())} of {K} columns match.)")

print("\n7. Value ranges and decimals")
print(f"   all cells have at most 2 decimals: {all(abs(v * 100 - round(v * 100)) < 1e-6 for v in X.ravel())}")
print(f"   minimum {X.min():.2f} (student {int(np.argwhere(X == X.min())[0][0]) + 1}, {COLS[int(np.argwhere(X == X.min())[0][1])]}), "
      f"maximum {X.max():.2f} (student {int(np.argwhere(X == X.max())[0][0]) + 1}, {COLS[int(np.argwhere(X == X.max())[0][1])]})")
print(f"   cells with a whole-number score: {int(sum(v == int(v) for v in X.ravel()))} of {X.size}")
