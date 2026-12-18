# tie_tolerance_above — findings

Does the cutoff used to call normalized φ values tied (PyPhi 1e-13; 1e-12 and 1e-9 in earlier studies) change the tie set or the chosen Φ in #1510's five-voter systems above the onset? Follow-up to #1557, which did not scan these systems.
Exact IIT 4.0 whole-system Φ, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it), `--jobs 2`.
Hypotheses committed first (`4df421b3`); `study.py` and results committed in `24f4e073`. Every cut of the `SET_UNI/BI` list (7896 cuts) was evaluated in every system. `sia` is reported next to the PyPhi-key minimum; the early stop is not analysed. The study counts cuts in a tolerance window; it does not decide which cut wins among tied cuts.
Disclosure: after the hypotheses commit, `--quick` evaluated one system (1of5 at η*+5e-6); it is re-scanned and scored in the full run.

## Answer

**No: in all 176 five-voter systems above the onset the three cutoffs give the same tie set and the same Φ.** No cut lies between 1e-13 and 1e-9 of the minimum, the tie set has exactly one cut in every system, and `sia` equals the PyPhi-key minimum in 176 of 176.

Systems: the 44 five-voter non-dummy tables of #1510, state 0…0, at η*+5e-6 and the three further-above points. 176 of 176 planned systems scanned (0 not reached). The PyPhi-key minimum is negative in 176 of 176.

| quantity | result |
|---|---|
| window count (cuts with 1e-13 < ν − m ≤ 1e-9) | 0 in 176 of 176 |
| tie set size at 1e-13 = at 1e-12 = at 1e-9 | 176 of 176 |
| systems with more than one cut in PyPhi's tie set | 0 of 176 |
| largest spread inside PyPhi's tie set | 0 |
| Φ at tolerance 1e-12 and 1e-9 = Φ_key | 176 of 176 |
| sia = Φ_key | 176 of 176 |
| smallest first gap | 1.92e-04 |

Smallest and median first gap (distance of the nearest cut outside the tie set) by point:

| point | systems | smallest | median |
|---|---:|---:|---:|
| η*+5e-6 | 44 | 7.37e-04 | 6.99e-03 |
| further above, q = 0.25 | 44 | 5.61e-04 | 5.29e-03 |
| further above, q = 0.5 | 44 | 3.79e-04 | 3.56e-03 |
| further above, q = 0.75 | 44 | 1.92e-04 | 1.79e-03 |

The gap is smallest at the furthest point, where Φ is small, not just above the onset. The small gaps that #1557 found (down to 8.7e-08) were all just below the onset.

## Why the nearest untied cut shrinks with voter count near η*−5e-6 (post hoc, stored values of #1557, no new run)

#1557's stored first gaps at η*−5e-6, smallest per voter count: 4.2e-02 (2 voters), 9.3e-05 (3), 3.1e-06 (4), 8.7e-08 (5). The systems with the smallest gaps are weighted rules with small Φ there (for example n5_w11334q6: Φ_key 4.9e-05). This fits a simple reading: near the onset Φ is close to zero, and it is smaller for more voters, so the distances between cut scores shrink with it. I did not test this reading; it is an observation from stored values, not a result of this study.

## Scores

- **H1 SUPPORTED.** Window empty and tie sets identical at the three cutoffs: 176 of 176.
- **H2 SUPPORTED.** Spread below 1e-14: 176 of 176 (largest 0).
- **H3 SUPPORTED.** Exactly one cut in PyPhi's tie set: 176 of 176.
- **H4 SUPPORTED.** First gap above 1e-6: 176 of 176 (smallest 1.92e-04).
- **H5 SUPPORTED.** Φ at 1e-12 and 1e-9 equals Φ_key, and sia equals Φ_key: 176 of 176.
- **Overall: SUPPORTED (5 of 5).**

## Limits

- Five-voter non-dummy tables of #1510 at state 0…0, four points above the onset. Other states and other tables are not covered.
- The note on why gaps shrink is post hoc and untested.

Reproduce: `python -m org_frontier.studies.tie_tolerance_above.study --quick` (plan counts and one exact system); `--compute --jobs 2` for the scan (cached); without a flag to score. Outputs: `results/run_output.txt`, `results/results.json`. The per-system cache is not committed.

