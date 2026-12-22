# Regime-Switching Algorithmic Mediation (Mediator Protocol Switching)

**Study:** Wave 118 (PR #41)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`), `eps = 0.05`.

## Question

When the rule that mediates between two parties is itself switched by a persistent regime process (A/B tests, dynamic policy switching, rotating veto), does the switch join the coordination complex, how much causal responsibility moves onto it, and does alternating asymmetric veto restore fairness or fuse into a stronger four-node algorithmic complex?

## Model

Four nodes `W` = 0, `S` = 1, `C` = 2, `R` = 3. `R` is a binary regime node with `P(R' = R) = p_stay`, `p_stay ∈ {0.50, 0.70, 0.85, 0.95, 0.99}`, with no noise on `R`. `R` has no inputs from `(W, S, C)`. The regime selects the rule for `(W, S, C)`, and each of those three nodes carries noise `eps = 0.05`.

| Pair | R = 0 | R = 1 |
|---|---|---|
| hybrid_literacy_xor | LITERACY (`W' = C∧S`, `S' = S`, `C' = W∧S`) | XOR mediator |
| consensus_parity_ab | AND mediator | XOR mediator |
| rotating_veto | `W∧¬C` mediator | `C∧¬W` mediator |
| permissive_strict | OR mediator | AND mediator |

Mediator triads use `W' = S`, `C' = S`, `S' = f(W, C)`. The connectivity matrix is the exact minimal one inferred by flipping each input bit.

Baselines: the six static n=3 single-regime triads, and the frozen n=4 limit `p_stay = 1.0`. At `p_stay = 1.0` the chain has two closed classes, and the uniform-start stationary distribution puts mass 1/2 on each; results are also reported conditioned on `R`.

## Measurements

Per system, over all 16 states: exact stationary `π`; `pyphi.analyze(..., compute="full")` for whole-substrate `φ_s` and full-CES `Φ`; `Substrate.complexes` for the main complex (highest-`φ` complex), its size, identity, `φ`, and whether it contains `R`; `macro.complexes` (bounds `max_constituents=3`, `max_update_grain=1`, `max_depth=1`, `FAMILIES`, budget 20 s per system); and exact `actual.account` causal shares, with each link's `α` split equally among its mechanism nodes and weighted by stationary transition probability.

20 switching systems × 16 states = 320 exact states, plus 6 n=3 baselines and 4 frozen n=4 systems. Final run: 0 errors, about 146 s.

## Files

- `FINDINGS.md`: full tables and takeaways.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, baselines, frozen limit, and audit.
- Source script: `scripts/wave118_mediator_protocol_switching.py` (sprint workspace); figure `fig63_mediator_protocol_switching.png`.
