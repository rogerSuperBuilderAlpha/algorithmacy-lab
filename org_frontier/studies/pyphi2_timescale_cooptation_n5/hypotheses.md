# Pre-Committed Hypotheses — Multi-Timescale Cooptation and Full Phi-Structure Persistence (n = 5)

**Study path:** `org_frontier/studies/pyphi2_timescale_cooptation_n5/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e`, cross-checked against PR #185 (`20f48af6`) with runtime and peak memory profiling.

## Model

Five binary units forming a triadic platform-mediator-agent loop:
- Units 0, 1 (`P1, P2`): Platform core
- Unit 2 (`M`): Algorithmic mediator
- Units 3, 4 (`A1, A2`): Agents

Three strongly connected 5-unit governance regimes (2 inputs per unit):
1. `parity_ring`: 2-input XOR gate across all 5 units.
2. `mixed_cooptation`: `P1, P2` use OR (expansion), `M` uses XOR (mediation), `A1, A2` use AND (compliance).
3. `threshold_loop`: 3-input majority gate across all 5 units.

For each regime at noise `eps in {0.06, 0.14}`, we compute the `t = 1`, `t = 2`, and `t = 3` Markov transition matrices via `pyphi.timescale.dense_time`, verify conditional-independence marginals, and evaluate both `phi_s` and full `ces()` (`big_phi`, `num_distinctions`, `num_relations`) across 8 stratified states (indices `0, 4, 8, ..., 28`) under `IIT_4_0_2023` and `IIT_4_0_2026` (3 regimes x 2 noises x 3 timescales x 8 states x 2 formalisms = 288 `n = 5` SIA + full CES evaluations per PyPhi target).

## Hypotheses

- **H1 (Timescale Decay of Full Phi-Structure):** In noisy `parity_ring` dynamics, mean `phi_s` and mean `big_phi` decay monotonically as timescale increases from `t = 1` to `t = 2` and `t = 3`, because multi-step noise accumulates faster in parity than in redundant gates.
- **H2 (2026 Intrinsic Differentiation vs Timescale):** At low noise (`eps = 0.06`), `IIT_4_0_2026` reduces `phi_s` relative to `IIT_4_0_2023` at `t = 1`, while at `t = 2` and `t = 3` the gap narrows as multi-step stochasticity supplies intrinsic differentiation.
- **H3 (Cross-Version Parity and Efficiency):** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-10` on all `phi_s > 0` evaluations (`phi_s`, `big_phi`, `num_distinctions`, `num_relations`), with PR #185 faster and lower peak traced memory.
