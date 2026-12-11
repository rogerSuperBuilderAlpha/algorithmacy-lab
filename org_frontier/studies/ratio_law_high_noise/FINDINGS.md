# ratio_law_high_noise — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses were committed first (`ba29ce92`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3 all refuted, each by the same single case (2-of-4 at η = 0.49).** C1 passed.
The other 15 of 16 runs follow the ratio law from #1391 exactly.

| hub | η = 0.35 | 0.40 | 0.45 | 0.49 |
|---|---:|---:|---:|---:|
| 2-of-3 | 0.025865326 | 0.017987073 | 0.009124579 | 0.001811452 |
| 2-of-4 | 0.020433379 | 0.013068335 | 0.006051024 | **−0.021611355** (law: 0.001109708) |
| 3-of-4 | 0.004798518 | 0.003845097 | 0.002215583 | 0.000483063 |
| 3-of-5 | 0.004333444 | 0.003197881 | 0.001683227 | 0.000339087 |

All values are exact Φ for the all-off state. Every value except the bold one equals the ratio-law
prediction within 1e-9, with the single-voter cut {P1} / rest, Φ on the cause side, and both specified
states all-off.

**The exception.** For 2-of-4 at η = 0.49:

- the specified effect state switches from all-off to hub-on (`10000`), while the cause state stays
  all-off;
- the effect-side φ turns negative (−0.021611355) and becomes Φ; the cause side is 0.004475042;
- the weakest cut changes from {P1} / rest to {S} / rest (the hub cut off from the parties).

This is the same kind of jump as OR hubs above η* (#1381, #1384): a switch of the specified effect
state to hub-on, giving a negative Φ.

- **H1 REFUTED.** 15 of 16 match the law; 2-of-4 at 0.49 does not.
- **H2 REFUTED.** 2-of-4 at 0.49 has effect state hub-on.
- **H3 REFUTED.** 2-of-4 at 0.49 has Φ < 0.

The pre-registered guess that 2-of-4 would be the first to switch, if any did, was right.

## What this means

The ratio law is not a universal formula for k-of-n hubs. It holds until the hub's specified effect
state flips to on, as for OR hubs. 2-of-4 (quota 2 of 4) flips somewhere between η = 0.45 and 0.49;
2-of-3, 3-of-4 and 3-of-5 did not flip by 0.49. The flip point for 2-of-4 is not located here.

## Limits

Four hubs, four noise levels, all-off state. The flip point is bracketed only to (0.45, 0.49]. Why
the low-quota hub flips and the others do not is not derived.
