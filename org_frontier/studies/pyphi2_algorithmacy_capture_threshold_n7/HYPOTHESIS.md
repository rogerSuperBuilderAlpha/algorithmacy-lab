# Study 38: Platform Capture Phase Transition in a 7-Unit Triadic System (n=7)

## Pre-Registered Hypotheses

Model: 7-unit triadic platform system (unit 0 = Platform hub P, units 1..6 = 6 agents A0..A5 arranged in a ring coupled to P) at `eps = 0.08`. Sweep capture intensity `alpha in (0.0, 0.25, 0.50, 0.75, 1.0)` interpolating each agent's ON probability linearly between mutual peer-platform parity `XOR(P, A_{i-1}, A_{i+1})` (`alpha = 0.0`, deliberative reason) and unilateral platform broadcast `P` (`alpha = 1.0`, full capture), while P computes noisy parity of alternating agents `(A0, A2, A4)`. Evaluated across 8 representative states under both `IIT_4_0_2026` and `IIT_4_0_2023` (80 SIA evaluations + 5 unit-permutation invariance checks).

Hypotheses:
- **H1:** Under `IIT_4_0_2026`, mean whole-system `phi_s` declines monotonically as `alpha` increases from `0.0` to `1.0`.
- **H2:** Under `IIT_4_0_2026`, at least 50% of `alpha = 0.0` mean `phi_s` is already lost by `alpha = 0.50`.
- **H3:** At `alpha = 1.0` (complete unilateral broadcast capture), mean `phi_s` drops below `0.05` under `IIT_4_0_2026`, whereas `alpha = 0.0` remains above `0.20`.
