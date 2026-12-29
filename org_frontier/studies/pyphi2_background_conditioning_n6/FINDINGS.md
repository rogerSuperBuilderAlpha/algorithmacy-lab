# Findings — Background Regulatory Conditioning of a Cooptation Core under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_background_conditioning_n6/`
**Date:** 2026-12-28
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Invariance Failures |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 512 subsystem SIA + 16 inv | 28.939 | 21.479 | 1 / 16 (`max_err = 0.296002`) |
| PR #185 (`20f48af6`) | 512 subsystem SIA + 16 inv | 12.123 | 3.608 | 0 / 16 (`max_err = 0.0`) |

- **Cross-version parity:** 0 / 512 grid discrepancies above `1e-12` (`max |diff| = 8.88e-16`).
- **PR #185 speedup and memory:** 2.39x faster runtime, 5.95x lower peak traced memory.
- **Invariance:** PR #185 passed 16 / 16 core-permutation and binary-relabeling checks (`max_err = 0.0`); `main` failed 1 / 16 (`max_err = 0.296002`), reproducing PW-02 under background conditioning.

## Grid Summary (Mean Core `phi_s` under `IIT_4_0_2026`)

| Regime | `bg=(0,0)`, `eps=0.05` | `bg=(1,1)`, `eps=0.05` | Ratio `(1,1)/(0,0)` | `bg=(1,1)`, `eps=0.15` |
|---|---:|---:|---:|---:|
| `reason_xor` | 0.04121 | 0.14800 | 3.59x | 0.15403 |
| `inspiration_maj` | 0.03272 | 0.07400 | 2.26x | 0.23447 |
| `blackmail_asym` | 0.05151 | 0.18500 | 3.59x | 0.35331 |
| `threat_and` | 0.01636 | 0.01770 | 1.08x | 0.07055 |

## Hypothesis Outcomes
- **H1 (Background gating span):** Confirmed. Enabling background `(1, 1)` raises `reason_xor` mean core `phi_s` by 3.59x over suppressing background `(0, 0)` (exceeding the 2x threshold).
- **H2 (Regime hierarchy):** Refuted. At `eps = 0.05` and `bg = (1, 1)`, `blackmail_asym` (`0.18500`) exceeds `reason_xor` (`0.14800`).
- **H3 (Noise attenuation):** Refuted. Raising noise from `eps = 0.05` to `0.15` increases mean core `phi_s` across all four regimes, exhibiting stochastic-resonance regularization.
- **H4 (Invariance and parity):** Parity confirmed (0 / 512 diffs, `max |diff| = 8.88e-16`); invariance confirmed on PR #185 (0 / 16 fails) and reproduces PW-02 on `main` (1 / 16 fails).
