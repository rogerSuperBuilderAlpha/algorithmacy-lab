# Study 26 Findings: Oversight Bandwidth Bottleneck (n = 7)

## Verification Summary
- **PyPhi targets:** `main` (`bffcf18e`) vs PR #185 (`20f48af6b`)
- **Evaluations:** 60 `n = 7` SIA evaluations (5 bandwidths x 3 noises x 4 states under `IIT_4_0_2026`) + 5 bit-flip invariance checks
- **Differential agreement:** 0/60 differences (`maxDiff = 1.11e-16`)
- **Invariance:** 0/5 bit-flip failures (`max_inv = 0.00e+00`)
- **Performance:** PR #185 ran in `13.87 s` (peak `27.29 MB`) vs `main` `14.91 s` (peak `14.35 MB`) — **1.07x faster**.

## Mean `phi_s` by Oversight Bandwidth (`gamma`) and Reporting Noise (`eps`)
| `gamma` | `eps = 0.10` | `eps = 0.16` | `eps = 0.24` |
|---|---|---|---|
| `0.00` | `0.000000` | `0.000000` | `0.000000` |
| `0.25` | `0.028829` | `0.017598` | `0.008103` |
| `0.50` | `0.066008` | `0.039860` | `0.017898` |
| `0.75` | `0.311164` | `0.187352` | `0.083431` |
| `1.00` | `0.431606` | `0.272938` | `0.123660` |

## Hypothesis Verdicts
- **H1 (CONFIRMED):** Decoupled oversight (`gamma = 0.00`) yields `phi_s = 0.000000` across all 12 evaluations.
- **H2 (CONFIRMED):** Mean `phi_s` increases strictly with `gamma` at every noise level, with a sharp 4.71x superlinear jump between `gamma = 0.50` and `gamma = 0.75` and a 15.0x gain from `gamma = 0.25` to `1.00` at `eps = 0.10`.
- **H3 (CONFIRMED):** At `gamma = 1.00`, reporting noise reduces mean `phi_s` strictly from `0.431606` (`eps = 0.10`) to `0.123660` (`eps = 0.24`, 3.49x attenuation).
