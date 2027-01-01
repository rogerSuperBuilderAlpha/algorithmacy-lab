# Study 31 Findings: Oracy, Literacy, and Algorithmacy Triadic Coordination Architectures (n = 6)

**Completed:** 2026-12-29 02:56 EST
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)

## Verification & Performance
- **Differential agreement:** 96/96 exact within `1e-12` (`max_diff = 2.22e-16`).
- **Bit-flip invariance:** 8/8 passed on both `main` (`max_diff = 0.00e+0`) and PR #185 (`max_diff = 0.00e+0`).
- **Runtime & memory:** PR #185 ran in `2.864s` vs `main` `5.272s` (1.84x faster); peak memory `3.028 MB` vs `17.922 MB` (5.92x lower).

## Mean phi_s Results (PR #185 = main)
### IIT_4_0_2026
| eps | oracy_dyadic | literacy_moderated | algorithmacy_cooptive | algorithmacy_reason |
|---|---:|---:|---:|---:|
| 0.04 | 0.0296 | 0.0000 | 0.1492 | 0.3534 |
| 0.1 | 0.0249 | 0.0000 | 0.1089 | 0.9120 |
| 0.18 | 0.0180 | 0.0000 | 0.0669 | 0.6509 |

### IIT_4_0_2023
| eps | oracy_dyadic | literacy_moderated | algorithmacy_cooptive | algorithmacy_reason |
|---|---:|---:|---:|---:|
| 0.04 | 0.0296 | 0.0000 | 0.1492 | 2.2100 |
| 0.1 | 0.0249 | 0.0000 | 0.1089 | 1.3520 |
| 0.18 | 0.0180 | 0.0000 | 0.0669 | 0.6509 |

## Hypothesis Verdicts
- **H1:** Partially refuted: `algorithmacy_reason` indeed achieves the highest mean `phi_s` at all noise levels (`0.3534`, `0.9120`, `0.6509` under `IIT_4_0_2026`), but `literacy_moderated` collapses to `0.0000` (lower than `oracy_dyadic` at `0.0296`/`0.0249`/`0.0180`). Notably, `algorithmacy_reason` peaks at `eps=0.10` (`0.9120`) under `IIT_4_0_2026` vs monotonically decreasing under `IIT_4_0_2023` (`2.2100 -> 1.3520 -> 0.6509`) because differentiation binds at low noise (`eps=0.04`).
- **H2:** Confirmed: under `IIT_4_0_2026` at `eps = 0.10`, `algorithmacy_cooptive` (`0.1089`) exceeds `literacy_moderated` (`0.0000`) across all noise levels.
- **H3:** Confirmed (0/96 diffs, 0/8 invariance failures, 1.84x speedup, 5.92x lower peak memory).
