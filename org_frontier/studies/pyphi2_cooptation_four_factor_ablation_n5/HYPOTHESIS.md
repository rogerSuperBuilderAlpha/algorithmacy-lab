# Study 25: Four-Factor Cooptation Ablation in a 5-Unit Triadic Platform

## Pre-registered Hypotheses

1. **H1 (Single-mode ordering under IIT_4_0_2026):** Among the four pure cooptation modes (threat, blackmail, inspiration, reason), pure `reason` achieves the highest mean `phi_s` across all noise levels and states, strictly exceeding `threat`, `blackmail`, and `inspiration`.
2. **H2 (Pairwise reason-blending dominance):** Under `IIT_4_0_2026`, every pairwise combination containing `reason` (`reason+inspiration`, `reason+blackmail`, `reason+threat`) yields strictly higher mean `phi_s` than every non-reason pair (`threat+blackmail`, `threat+inspiration`, `blackmail+inspiration`).
3. **H3 (Full four-way cooptation non-collapse):** The equal four-way blend (`all_four`) retains strictly positive mean `phi_s > 0` at every tested noise level (`eps in [0.08, 0.14, 0.22]`) under `IIT_4_0_2026`, lying strictly between `threat` and `reason`.

## Design
- System size: `n = 5` binary units (3 participants: U0, U1, U2; 2 platform-mediation units: P0, P1).
- 11 cooptation regimes: 4 pure modes + 6 pairwise blends + 1 equal 4-way blend.
- 3 noise levels: `eps in [0.08, 0.14, 0.22]`.
- 4 probe states: `(0,0,0,0,0)`, `(1,0,1,0,1)`, `(1,1,0,1,0)`, `(1,1,1,1,1)`.
- 2 formalisms: `IIT_4_0_2023` and `IIT_4_0_2026`.
- Total: 264 SIA evaluations + 11 bit-flip invariance checks, cross-validated on PyPhi 2.0 `main` (`bffcf18e`) and PR #185 (`20f48af6b`).
