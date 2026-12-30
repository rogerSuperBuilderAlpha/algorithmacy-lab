# Study 35 Findings: Ternary (3-State) Cooptation and Triadic Deliberation (n = 4, 81 States)

**Completed:** 2026-12-29 03:06 EST
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)

## Verification & Performance
- **Differential agreement:** 64/64 exact within `1e-12` (`max_diff = 4.44e-16`).
- **Cyclic 3-state relabeling invariance:** 4/4 passed on both `main` (`0.00e+00`) and PR #185 (`0.00e+00`).
- **Runtime & memory:** PR #185 ran in `3.674s` vs `main` `11.295s` (**3.07x faster**); peak memory `3.141 MB` vs `20.787 MB` (**6.62x lower**).

## Mean phi_s Results (PR #185 = main)
### IIT_4_0_2026
| eps | threat_clamp | blackmail_gate | inspiration_broadcast | reason_mod3 |
|---|---:|---:|---:|---:|
| 0.06 | 0.0021 | 0.0753 | 0.0059 | 0.2678 |
| 0.15 | 0.0019 | 0.1060 | 0.0436 | 0.4804 |

### IIT_4_0_2023
| eps | threat_clamp | blackmail_gate | inspiration_broadcast | reason_mod3 |
|---|---:|---:|---:|---:|
| 0.06 | 0.0021 | 1.1788 | 1.1094 | 0.6595 |
| 0.15 | 0.0019 | 0.6887 | 0.6263 | 0.4804 |
