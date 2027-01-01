# Findings — Stochastic Resonance and Noise Curves across Cooptation Regimes under PyPhi 2.0 (n = 5)

**Study path:** `org_frontier/studies/pyphi2_noise_resonance_cooptation_n5/`
**Date:** 2026-12-28
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Invariance Failures |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 512 SIA + 16 inv | 49.733 | 23.987 | 0 / 16 (`max_err = 0.0`) |
| PR #185 (`20f48af6`) | 512 SIA + 16 inv | 24.857 | 6.909 | 0 / 16 (`max_err = 0.0`) |

- **Cross-version parity:** 0 / 512 grid discrepancies above `1e-12` (`max |diff| = 2.22e-16`).
- **PR #185 speedup and memory:** 2.00x faster runtime, 3.47x lower peak traced memory.

## Noise Curves (Mean `phi_s` across 8 Stratified States)

### `IIT_4_0_2023`
| Regime | `0.005` | `0.02` | `0.05` | `0.10` | `0.15` | `0.25` | `0.35` | `0.45` | Peak `eps` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `reason_xor` | 0.4963 | 0.4834 | 0.4505 | 0.3771 | 0.2908 | 0.1346 | 0.0438 | 0.0069 | `0.005` |
| `inspiration_maj` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | `0.005` |
| `blackmail_asym` | 0.9682 | 0.8776 | 0.7165 | 0.5007 | 0.3397 | 0.1388 | 0.0439 | 0.0069 | `0.005` |
| `threat_and` | 0.4824 | 0.4326 | 0.3460 | 0.2340 | 0.1539 | 0.0593 | 0.0178 | 0.0027 | `0.005` |

### `IIT_4_0_2026`
| Regime | `0.005` | `0.02` | `0.05` | `0.10` | `0.15` | `0.25` | `0.35` | `0.45` | Peak `eps` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `reason_xor` | 0.0181 | 0.0729 | 0.1850 | 0.3771 | 0.2908 | 0.1346 | 0.0438 | 0.0069 | `0.10` |
| `inspiration_maj` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | `0.005` |
| `blackmail_asym` | 0.0127 | 0.0518 | 0.1350 | 0.2902 | 0.3397 | 0.1388 | 0.0439 | 0.0069 | `0.15` |
| `threat_and` | 0.0000 | 0.0004 | 0.0026 | 0.0123 | 0.0321 | 0.0593 | 0.0178 | 0.0027 | `0.25` |

## Hypothesis Outcomes
- **H1 (Interior noise peak under `IIT_4_0_2026`):** Confirmed. All three positive regimes peak at interior noise (`reason_xor` at `0.10`, `blackmail_asym` at `0.15`, `threat_and` at `0.25`), with 20x to >1000x gains over `eps = 0.005`.
- **H2 (High-noise collapse):** Confirmed. For all three positive regimes under both formalisms, mean `phi_s` at `eps = 0.45` is strictly below `eps = 0.10`. (`inspiration_maj` is identically `0.0` across all noise levels.)
- **H3 (Formalism divergence at low noise):** Confirmed. Under `IIT_4_0_2023`, `reason_xor` peaks monotonically at the lowest noise `eps = 0.005` (`0.4963`), in contrast to its interior peak at `eps = 0.10` (`0.3771`) under `IIT_4_0_2026`.
- **H4 (Invariance and parity):** Confirmed. 0 / 512 cross-version diffs (`max |diff| = 2.22e-16`), 0 / 16 invariance failures on both `main` and PR #185.
