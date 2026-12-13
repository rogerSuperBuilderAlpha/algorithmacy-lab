# triad_gate_census — hypotheses (fixed before computing)

**Gap.** The coordination-logic atlas tried nine "inhibition" triads one at a time (D1–D9). Two of
them, the veto `S = W AND NOT C` (D1) and the implication `S = NOT W OR C` (D4), came out dyadic,
against the atlas's prediction, with no rule offered. No study has run every two-input mediator
gate against every way the parties can read the mediator.

**Forms (fixed).** Three nodes, W = 0, S = 1, C = 2. The mediator reads both parties,
`S' = f(W, C)`, for all 16 Boolean functions f. Each party reads the mediator straight or
inverted: `W' = S` or `W' = NOT S`, and the same for C. 16 × 4 = 64 forms.

Two noise settings: deterministic, and flip noise η = 0.1 on every node's output
(`p = (1 − 2η)·rule + η`).

**Readings.** Exact IIT-4.0 (PyPhi `new_big_phi`). Whole-system Φ = the largest `sia` Φ over the
reachable states. Core = the maximal complex with the largest Φ over the reachable states.

**A rule we test (derived before running).** Write every gate that is true on exactly one or
exactly three input pairs (8 "AND-type" gates) as `f = σ ⊕ ((W ⊕ a) ∧ (C ⊕ b))`, and a party's
readout polarity as p (0 straight, 1 inverted). Flipping the meaning of 0/1 at any node maps
forms onto forms, and leaves two numbers fixed: `u = p_W ⊕ a ⊕ σ` and `v = p_C ⊕ b ⊕ σ`.
The atlas anchors give (u, v) = (0, 0) for AND, NAND, NOR, NOT-W-AND-NOT-C and inverted readouts
(all triadic), and (0, 1) for D1 and D4 (both dyadic). So we predict u = v decides it.

**Control.** C1: deterministic AND with straight readouts gives whole Φ 2.0 and core W+S+C; the
veto (D1) gives whole Φ 0 and core W+S with Φ 2.0; XNOR (D9) gives whole Φ 0.5 (atlas, ±1e-6).

## H1 — relabeling invariance
In both noise settings, forms related by flipping 0/1 at any node, or by swapping W and C, have
the same whole Φ and the same core Φ (±1e-9) and same core size.

## H2 — a gate must read both parties
In both noise settings, the 6 gates that depend on at most one party (two constants, W, NOT W, C,
NOT C) give whole Φ = 0 (< 1e-9) in all 4 readout patterns (24 forms each setting).

## H3 — the parity rule (deterministic)
Among the 32 AND-type forms, whole Φ > 0 exactly when u = v (16 forms), and then whole Φ = 2.0 and
the core is W+S+C. When u ≠ v (16 forms) whole Φ = 0, the core has two nodes with Φ 2.0, and the
party dropped is the one whose number (u or v) is 1.

## H4 — parity gates are all alike
All 16 XOR/XNOR forms (2 gates × 4 readouts) give the same whole Φ, deterministic 0.5 with core
W+S+C.

## H5 — noise does not rescue a mismatch
At η = 0.1: the 16 u = v forms keep whole Φ > 0; the 16 u ≠ v forms keep whole Φ = 0 (< 1e-9);
(u, v) = (0, 0) and (1, 1) have equal whole Φ (±1e-9).

## Prediction
H1–H5 hold.
