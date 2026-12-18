# three_input_mediator — hypotheses (fixed before computing)

**Gap.** Every triad census so far gives the mediator two inputs, `S' = f(W, C)`. A real intermediary
also carries its own state forward (a queue, a pending decision). With three inputs the space of rules
is 256, and most of them (152 of 256) are not threshold rules: no weighted vote of W, C, S with a cutoff
computes them. Parity and other nonmonotone rules live there. No run has scored the full space.

**Forms (fixed).** Three nodes, W = 0, S = 1, C = 2. Parties copy the mediator: `W' = S`, `C' = S`.
Mediator `S' = f(W, C, S)` for all 256 three-input Boolean functions f. Two settings: deterministic,
and flip noise η = 0.1 on every node. 512 runs.

**Classes (fixed before running).** A rule *reads both parties* if it depends on W and on C. It is
*threshold* if some integer weights w_W, w_C, w_S in −3..3 and a half-integer cutoff t in −5.5..5.5
give f = [w_W·W + w_C·C + w_S·S > t]. Otherwise *non-threshold*. (For three inputs, threshold equals
unate.) *Monotone* = threshold with all weights ≥ 0.

**Readings.** Exact IIT-4.0 (PyPhi `new_big_phi`, pinned b78d0e342). Whole Φ = largest `sia` Φ over
reachable states; core = maximal complex with the largest Φ over reachable states.

**Control C1.** f = W AND C (ignores S): whole Φ 2.0, core W+S+C. f = W XOR C: whole Φ 0.5. Deterministic,
±1e-6 (atlas; triad_gate_census).

## H1 — the mediator must read both parties
In both settings, every rule that does not depend on both W and C has whole Φ 0 (< 1e-9).

## H2 — self-memory does not beat AND
Deterministic, no rule gives whole Φ above 2.0 (+1e-9).

## H3 — the nonmonotone ceiling
Deterministic, every non-threshold rule that reads both parties has whole Φ ≤ 0.5 (+1e-9).

## H4 — three-way parity is ordinary parity
f = W XOR C XOR S gives deterministic whole Φ 0.5 (±1e-6) with core W+S+C.

## H5 — noise does not rescue
Every rule with deterministic whole Φ 0 still has whole Φ 0 (< 1e-9) at η = 0.1.

## Prediction
H1–H5 hold.
