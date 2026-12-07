# two_of_n_flip — findings

Exact IIT 4.0, PyPhi pin `b78d0e342`. Hypotheses were committed first (`6bce6c10`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3, H4 supported (4 of 4).** C1 passed.

All-off state, independent input noise η. The switch point is where the specified effect state
changes from all-off to hub-on; it was found by a 0.01 scan over 0.30–0.49 and then bisected to 1e-6.

| hub | switch point η_s | Φ at η_s − 1e-4 | ratio law there | Φ at η_s + 1e-4 | ratio law there |
|---|---:|---:|---:|---:|---:|
| 2-of-4 | 0.451808 | 0.005825396 | 0.005825396 | **−0.102543087** | 0.005799055 |
| 2-of-5 | 0.416773 | 0.006943070 | 0.006943070 | **−0.160784563** | 0.006921978 |
| 2-of-6 | 0.387807 | 0.006721087 | 0.006721087 | **−0.188998106** | 0.006703233 |

- **H1 SUPPORTED.** 2-of-4 changes state exactly once in the scan, at 0.451808, inside (0.45, 0.49],
  and Φ just above it is negative.
- **H2 SUPPORTED.** 2-of-5 switches, at 0.416773.
- **H3 SUPPORTED.** 2-of-6 switches earlier still, at 0.387807.
- **H4 SUPPORTED.** Just below each switch Φ equals the ratio law within 1e-9.

In all three hubs, across the switch, the cause state stays all-off, the effect state becomes hub-on,
and the weakest cut changes from the single-voter cut {P1} / rest to the hub cut {S} / rest. Φ jumps
from about +0.006 to between −0.10 and −0.19; the jump is larger for larger n. Each hub switched
once in the scan and stayed switched up to 0.49.

## What this means

2-of-n hubs behave like the OR hubs of #1381 and #1386, with a higher switch point: as noise rises,
the all-off Φ follows a closed form, then jumps to a negative value at a sharp point where the hub's
specified effect state flips to on. The switch point falls as n grows (0.452, 0.417, 0.388 for
n = 4, 5, 6). For comparison, the OR switch points from #1386 are 0.321, 0.292, 0.268 for n = 4, 5, 6.

## Limits

Quota 2 only, n = 4–6, all-off state. The switch points are located numerically; no formula for
them is derived or tested here. #1392's result that 2-of-3, 3-of-4 and 3-of-5 do not switch by 0.49
is not revisited.
