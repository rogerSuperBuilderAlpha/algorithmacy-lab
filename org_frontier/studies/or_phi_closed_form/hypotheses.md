# or_phi_closed_form — hypotheses (fixed before computing the tests)

**Formula (derived by hand before this registration; disclosed).** For the all-off state of a symmetric
OR_n hub with independent input noise η, let q = 1 − (1 − η)^n. Every cut cuts the parties' links
into the hub (#1383: all cuts share one raw φ). The hub's cut repertoire then sees uniform inputs and
stays off with probability 2^−n, while the parties still copy the hub. This gives, on the effect side:

- below η* (specified effect state all-off): Φ = (1 − q)(n + log2(1 − q)) = n(1 − η)^n (1 + log2(1 − η));
- above η* (specified effect state hub-on, #1384): Φ = q · log2(q / (1 − 2^−n)).

The first form implies the tie rule from #1380. n(1 − η)^n = (n + 1)(1 − η)^(n+1) exactly when
η = 1/(n + 1), and the factor (1 + log2(1 − η)) is shared.

Disclosure: before writing this file we checked the formula against three published values:
OR3 0.499504 at η 0.30 and −0.181471 at η 0.36 (#1381), and OR5 2.503668 at η 0.1 (#1375). All three
matched. The test points below have never been computed with PyPhi, except the OR5 η = 0.1 control.

**Predictions (plain Python, 6 d.p.).**

| n | η | branch | predicted Φ |
|---|---:|---|---:|
| 2 | 0.05 | below | 1.671429 |
| 2 | 0.15 | below | 1.106198 |
| 3 | 0.05 | below | 2.381786 |
| 3 | 0.15 | below | 1.410402 |
| 3 | 0.27 | below | 0.637173 |
| 4 | 0.12 | below | 1.956387 |
| 4 | 0.27 | below | 0.620182 |
| 5 | 1/6 | below | 1.480850 |
| 5 | 0.25 | below | 0.694072 |
| 2 | 0.43 | above | −0.102473 |
| 3 | 0.42 | above | −0.096985 |
| 4 | 0.37 | above | −0.129903 |
| 5 | 0.35 | above | −0.116795 |

**Control.** C1: PyPhi gives 2.503668 for OR5 all-off at η = 0.1 (#1375).

## H1 — below-η* branch

All nine "below" points match the formula within 1e-9 (the formula computed in full precision).

## H2 — above-η* branch

All four "above" points match the formula within 1e-9.

## H3 — the all-off state is the whole Φ below η*

At each "below" point, the all-off state's Φ equals the whole Φ (max over reachable states).

## Prediction

H1–H3 hold.
