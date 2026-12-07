# flip_point_formula — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses and predicted values committed first (`fd0b0892`).
Results: `results/run_output.txt`, `results/results.json`. A first background launch ended with no
output and no result. The run reported here is the first complete run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed.

**The rule.** From the all-off state of a symmetric OR_n hub with input noise η, let
q = 1 − (1 − η)^n. The sign flip happens where

(1 − q) · log2((1 − q) · 2^(n+1)) = q · log2(2q / (1 − 2^−n)).

The left side is the effect-side intrinsic information of "all off". The right side is that of
"hub on, parties off".

| n | predicted η* | check |
|---|---:|---|
| 2 | 0.409062235 | inside #1382 bracket (C1) |
| 3 | 0.357989281 | inside #1382 bracket (C1) |
| 4 | 0.320830270 | inside #1382 bracket (C1) |
| 5 | 0.291647825 | Φ = 0.448609 at η* − 1e-4, −0.195059 at η* + 1e-4 (H1) |
| 6 | 0.267996549 | effect state switches 0000000 → 1000000 (H2) |
| 7 | 0.248444701 | effect state switches 00000000 → 10000000 (H2) |

- **H1 SUPPORTED.** OR5's whole Φ flips sign within 1e-4 of the predicted point.
- **H2 SUPPORTED.** For n = 5, 6 and 7, the specified effect state is all-off at η* − 1e-5 and hub-on
  at η* + 1e-5.
- **H3 SUPPORTED.** PyPhi's II_e at η* − 1e-5 equals the formula to 12 printed digits: 0.626512399106,
  0.661527212180 and 0.692914996061.

## What this means

- The flip point of symmetric OR hubs is fixed by a one-line condition on η and n. It falls as the
  group grows, from 0.409 for two parties to 0.248 for seven.
- The condition involves only the effect side and only two candidate states. It does not depend on
  any cut. That fits #1383, where every cut jumped together.
- The 1/(n + 1) tie rule from #1380 is a separate result. It concerns the size of Φ below η*, not
  where Φ flips.

## Limits

Symmetric OR hubs, all-off state only. Whole Φ was checked for n ≤ 5; n = 6 and 7 were checked on the
specified state only. Disclosure: the formula was derived from an exploratory look at OR3's
repertoires. n = 2–4 were seen to agree before registration, so only n = 5–7 are out-of-sample.
