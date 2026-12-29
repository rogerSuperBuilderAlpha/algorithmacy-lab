# Study 25 Findings: Four-Factor Cooptation Ablation (n = 5)

## Verification Summary
- **PyPhi targets:** `main` (`bffcf18e`) vs PR #185 (`20f48af6b`)
- **Evaluations:** 264 SIA evaluations (11 modes x 3 noises x 4 states x 2 formalisms) + 11 bit-flip invariance checks
- **Differential agreement:** 0/264 differences (`maxDiff = 4.44e-16`)
- **Invariance:** 0/11 bit-flip failures (`max_inv = 0.00e+00`)
- **Performance:** PR #185 ran in `9.61 s` (peak `7.58 MB`) vs `main` `16.91 s` (peak `8.31 MB`) — **1.76x faster**.

## Mean `phi_s` under `IIT_4_0_2026` (across 3 noises x 4 states = 12 evals/mode)
| Mode | Mean `phi_s` |
|---|---|
| `reason` | `0.494426` |
| `all_four` | `0.171260` |
| `reason+inspiration` | `0.165104` |
| `reason+threat` | `0.157959` |
| `threat+inspiration` | `0.143182` |
| `reason+blackmail` | `0.112636` |
| `blackmail+inspiration` | `0.066666` |
| `blackmail` | `0.040680` |
| `inspiration` | `0.030743` |
| `threat+blackmail` | `0.023282` |
| `threat` | `0.022043` |

## Hypothesis Verdicts
- **H1 (CONFIRMED):** Pure `reason` (`0.494426`) strictly exceeds `blackmail` (`0.040680`), `inspiration` (`0.030743`), and `threat` (`0.022043`) by 12x to 22x.
- **H2 (REFUTED):** `threat+inspiration` (`0.143182`) exceeds `reason+blackmail` (`0.112636`). Blending coercive AND-lock (`threat`) with broadcast OR-amplification (`inspiration`) creates an intermediate stochastic threshold that lifts integration 4.7x to 6.5x above either component alone.
- **H3 (CONFIRMED):** `all_four` stays strictly positive at every noise level (`eps=0.08`: `0.224608`, `eps=0.14`: `0.180231`, `eps=0.22`: `0.108941`) and ranks second overall (`0.171260`), strictly between `threat` and `reason`.
