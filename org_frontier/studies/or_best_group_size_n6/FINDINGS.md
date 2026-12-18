# or_best_group_size_n6 — findings

Hypotheses: `hypotheses.md` (commit `3148fbda`, pushed before any code). Script: `run.py`
(commit `4113a14d`). Full run: `python -m org_frontier.studies.or_best_group_size_n6.run --jobs 2 --write`
(about 12 min on this box); output in `results/run_output.txt` and `results/results.json`.
CI runs `--quick` (control C1 only, under 10 s).

**Verdict: H1, H2, H3, H6 supported; H4, H5 refuted (4/6).** The floor(1/η) best-size law reaches
six parties for OR hubs. It does not carry over to hubs that need two votes: those are best at the
smallest size scored (n = 2, where k = 2 is AND) at every noise level.

## Controls

- C1 PASS: OR3 = 0.740343, OR4 = 0.740343 at η = 0.25.
- C2 PASS: OR2..OR5 at η = 0.18 reproduce #1439 (0.959778, 1.180527, 1.290710, 1.322977).

## Part 1 — OR hubs up to six parties (whole Φ, max over reachable states)

| n | η = 0.18 | η = 0.15 |
|---|---|---|
| 2 | 0.959778 | 1.106198 |
| 3 | 1.180527 | 1.410402 |
| 4 | 1.290710 | 1.598456 |
| 5 | **1.322977** | 1.698359 |
| 6 | 1.301810 | **1.732326** |

Every maximum is at the all-off state.

- **H1 SUPPORTED.** At η = 0.18, OR5 beats OR6 by 0.021168 and is the best of n = 2..6
  (floor(1/0.18) = 5).
- **H2 SUPPORTED.** At η = 0.15, OR6 beats OR5 by 0.033967 and is the best of n = 2..6
  (floor(1/0.15) = 6).
- **H3 SUPPORTED.** At η = 0.15, Φ rises at every step from n = 2 to n = 6.

## Part 2 — k = 2 threshold hubs

| n | η = 0.18 | η = 0.23 | η = 0.29 | η = 0.40 |
|---|---|---|---|---|
| 2 (AND) | **0.959778** (111) | **0.738671** (111) | **0.510039** (111) | **0.189385** (111) |
| 3 | 0.035962 | 0.036551 | 0.033017 | 0.017987 |
| 4 | 0.036053 | 0.034397 | 0.028590 | 0.013068 |
| 5 | 0.033350 | 0.029852 | 0.022829 | 0.008768 |

n = 3..5 maxima are at the all-off state; n = 2 maxima are at all-on (111).

- **H4 REFUTED.** The best k = 2 size is n = 2 at every η (margins 0.923725, 0.702120, 0.477022,
  0.171398), not floor(1/η) = 5, 4, 3, 2. It matches only at η = 0.40, where floor(1/η) = 2.
- **H5 REFUTED.** The prediction that two-vote hubs favor larger groups is wrong in direction: the
  best k = 2 size is never larger than the best OR size, and is smaller at η = 0.18, 0.23, 0.29.
- **H6 SUPPORTED.** The best k = 2 score falls as noise rises: 0.959778 > 0.738671 > 0.510039 >
  0.189385.

## What this means

- The OR size law now holds on both sides of the n = 5 / n = 6 boundary: five parties win at
  η = 0.18, six win at η = 0.15. The n = 5 vs n = 6 crossing lies between the two, consistent with the
  pairwise crossing at η = 1/6 ≈ 0.167 that the law implies (not scored directly here).
- The law is about OR hubs, not about group size in general. The k = 2 numbers at n = 2 equal the OR2
  numbers to six decimals (0.959778, 0.738671, 0.510039, 0.189385), with the maximizing state flipped
  from 000 to 111. That is expected: a 2-of-2 hub is AND, the on/off mirror image of 2-party OR. Once a
  two-vote hub is not unanimous (n ≥ 3), whole Φ collapses to 0.008768–0.036551. Against the #1439 OR scores for the same size, that is 16 to
  40 times lower at η = 0.18–0.29 (e.g. OR5 1.322977 vs 0.033350 at η = 0.18). At η = 0.40 the OR hubs
  have collapsed too (OR3 0.023283, OR4 0.009264, OR5 0.003698), and k = 2 is higher than OR at n = 4
  and n = 5 (0.013068, 0.008768).
- Not pre-registered, reported as description only: among n = 3..5 the k = 2 peak is n = 4 at
  η = 0.18 (ahead of n = 3 by only 0.000091) and n = 3 at η = 0.23, 0.29 and 0.40.

## Environment note (disclosed)

The box was replaced mid-run and Graphillion could not be built from source (no compiler headers).
PyPhi `b78d0e342` was installed with `--no-deps` plus its wheel dependencies, and a minimal stub
`graphillion.py` whose `setset` raises if called. Graphillion is imported only by PyPhi's
relations and combinatorics modules; whole-system `new_big_phi.sia` does not call it, and any call
would have crashed rather than return a number. Same disclosure as #1420, #1421 and #1448. The repo's
helper functions (`input_tpm`, `table_of`, `labels_for`, `cm_numeric`, `reachable_states`) were
run from verbatim local copies; C1 and C2 reproduce the published values exactly.
