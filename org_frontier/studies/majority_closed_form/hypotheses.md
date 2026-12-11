# majority_closed_form — hypotheses (fixed before computing the tests)

**Question.** `or_phi_closed_form` (#1388) showed that the all-off Φ of symmetric OR hubs is a one-line
effect-side formula. Does the same argument carry over to k-of-n threshold hubs (1 < k < n)?

**Formulas.** All-off state, independent input noise η. Let 1 − q = P(fewer than k observed yeses)
= Σ_{j<k} C(n,j) η^j (1−η)^(n−j), and c = Σ_{j<k} C(n,j) / 2^n (the same with uniform inputs).

- Effect intrinsic information of all-off: II_off = (1 − q) log2((1 − q) / (c/2)).
- Effect-side φ of the "hub ignores its inputs" cut: F = (1 − q) log2((1 − q) / c).

Disclosure: one value was already in hand. #1385 reports II_e = 1.970584 for the 3-of-5 majority at
η = 0.1, ρ = 0, which II_off reproduces. #1368 reports Φ = 0.001770 for that case, far below
F ≈ 0.98. So we expect the II formula to hold and the Φ formula to fail for majority hubs.

**Cases.** (n, k) ∈ {(3, 2), (4, 2), (4, 3)} × η ∈ {0.1, 0.2}. None has been computed before.

| n | k | η | II_off predicted | F |
|---|---|---:|---:|---:|
| 3 | 2 | 0.1 | 1.904175429 | 0.932175429 |
| 3 | 2 | 0.2 | 1.650047291 | 0.754047291 |
| 4 | 2 | 0.1 | 2.464564215 | 1.516864215 |
| 4 | 2 | 0.2 | 1.958182523 | 1.138982523 |
| 4 | 3 | 0.1 | 1.529540194 | 0.533240194 |
| 4 | 3 | 0.2 | 1.459962204 | 0.487162204 |

**Control.** C1: OR3 all-off at η = 0.15 gives 1.410402078 (#1388).

## H1 — the II formula holds

In all six cases, the specified effect state is all-off, and PyPhi's II_e equals II_off within 1e-9.

## H2 — the OR Φ formula does not carry over

In all six cases, all-off Φ < 0.5 · F.

## H3 — the weakest cut is not "hub alone"

In all six cases, the reported partition is not the 2-part cut {S} / {all parties}.

## Prediction

H1–H3 hold.
