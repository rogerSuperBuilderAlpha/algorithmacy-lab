# Pre-registered Hypotheses — Background Regulatory Conditioning of a Cooptation Core under PyPhi 2.0 (n = 6, 4-unit core + 2 background units)

**Study path:** `org_frontier/studies/pyphi2_background_conditioning_n6/`
**Date:** 2026-12-28
**PyPhi targets:** `wmayner/pyphi` `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Design
A 6-unit binary substrate consisting of a 4-unit cooptation core `{u0, u1, u2, u3}` and 2 environmental/regulatory background units `{u4, u5}`. The background state `(w4, w5) in {(0,0), (0,1), (1,0), (1,1)}` modulates the effective coupling strength of the core from suppressed (`(0,0)`, near-independent) through partial (`(0,1)`, `(1,0)`) to fully enabled (`(1,1)`). We evaluate `System(sub, state, subset=(0, 1, 2, 3)).sia().phi` across 4 regimes (`reason_xor`, `inspiration_maj`, `blackmail_asym`, `threat_and`), 2 noise levels (`0.05`, `0.15`), all 4 background states, 8 core states, and both `IIT_4_0_2023` and `IIT_4_0_2026` (512 subsystem SIA evaluations + 16 invariance checks).

## Hypotheses
- **H1 (Background gating span):** Under `IIT_4_0_2026` at `eps = 0.05`, enabling background `(1, 1)` yields more than 2x higher mean core `phi_s` than suppressing background `(0, 0)` in `reason_xor`.
- **H2 (Regime hierarchy):** Under `IIT_4_0_2026` at `eps = 0.05` and background `(1, 1)`, `reason_xor` achieves the highest mean core `phi_s` among the four regimes.
- **H3 (Noise attenuation):** Increasing noise `eps` from `0.05` to `0.15` decreases mean core `phi_s` at background `(1, 1)` under `IIT_4_0_2026` in every regime with positive baseline `phi_s`.
- **H4 (Invariance and cross-version parity):** All 16 core-permutation and binary-relabeling invariance checks pass (`max |diff| < 1e-12`), and `main` and PR #185 match on all 512 grid points (`max |diff| < 1e-12`).
