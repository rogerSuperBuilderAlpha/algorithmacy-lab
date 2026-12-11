# heavy_light_pair_errors — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`e4b9509d`). Results: `results/run_output.txt`, `results/results.json`. The scored run was
the first run. `run.py` is adapted from `light_pair_errors` (#1376). Only the weights, the scored
hypotheses and the cause/effect readings changed.

**Scores: H1, H2 and H4 supported; H3 refuted (3 of 4).** We predicted all four would hold.

Weights (1, 2, 1): P2 is heavy. Light P1 and heavy P2 share mistakes with weight ρ, and P3 is
independent. Quotas 2 and 3 gave the same whole Φ at every point (H4).

| ρ | whole Φ, η = 0.1 | whole Φ, η = 0.2 | MIP | binding side |
|---:|---:|---:|---|---|
| 0 | 0.017672 | 0.023836 | {P1} \| rest and {P3} \| rest (mirror tie) | cause |
| 0.001 | 0.017654 | 0.023811 | {P3} \| rest | cause |
| 0.25 | 0.013185 | 0.017727 | {P3} \| rest | cause |
| 0.5 | 0.008744 | 0.011722 | {P3} \| rest | cause |
| 0.75 | 0.013220 | 0.023508 | {P1}, {S P2}, {P3} (3 parts) | cause |
| 1 | 0.000000 | 0.000000 | {P3} \| rest | — |

- **C1 PASS.** ρ = 0 reproduces #1374.
- **C2 PASS.** Each reported partition recomputes to the reported φ.
- **H1 SUPPORTED.** No jump: Φ moves by 0.000018 (η = 0.1) and 0.000025 (η = 0.2) from ρ = 0 to
  0.001.
- **H2 SUPPORTED.** At ρ = 0.001 the mirror tie is broken in every case, and the cut that splits
  off the independent light party P3 wins.
- **H3 REFUTED.** Sharing between a light and the heavy party *lowers* whole Φ, all the way to 0 at
  ρ = 1. That is the opposite of sharing between the two light parties (#1376). The fall is not
  monotone. At ρ = 0.75 the MIP changes to a 3-part cut and Φ rises again (0.013220 and 0.023508),
  then drops to 0 at ρ = 1.
- **H4 SUPPORTED.** Quotas 2 and 3 agree at every (η, ρ).

In every case with Φ > 0, the cause side binds (φ_s = cause φ). At ρ = 0.75 the effect side is
large (0.369358 and 0.317226) compared with the cause side.

## Contrast

With the same weights and rules, *which* pair shares mistakes decides the direction:

- two light parties sharing raises Φ (+70% at η = 0.2, #1376);
- a light and the heavy party sharing lowers it to 0 at ρ = 1.

## Limits

One weight pattern, three parties, two noise levels, six ρ values, the max-φ state only. The bump
at ρ = 0.75 is from one grid point per η, and its location is not resolved.
