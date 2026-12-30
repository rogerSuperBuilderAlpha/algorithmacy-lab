# Study 36: Exit, Voice, and Loyalty Under Triadic Algorithmic Mediation (n=6)

## Pre-Registered Hypotheses

Model: 6-unit triadic platform system (unit 0 = Platform mediator P, unit 1 = Regulator/Oversight R, units 2..5 = Agents A0..A3) across four institutional regimes and three noise levels `eps in (0.04, 0.08, 0.14)`, evaluated on 8 representative states under both `IIT_4_0_2026` and `IIT_4_0_2023`:

- `voice_deliberative`: agents integrate peer parity with platform signal; P integrates agent parity with R; R integrates agent parity.
- `loyalty_compliant`: agents follow P broadcast (weak peer influence); P follows R; R follows P (vertical lock-in).
- `exit_fragmented`: agents A0, A1 exit P into an isolated peer dyad; A2, A3 remain coupled to P and R (disconnected 2+4 partition).
- `exit_threat_voice`: agents combine P with peer parity and an oversight veto from R; P integrates A0..A3 parity; R checks P against agent parity.

Hypotheses:
- **H1:** Under `IIT_4_0_2026`, `voice_deliberative` achieves strictly higher mean whole-system `phi_s` than `loyalty_compliant` at all three noise levels (`0.04, 0.08, 0.14`).
- **H2:** Under `exit_fragmented`, whole-system `phi_s` is `0.0` on all evaluated states under both formalisms, and `Substrate.maximal_complex()` selects a proper subset (`size < 6`).
- **H3:** At `eps = 0.08` under `IIT_4_0_2026`, `exit_threat_voice` achieves strictly higher mean whole-system `phi_s` than `loyalty_compliant`.
