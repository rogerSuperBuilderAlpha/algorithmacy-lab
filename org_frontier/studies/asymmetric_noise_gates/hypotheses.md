# asymmetric_noise_gates — hypotheses (fixed before computing)

**Gap.** `asymmetric_party_noise` (PR #1419) found that the canonical AND triad holds together best
when its two parties are equally noisy: whole Φ has a ridge on η_W = η_C, and adding noise to the
cleaner party raised Φ in 12 cells. That was one gate. This study asks whether the ridge belongs to
the AND gate or to triads in general, by running the same 8 × 8 party-noise grid on other mediator
rules.

**Forms (fixed).** W = 0, S = 1, C = 2; `W' = S`, `C' = S`, and the mediator rule is one of
- AND: `S' = W ∧ C` (reference, the #1419 form)
- OR: `S' = W ∨ C`
- XOR: `S' = W ⊕ C`
- MAJ: `S' = majority(W, S, C)` (the mediator also reads its own last state)

Flip noise on each party's output, η_W and η_C, each from {0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5}
(64 cells per gate, 256 cells). Mediator noise η_S = 0. `p = (1 − 2η)·rule + η` per node.

**Readings.** Exact IIT-4.0 (PyPhi pin b78d0e342). Whole Φ = largest `sia` Φ over reachable
states; core = maximal complex with the largest Φ over reachable states. Same helper as #1419.

**Control.** C1: AND reproduces #1419: (0, 0) whole 2.000000, (0.05, 0.05) 1.671429,
(0, 0.05) 0.879699 (±1e-6). The run stops if C1 fails.

## H1 — OR is AND with 0 and 1 swapped
Because flip noise treats 0 and 1 alike and OR is AND on complemented states, OR's whole Φ and
core Φ equal AND's in all 64 cells (±1e-9).

## H2 — mirror
For XOR and MAJ, Φ(η_W, η_C) = Φ(η_C, η_W) (±1e-9), whole and core.

## H3 — a pure-noise party breaks the whole, for every gate
If η_W = 0.5 or η_C = 0.5, whole Φ = 0 (< 1e-9), all four gates.

## H4 — the ridge holds for XOR
For each row η_W ∈ {0.05, 0.1, 0.15, 0.2, 0.3, 0.4}, the largest XOR whole Φ over η_C (among
η_C < 0.5) is at η_C = η_W (ties within 1e-9 count as on the ridge).

## H5 — the ridge holds for MAJ
Same test as H4 for MAJ.

## H6 — XOR needs noise
Noiseless XOR (0, 0) has whole Φ 0 (< 1e-9) — after one step the two parties always agree, so the
mediator always outputs 0 — and at least one noisy XOR cell has whole Φ > 1e-9.

## Prediction
H1–H6 hold.
