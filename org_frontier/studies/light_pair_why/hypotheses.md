# light_pair_why — pre-registered hypotheses

Committed before any run code exists. Follow-up to #1376 (light_pair_errors), which found that when
the two light parties of a weights (1, 1, 2), quota-2 hub share mistakes, whole Φ goes up
(η = 0.2: 0.023836 at ρ = 0 to 0.040534 at ρ = 1), while in the equal-weight majority hub shared
mistakes push Φ down (#1361, #1364). #1376 offered no explanation.

Candidate explanation tested here: under the (1, 1, 2) rule the light pair matters only as a pair
(both on together reach the quota). When their mistakes are shared, they are misheard together or
not at all, so the hub's reading is more often right about the pair, and the hub's next state is
more predictable from the current state. In the majority hub each party matters alone, so pairing
mistakes does not help.

Measures, η = 0.2, ρ = 0, 0.25, 0.5, 0.75, 1, P1 and P2 sharing mistakes (error model copied from
#1364), P3 independent:
- mean hub output entropy: the binary entropy of P(S' = 1 | parties), averaged over the 8 party
  states with equal weight (a plain number from the TPM, no IIT);
- whole Φ and the whole-system effect-side intrinsic information ii_e at the max-φ state (PyPhi
  pin `b78d0e342`).

- **C1 (control).** (1, 1, 2) reproduces #1376 at ρ = 0 and 1 (0.023836, 0.040534), and the
  majority (1, 1, 1) quota 2 at ρ = 0 reproduces #1361 (0.036624), to 5e-7.
- **H1.** In the (1, 1, 2) hub, mean hub output entropy strictly falls as ρ rises over the five values.
- **H2.** In the majority hub, mean hub output entropy does not fall from ρ = 0 to ρ = 1
  (it rises or stays within 1e-9).
- **H3.** ii_e at the max-φ state rises from ρ = 0 to ρ = 1 in the (1, 1, 2) hub and falls in the
  majority hub.
