# platform_grain — hypotheses (fixed before any script was written)

**Gap.** Probes 32 and 60 and q179 composed *deterministic* corpus triads over 2..6 steps and
found triads wash out. q9 slowed only the mediator. `foundations/emergence_vs_phi` compared
causal emergence with Φ on random n=3 nets, not on coordination forms. No study has (a) run the
full 64-form mediator family, with and without noise, at 2 and 3 steps, or (b) built a platform
out of two micro nodes and asked whether grouping them into one party keeps, raises or loses Φ.

**Readings.** Exact IIT-4.0 (PyPhi `new_big_phi`). Whole Φ = largest `sia` Φ over reachable states.
Noise: flip noise η on every node's output, `p = (1 − 2η)·rule + η`, η ∈ {0, 0.1}.

## Part T — timescales (TPM powers)

**Forms.** W = 0, S = 1, C = 2. `S' = f(W, C)` for all 16 Boolean f; `W' = S` or `NOT S`; same for C.
64 forms × 2 noise levels. For k ∈ {1, 2, 3} take the k-th power of the state-by-state TPM and
convert back to a state-by-node TPM by its per-node marginals (PyPhi `state_by_state2state_by_node`).
With noise the k-step map can correlate nodes; the marginal step drops that correlation. This is a
method choice, stated here up front.

- **T-H1 (even steps split the form).** Parties read only S and S reads only the parties, so after two
  steps W and C depend only on W and C, and S only on S. Prediction: whole Φ = 0 at k = 2 for all
  128 cases (64 forms × 2 noise levels).
- **T-H2 (odd steps bring it back).** Every form with whole Φ > 0 at k = 1 also has whole Φ > 0 at
  k = 3, in both noise settings.
- **T-H3 (nothing new appears at the slow scale).** No form with whole Φ = 0 at k = 1 has whole Φ > 0
  at k = 2 or k = 3.
- **T-H4 (noise compounds).** With η = 0.1, every form with Φ > 0 at k = 1 has strictly lower whole Φ
  at k = 3 than at k = 1.

## Part M — a platform made of two nodes (spatial grouping)

**Forms.** Four micro nodes W = 0, S1 = 1, S2 = 2, C = 3.
- M1 twin servers: `S1' = S2' = W AND C`; `W' = C' = S1 AND S2`.
- M2 split intake: `S1' = W`, `S2' = C`; `W' = C' = S1 AND S2`.
- M3 relay: `S1' = W`, `S2' = C`; `W' = S2`, `C' = S1`.

**Grouping.** Macro platform S = S1 AND S2 (M1, M2, M3), and also S = S1 OR S2 (M3 only, as a second
lossy map). Macro TPM: for each macro state, average the micro next-state distribution over the micro
states that map to it (uniform weights), map next states to macro, then take per-node marginals.
Noise is applied at the micro level before grouping. Micro whole Φ = largest `sia` over reachable
micro states of the 4-node system.

- **M-H1 (exact grouping keeps the triad).** M1 and M2 macro whole Φ = 2.0 (±1e-6) with η = 0, the
  value of the 3-node AND triad.
- **M-H2 (grouping a redundant platform gains).** M1 and M2: macro whole Φ > micro whole Φ, η = 0 and
  η = 0.1.
- **M-H3 (grouping a relay loses).** M3: macro whole Φ < micro whole Φ under both maps and both noise
  levels.

**Control.** C1: k = 1 deterministic AND triad (f = AND, straight readouts) gives whole Φ 2.0 (gate
census anchor); C2: a 3-node form put through the M-grouping code with the identity map returns the
same whole Φ as the direct computation.
