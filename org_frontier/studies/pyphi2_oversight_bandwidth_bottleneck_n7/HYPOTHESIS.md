# Study 26: Oversight Bandwidth Bottleneck in a 7-Unit Algorithmic Organization

## Pre-registered Hypotheses

1. **H1 (Decoupled collapse at gamma = 0.0):** When oversight coupling bandwidth is zero (`gamma = 0.0`), the 7-unit system splits into operational and oversight components and `phi_s == 0.0` across all noise levels and states.
2. **H2 (Integration gain with oversight bandwidth):** Under `IIT_4_0_2026`, mean `phi_s` at full coupling (`gamma = 1.0`) strictly exceeds mean `phi_s` at weak coupling (`gamma = 0.25`) at every tested reporting noise level.
3. **H3 (Noise attenuation):** At full coupling (`gamma = 1.0`), increasing reporting noise from `eps = 0.10` to `eps = 0.24` strictly reduces mean `phi_s`.

## Design
- System size: `n = 7` binary units (5 operational agents A0..A4 in a deliberative parity ring + 2 oversight/audit units O0, O1).
- 5 oversight bandwidth weights: `gamma in [0.0, 0.25, 0.50, 0.75, 1.0]`.
- 3 reporting noise levels: `eps in [0.10, 0.16, 0.24]`.
- 4 probe states: `(0,0,0,0,0,0,0)`, `(1,0,1,0,1,0,1)`, `(1,1,0,1,0,1,0)`, `(1,1,1,1,1,1,1)`.
- Formalism: `IIT_4_0_2026`.
- Total: 60 `n=7` SIA evaluations + 5 bit-flip invariance checks, cross-validated on PyPhi 2.0 `main` (`bffcf18e`) and PR #185 (`20f48af6b`).
