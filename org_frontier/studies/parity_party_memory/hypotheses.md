# parity_party_memory — hypotheses (fixed before computing)

**Gap.** `triad_gate_census` (PR #1425) found that every parity mediator (S' = W XOR C or XNOR) gives
whole Φ 0.5 when the parties only copy or invert S, and listed "parties with memory were not tried"
as its limit. `asymmetric_party_memory` (PR #1426) gave the parties four memory rules, but only under
AND and OR mediators. No run has given parties memory under a nonmonotone (parity) mediator, and no run
has tried all 16 two-input party rules.

**Forms (fixed).** Three nodes, W = 0, S = 1, C = 2. Mediator `S' = m(W, C)` with m in {XOR, XNOR, AND};
AND is the monotone reference. Each party reads S and its own last bit: `W' = h_W(S, W)`,
`C' = h_C(S, C)`, with h_W and h_C each ranging over all 16 two-input Boolean functions.
3 × 16 × 16 = 768 forms. Two noise settings: deterministic, and flip noise η = 0.1 on every node
(`p = (1 − 2η)·rule + η`). 1,536 runs.

**Readings.** Exact IIT-4.0 (PyPhi `new_big_phi`, pinned b78d0e342). Whole Φ = the largest `sia` Φ over
reachable states. Core = maximal complex with the largest Φ over reachable states.

**Pilot disclosure.** Before this file, a 4-form timing pilot ran: XOR copy/copy 0.5, XOR toggle/toggle
(h = S XOR own) 0.5 deterministic and 0.408856 at η = 0.1, AND copy/copy 2.0. No hypothesis below is
scored on toggle/toggle alone.

**Control C1.** AND copy/copy: whole Φ 2.0, core W+S+C (atlas). XOR copy/copy and XNOR copy/copy:
whole Φ 0.5 (census H4). AND toggle/toggle 2.0 and AND copy/toggle 0 (PR #1426). All ±1e-6, deterministic.

## H1 — a party must read the mediator
In both settings and under all three mediators, every form where h_W or h_C does not depend on S
has whole Φ 0 (< 1e-9).

## H2 — the parity ceiling holds with memory
Deterministic, under XOR and under XNOR, no pair of party rules gives whole Φ above 0.5 (+1e-9).

## H3 — XOR and XNOR are one mediator
Map each party rule h(S, o) to h(NOT S, o). For all 256 pairs and both settings, the XOR form and the
mapped XNOR form have equal whole Φ (±1e-9).

## H4 — parity tolerates memory
Deterministic, under XOR, every pair in which both party rules depend on S (12 × 12 = 144 pairs) has
whole Φ > 0. (Under AND, PR #1426 found memory rules that break the triad; we predict parity does not
break.)

## H5 — noise does not rescue
Every form with deterministic whole Φ 0 still has whole Φ 0 (< 1e-9) at η = 0.1, all mediators.

## Prediction
H1–H5 hold.
