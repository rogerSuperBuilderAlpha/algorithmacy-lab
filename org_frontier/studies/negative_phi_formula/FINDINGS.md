# negative_phi_formula — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The derivation, predictions and hypotheses were committed
first (`f8356c75`). Results: `results/run_output.txt`, `results/results.json`. The scored run was the
first run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed.

**Formula.** Above the switch point of #1394, the all-off Φ of a k-of-n hub is

Φ = (1 − A0) · log2((1 − A0) / (1 − Ā)),

with A_m = P(fewer than k observed yeses | m parties on) and Ā = Σ_m C(n, m) A_m / 2^n.

| hub | η | predicted | PyPhi Φ | cause-side φ |
|---|---:|---:|---:|---:|
| 2-of-4 | 0.47 | −0.064486657 | −0.064486657 | 0.014301357 |
| 2-of-5 | 0.45 | −0.094822606 | −0.094822606 | 0.019236742 |
| 2-of-5 | 0.48 | −0.036902269 | −0.036902269 | 0.006666156 |
| 2-of-6 | 0.42 | −0.128313314 | −0.128313314 | 0.026030788 |
| 3-of-6 | 0.48 | −0.053486859 | −0.053486859 | 0.002639985 |

- **H1 SUPPORTED.** All five match within 1e-9.
- **H2 SUPPORTED.** All five use the hub cut {S} / rest, and Φ is the effect-side φ.
- **H3 SUPPORTED.** All five have effect state hub-on and cause state all-off.

## What this means

With #1391 (below the switch), #1394 (the switch point) and this result (above it), the all-off Φ of
every symmetric threshold hub tested has a closed form at every noise level tested (η < 0.5). Below the switch it is
the single-voter ratio law; at the switch it jumps; above it, it is the cost of cutting the hub off
from its inputs, measured at the hub-on outcome. The negative sign comes from the formula itself:
the hub-on outcome is less likely with the real inputs (1 − A0) than with random ones (1 − Ā).

## Limits

Five new cases, n ≤ 6, all-off state, symmetric hubs. The cause-side value above the switch is not
derived.
