# "Or" readers switch on at e = 0.78 for (3,1) and e = 0.82 for (2,1); (2,1) peaks at 0.84 (0.023728), not 0.85

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state, r = 0.1, "or" readers, flip probability e on a 0.01 grid from 0.75 to 0.90 (32 cases). Hypotheses committed first (`e74365c574cb6c92c50136dd4cc57de444a63842`).
Results: `results/results.json`. Control gate passed: the eight grid points shared with `noisy_readers_fine` and `noisy_readers_beyond` match to 1e-6.
Disclosure: while timing the code I saw one number before committing, "or" (3,1) at e = 0.78 is 0.000800; H1 and H3 are not blind at that point.

**Scores: H1–H6 all supported.**

## Whole Φ ("or", r = 0.1)

| e | 0.77 | 0.78 | 0.79 | 0.80 | 0.81 | 0.82 | 0.83 | 0.84 | 0.85 | 0.86 | 0.90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (3,1) | 0 | 0.000800 | 0.000568 | 0.000561 | 0.000553 | 0.000546 | 0.000539 | 0.000532 | 0.000524 | 0.000517 | 0.000489 |
| (2,1) | 0 | 0 | 0 | 0 | 0 | 0.001710 | 0.012425 | 0.023728 | 0.017006 | 0.015617 | 0.010443 |

- **H1 SUPPORTED.** (3,1) is 0 at 0.75, 0.76, 0.77 and first above 0 at 0.78.
- **H2 SUPPORTED.** (2,1) is 0 up to 0.81 and first above 0 at 0.82.
- **H3 SUPPORTED.** (3,1) never rises after 0.78; the peak is the first on point (0.000800).
- **H4 SUPPORTED.** (2,1) is largest at 0.84 (0.023728), then falls to 0.017006 at 0.85.
- **H5 SUPPORTED.** For both pairs the on points are one run to 0.90.
- **H6 SUPPORTED.** At every on point the state with the largest full-group φ is 01110 (S = 0, P1–P3 = 1, L = 0).

## Post-hoc (after seeing results.json; not scored)

- (3,1) drops 29% between 0.78 and 0.79 (0.000800 to 0.000568), then falls by 7.3×10⁻⁶ per 0.01 step at the start and 7.0×10⁻⁶ at the end (0.89→0.90): nearly a straight line.
- (2,1) climbs in three steps of about 0.011 (0.001710, 0.012425, 0.023728), then drops 0.006722 at 0.85 and falls by 0.001389, 0.001350, 0.001312, 0.001275, 0.001237 per step from 0.85. The 0.84 peak is 93.2% of the "and" (2,1) value 0.025461.
- The strongest unit changes from the learner alone (1.000000) at 0.81 to {S, P1, P2, P3} (1.022550) at 0.82 for (3,1), the same e where (2,1) switches on. I did not test whether the two are linked.

## Limits

r = 0.1 only, two quota pairs, one reader rule, flip noise 0 on the learner. Locations are to 0.01. The first on point is where Φ exceeds 1e-9 on the grid; the exact switch is somewhere between that point and the one before. Nothing here explains why the value collapses after 0.78 or peaks at 0.84.

## Reproduce

`python org_frontier/studies/or_switch_on_grid/run.py --quick`, then `run.py --write`.
