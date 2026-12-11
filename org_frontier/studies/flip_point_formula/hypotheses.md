# flip_point_formula — hypotheses (fixed before computing the tests)

**Background.** `specified_state_flip` (#1384) found that the all-off OR_n hub's whole Φ flips sign
at η* because the specified effect state switches from all-off to "hub on, parties off".

**Formula (derived before this registration; disclosed).** We inspected PyPhi's effect repertoires
for OR3 at η = 0.357989 (exploratory, not saved as a result). From the all-off state the hub turns on
with q = 1 − (1 − η)^n, and the parties stay off. The unconstrained probabilities are 2^−n / 2
(all-off) and (1 − 2^−n) / 2 (hub on), because the parties copy the hub. So

- II_e(all-off) = (1 − q) · log2((1 − q) · 2^(n+1)),
- II_e(hub on)  = q · log2(2q / (1 − 2^−n)),

and η* is where they are equal. Solved numerically (plain Python, no PyPhi):

| n | predicted η* |
|---|---:|
| 2 | 0.409062235 |
| 3 | 0.357989281 |
| 4 | 0.320830270 |
| 5 | 0.291647825 |
| 6 | 0.267996549 |
| 7 | 0.248444701 |

Disclosure: we saw that n = 2–4 agree with #1382's bisection (to about 2e-8) before writing this
file. That agreement is reported as a reproduction check, not a test. n = 5–7 have never been
computed with PyPhi.

**Setup.** Symmetric OR hubs (quota 1), independent input noise (Probe 464 `input_tpm`), all-off state,
PyPhi pin `b78d0e342`.

**Control.** C1: for n = 2, 3 and 4, the predicted η* lies inside #1382's final bisection bracket
widened by 1e-7 on each side.

## H1 — the sign flips at the predicted point for OR5

`sia` Φ of all-off OR5 is > 0 at η* − 1e-4 and < 0 at η* + 1e-4.

## H2 — the specified effect state switches at the predicted point for n = 5, 6, 7

`system_intrinsic_information` gives effect state all-off at η* − 1e-5 and hub-on at η* + 1e-5.

## H3 — the formula gives PyPhi's II_e

For n = 5, 6 and 7 at η* − 1e-5, PyPhi's II_e matches the formula's max(II_e(all-off), II_e(hub on))
to 1e-9.

## Prediction

H1–H3 hold.
