# weighted_switch_test — findings

Exact IIT 4.0, PyPhi pin `b78d0e342`. Predictions (`formulas.py`) and hypotheses were committed first
(`df889997`). Results: `results/run_output.txt`, `results/results.json`. The scored run was the first
run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed.

The two all-off formulas from #1394 and #1395 carry over unchanged to weighted hubs, where the parties
are not interchangeable. They need only A0 (chance the hub stays off when all parties are off) and Ā
(the same chance averaged over all party states).

| weights | quota | predicted switch | PyPhi effect state at −1e-5 / +1e-5 |
|---|---:|---:|---|
| (2,1,1) | 2 | 0.459930 | all-off / hub-on |
| (2,1,1,1) | 2 | 0.426717 | all-off / hub-on |
| (2,2,1,1) | 3 | 0.466800 | all-off / hub-on |
| (3,1,1,1) | 3 | 0.479558 | all-off / hub-on |

Predicted never to switch below 0.5, and all-off at every scanned η from 0.30 to 0.499: (2,1,1) q3,
(2,2,1) q3, (2,1,1,1) q3, (3,1,1,1) q4.

| weights | quota | η | predicted Φ | PyPhi Φ | cut |
|---|---:|---:|---:|---:|---|
| (2,1,1) | 2 | 0.48 | −0.035601859 | −0.035601859 | {S} / rest |
| (2,1,1,1) | 2 | 0.45 | −0.091047020 | −0.091047020 | {S} / rest |
| (2,2,1,1) | 3 | 0.49 | −0.021516548 | −0.021516548 | {S} / rest |

- **H1 SUPPORTED.** All four switch points bracketed to ±1e-5.
- **H2 SUPPORTED.** All four non-switchers stay all-off.
- **H3 SUPPORTED.** All three negative values match within 1e-9 with the hub cut. The feared
  alternative, a weaker cut through the heavy party, did not appear.

## What this means

Where and how the all-off Φ of a threshold hub turns negative is fixed by two probabilities computed
from the hub's rule. The weights enter only through those two numbers; the formulas need no change
for unequal weights.

## Limits

Eight weighted hubs, n ≤ 4, all-off state. The below-switch value for weighted hubs (the ratio law of
#1391 uses symmetric counts) is not tested here.
