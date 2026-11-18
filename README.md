# Reproducing data in "Effects of project-based learning on EFL learners’ writing performance" with a random number generator

**Summary**

- All **138 of 138** scores in the paper's S1 Raw data workbook (23 students, three pretests and three posttests) are reproduced to the printed two decimals by NumPy's legacy generator with seed 0.
- The recipe is `np.random.normal(mean, sd, 23)` once per column, in column order, where `(mean, sd)` are exactly the values printed in the paper's Table 1. The six columns are consecutive blocks of one stream, after 138 earlier draws that the workbook does not contain.
- The paper presents the file as raw data: 23 students' essay tests marked by two teachers. It does not say the scores were simulated.
- Table 1's means and SDs equal the generator's parameters, not the statistics of the workbook's own scores (for example, Pretest 1 is 31.62 ± 3.150 in Table 1 and 31.36 ± 3.254 in the workbook).
- Tables 2, 3, 4 and 5 are internally consistent with 13 participants, not 23, and do not follow from the workbook.

## Paper

Andargie A., Amogne D., Tefera E. "Effects of project-based learning on EFL learners’ writing performance." *PLOS ONE* 2025; 20(1): e0317518.
[doi:10.1371/journal.pone.0317518](https://doi.org/10.1371/journal.pone.0317518) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11785303).

## Dataset

The Supporting Information lists "S1 Raw data (XLSX)" (`pone.0317518.s001.xlsx`). The Data Availability statement says "All relevant data are within the manuscript and its Supporting Information files." `pbl_writing_scores.csv` is the workbook's one sheet, transcribed with its own column names: the student's code (1–23) and six score columns.

What the paper says the values are:
- Design: "the participants were given a series of three problem/solution essay writing pretests before the intervention, project-based essay writing instruction, and other three similar series of problem/solution essay writing posttests."
- Participants: "a total of twenty-three third-year EFL learners enrolled in the Advanced Writing Skills I course in the Department of English Language and Literature at Debre Markos University were selected using a comprehensive sampling method".
- Tests: "Two EFL teachers who have taught the course marked the test scores using the standardized British Council English Language Testing System (IELTS) writing task descriptors."
- Table 1 caption: "Descriptive statistics of students’ essay writing performance." with N = 23 for each test.
- Data analysis: "Normality, homogeneity of variance, and sphericity tests were checked to ensure a valid ANOVA analysis."

## Finding

```python
np.random.seed(0)
np.random.normal(0, 1, 138)                  # 138 draws that are not in the workbook
for mean, sd in TABLE1:                      # (31.62, 3.150), (33.23, 2.166), (31.31, 1.750),
    scores = np.round(np.random.normal(mean, sd, 23), 2)   # (43.08, 2.465), (42.62, 3.150), (43.62, 3.525)
```

- **Every column reproduced.** Pretest 1, 2 and 3 and posttest 1, 2 and 3 each give 23 of 23 cells.
- **Parameters.** Each column is a normal draw with the mean and SD printed in Table 1 and quoted in the Results text ("the mean scores for the three pretests (31.62, 33.23, and 31.31)"; "The standard deviation scores of the three post-tests are 2.465, 3.150, and 3.525").
- **Stream positions.** The six columns take draws 138–160, 161–183, 184–206, 207–229, 230–252 and 253–275, one after another, in spreadsheet order. The first 138 draws (= 6 × 23) are not in the workbook.
- **No derived columns.** The workbook has none; there is nothing else to derive.
- **The paper does not say the scores were simulated.** It describes them as marked essay tests of 23 students.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, and exits non-zero on any mismatch:

    138 of 138 cells reproduced (rounded to 2 decimals, as printed).

## Published vs generated values

Generated values are rounded to two decimals, as printed. The table is built from `compare.csv`, which has all 23 students and the unrounded draws.

<table>
<tr><th rowspan="2">student&#39;s code</th><th colspan="2">Pretest 1</th><th colspan="2">Pretest 2</th><th colspan="2">Pretest 3</th><th colspan="2">posttest 1</th><th colspan="2">posttest 2</th><th colspan="2">posttest 3</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>32.87</td><td>32.87</td><td>37.41</td><td>37.41</td><td>32.4</td><td>32.40</td><td>41.26</td><td>41.26</td><td>38.13</td><td>38.13</td><td>42.49</td><td>42.49</td></tr>
<tr><td>2</td><td>28.18</td><td>28.18</td><td>35.29</td><td>35.29</td><td>28.51</td><td>28.51</td><td>43.77</td><td>43.77</td><td>41.07</td><td>41.07</td><td>46.06</td><td>46.06</td></tr>
<tr><td>3</td><td>26.92</td><td>26.92</td><td>33.42</td><td>33.42</td><td>29.38</td><td>29.38</td><td>42.84</td><td>42.84</td><td>40.91</td><td>40.91</td><td>46.07</td><td>46.07</td></tr>
<tr><td colspan="13">&hellip; students 4&ndash;20: see compare.csv &hellip;</td></tr>
<tr><td>21</td><td>28.01</td><td>28.01</td><td>30.25</td><td>30.25</td><td>32.43</td><td>32.43</td><td>43.65</td><td>43.65</td><td>44.26</td><td>44.26</td><td>45</td><td>45.00</td></tr>
<tr><td>22</td><td>30.24</td><td>30.24</td><td>31.84</td><td>31.84</td><td>28.48</td><td>28.48</td><td>41.61</td><td>41.61</td><td>40.81</td><td>40.81</td><td>41.32</td><td>41.32</td></tr>
<tr><td>23</td><td>30.05</td><td>30.05</td><td>28.41</td><td>28.41</td><td>31.27</td><td>31.27</td><td>42.49</td><td>42.49</td><td>43.07</td><td>43.07</td><td>42.24</td><td>42.24</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 reports the generator's parameters, not the workbook's statistics.** None of the six columns has a workbook mean and SD that match Table 1. The largest mean difference is 1.04 (posttest 3: 43.62 in Table 1, 42.58 in the workbook), and the largest SD difference is 0.569 (posttest 1: 2.465 against 1.896). A summary computed from the workbook would match the workbook.
2. **Tables 2–5 describe 13 participants, not 23.**
   - Table 4's standard errors equal Table 1's SD / √13 in 6 of 6 columns (Pretest 1: 3.150 / √13 = 0.874). With √23 they match in 0 of 6.
   - Table 4's means times 13 are whole numbers: 411, 432, 407, 560, 554 and 567 (printed means × 13 are within 0.005 of them). Times 23 they are not.
   - All 15 Table 3 mean differences listed in `checks.py` are multiples of 1/13. Times 23, 3 of 15 are.
   - Table 2's error df is 60 = 5 × 12, and Table 5's error df is 8 = 13 − 5. Table 2's SS(time) of 2415.808 is exactly what the Table 4 means give with N = 13. The Table 4 confidence intervals use t with 12 df.
3. **The workbook does not give Table 2.** A one-way repeated-measures ANOVA on the 23 students gives SS(time) = 3911.036, error SS = 899.310, F(5, 110) = 95.676. Table 2 prints SS(time) = 2415.808, error SS = 353.359, F(5, 60) = 82.040.
4. **The workbook does not give Table 3.** For example, Pretest 1 minus Pretest 3 is 0.308 in Table 3 and −0.115 in the workbook; Pretest 1 minus posttest 3 is −12.000 against −11.222.
5. **No 13 students out of the 23 reproduce the tables.** All 1,144,066 subsets of 13 students were searched; 0 have six means equal to Table 4's, and 0 equal Table 1's.
6. **Value pattern.** All cells have at most two decimals; scores run from 26.92 to 50.51; 3 of 138 are whole numbers. The paper does not state the maximum score of the tests.

## Not explained

- **Draws 0–137.** The 138 draws before the first column match nothing in the workbook or the paper. The count equals six columns of 23, but nothing here shows what they were used for.
- **N = 13 against N = 23.** Tables 2–5 are consistent with 13 participants whose scores were whole numbers (the Table 4 means are sums of whole numbers over 13). The paper reports 23 participants and the workbook has 23 rows with decimal scores. This repository does not show where the 13 come from.
- **Table 1's N and statistics.** Table 1 states N = 23 with means and SDs that equal the generator's parameters rather than the workbook's statistics.

## Open checks

- Whether an earlier version exists (a thesis, preprint or conference paper by the same authors). A web search for one found none; it was not exhausted.
- Whether the authors hold raw score sheets or SPSS files, and whether those match the workbook or Tables 2–5.
- Whether the earlier Europe PMC table screen's result for Tables 1–5 (no generator match) still holds; it was not re-run here.
- The paper's qualitative interviews (four students) are not analysed here.

## Technical notes

- The generator is NumPy's legacy `RandomState` (`np.random.seed(0)`), whose `normal` uses the polar method and caches the second value of each pair. The screen's name for the stream is `numpy_legacy:normal:even`: the first block starts at draw 138, an even position, so 69 whole pairs come before it. Consecutive `np.random.normal(..., 23)` calls continue one stream, so the 138 skipped draws are equivalent to a single `np.random.normal(0, 1, 138)` call.
- Each value is `mean + sd * z`, with `z` the standard-normal stream draw at that position.
- The automatic replay kit fitted posttest 3 with SD 3.527 and set two cells (students 19 and 20) aside; with Table 1's printed SD of 3.525 all 23 cells reproduce, so `replay.py` uses 3.525.
- `replay.py` compares `f"{generated:.2f}"` with the printed text; `compare.csv` holds the exact generated values (`repr` of the float) and `diff` = published − generated.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0317518.s001.xlsx [Sheet1], column 'Pretest 1' | `np.random.seed(0)`, then `np.random.normal(31.62, 3.15, 161)` | — | 138–160 | 23 of 23 |
| F1B2 | pone.0317518.s001.xlsx [Sheet1], column 'Pretest 2' | `np.random.seed(0)`, then `np.random.normal(33.23, 2.166, 184)` | — | 161–183 | 23 of 23 |
| F1B3 | pone.0317518.s001.xlsx [Sheet1], column 'Pretest 3' | `np.random.seed(0)`, then `np.random.normal(31.31, 1.75, 207)` | — | 184–206 | 23 of 23 |
| F1B4 | pone.0317518.s001.xlsx [Sheet1], column 'posttest 1' | `np.random.seed(0)`, then `np.random.normal(43.08, 2.465, 230)` | — | 207–229 | 23 of 23 |
| F1B5 | pone.0317518.s001.xlsx [Sheet1], column 'posttest 2' | `np.random.seed(0)`, then `np.random.normal(42.62, 3.15, 253)` | — | 230–252 | 23 of 23 |
| F1B6 | pone.0317518.s001.xlsx [Sheet1], column 'posttest 3' | `np.random.seed(0)`, then `np.random.normal(43.62, 3.527, 276)` | — | 253–275 | 21 of 21 |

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
| `pbl_writing_scores.csv` | S1 Raw data, transcribed with the paper's column names |
| `replay.py` | regenerates all 138 cells with NumPy only; writes `compare.csv`; exits non-zero on a mismatch |
| `compare.csv` | published, generated (exact) and diff for every cell |
| `checks.py` | consistency checks of Tables 1–5 against the workbook; needs `scipy` |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the workbook and the article XML (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) received no specific funding for this work."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
