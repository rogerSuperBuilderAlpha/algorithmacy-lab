# weighted_ratio_law — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The conjecture, predictions (`formulas.py`) and hypotheses
were committed first (`e156453e`). Results: `results/run_output.txt`, `results/results.json`. The
scored run was the first run.

**Scores: H1 refuted, H2 refuted, H3 supported.** C1 passed.

| weights | quota | η | predicted | PyPhi Φ | match | cut |
|---|---:|---:|---:|---:|---|---|
| (2,1,1) | 2 | 0.1 | 0.017671800 | 0.017671800 | yes | {P3} / rest |
| (2,1,1) | 2 | 0.2 | 0.023836008 | 0.023836008 | yes | {P3} / rest |
| (2,1,1) | 3 | 0.1 | 0.010582794 | **0.016637715** | no | {S,P1} / {P2} / {P3} |
| (2,1,1) | 3 | 0.2 | 0.014220910 | **0.023508461** | no | {S,P1} / {P2} / {P3} |
| (2,1,1,1) | 2 | 0.1 | 0.024282548 | 0.024282548 | yes | {P2} / rest |
| (2,1,1,1) | 2 | 0.2 | 0.029298973 | 0.029298973 | yes | {P2} / rest |
| (2,1,1,1) | 3 | 0.1 | 0.006615406 | 0.006615406 | yes | {P2} / rest |
| (2,1,1,1) | 3 | 0.2 | 0.008896660 | 0.008896660 | yes | {P2} / rest |
| (3,1,1,1) | 3 | 0.1 | 0.000743447 | 0.000743447 | yes | {P2} / rest |
| (3,1,1,1) | 3 | 0.2 | 0.001990618 | 0.001990618 | yes | {P4} / rest |

P1 is the heavy voter; P2–P4 have weight 1.

- **H1 REFUTED.** 8 of 10 match within 1e-9. Both (2,1,1) quota-3 cases miss: the true Φ is about
  1.6 times the prediction.
- **H2 REFUTED.** In the two (2,1,1) quota-3 cases the weakest cut is a three-part cut, not a single
  voter. In the other eight it is a single light voter. (Scoring correction: the first scored run's H2 check only recognised single-voter cuts printed as
  `{P2,S…}`, not the same kind of cut printed as `{SP1P2,P3}`. A later correction commit widened the
  pattern and made the script print a per-case "single light-voter cut" line. The re-run gives the
  same numbers and the same scores; it marks 8 cases yes and the two quota-3 cases no. The first
  run's output is otherwise identical. The verdict never depended on this, because the quota-3
  cases fail on substance.)
- **H3 SUPPORTED.** In all ten, Φ is the cause-side φ.

## What this means

The naive weighted ratio law works in 8 of 10 cases, including all three four-voter hubs, but fails
for (2,1,1) with quota 3. That hub needs the heavy voter plus one light voter, so either light voter
alone is pivotal. There, a three-part cut separating both light voters gives a weaker link than any
single-voter cut. The predicted single-voter value is smaller than the true Φ, which fits PyPhi
picking the weakest cut by a size-adjusted score rather than by the raw value; this was not checked
here.

## Limits

Five weighted rules at two noise levels. The 1/N factor is still unexplained, and the reason the
three-part cut wins for (2,1,1) quota 3 is a reading, not a test.
