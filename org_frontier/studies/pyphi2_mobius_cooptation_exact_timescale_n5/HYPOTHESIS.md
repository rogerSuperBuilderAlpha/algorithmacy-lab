# Study 37: Exact Multi-Step Timescale Emergence on 5-Unit Mobius Cooptation Rings (n=5)

## Pre-Registered Hypotheses

Model: 5-unit 2-neighbor rings at `eps = 0.06` across timescales `t in (1, 2, 3)`, with exact rational (`fractions.Fraction`) multi-step state-by-state matrix power and exact marginalization before conversion to `float64` (avoiding PW-14 floating-point drift), evaluated via full `pyphi.analyze()` on 4 representative states under both `IIT_4_0_2026` and `IIT_4_0_2023`:

- `reason_parity_ring`: all 5 units compute noisy XOR of neighbors `(u-1)%5, (u+1)%5`.
- `cooptive_asymmetric_ring`: units 0, 2, 4 compute noisy XOR; units 1, 3 compute noisy AND.
- `threat_conjunctive_ring`: all 5 units compute noisy AND of neighbors `(u-1)%5, (u+1)%5`.

Hypotheses:
- **H1:** Under `IIT_4_0_2026`, `reason_parity_ring` sustains strictly positive `phi_s` and `big_phi` across `t = 1, 2, 3`, whereas `threat_conjunctive_ring` is suppressed by at least 10x in mean `phi_s` relative to `reason_parity_ring` at `t = 1`.
- **H2:** At `t = 1` under `IIT_4_0_2026`, `cooptive_asymmetric_ring` has mean `phi_s` strictly between `reason_parity_ring` and `threat_conjunctive_ring`.
- **H3:** Exact rational multi-step marginalization yields zero near-epsilon phantom distinctions (`phi < 1e-12`) across all evaluated `(regime, t, state)` cells, whereas float64 `dense_time + state_by_state2state_by_unit` manufactures phantom `~1e-16` distinctions on `reason_parity_ring` at `t = 2`.
