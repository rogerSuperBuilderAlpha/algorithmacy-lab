# weighted_switch_test — hypotheses (fixed before computing)

**Question.** #1394 and #1395 gave closed forms for the all-off state of symmetric k-of-n hubs: a
switch equation for where the specified effect state flips to hub-on, and a formula for the negative
Φ above it. Both use only two numbers: A0 = P(hub stays off | parties all off) and Ā = the same
probability averaged over all party states with equal weight. Neither derivation needs the parties
to be interchangeable. This study tests both on weighted hubs (weights w, quota q), where they are.

- Switch equation: A0·log2(2A0/Ā) = (1 − A0)·log2(2(1 − A0)/(1 − Ā)).
- Above the switch: Φ = (1 − A0)·log2((1 − A0)/(1 − Ā)), with cut {S} / rest.

Predictions are from `formulas.py` (plain Python, no PyPhi), run before this file was committed.

| weights | quota | predicted switch |
|---|---:|---:|
| (2,1,1) | 2 | 0.459930 |
| (2,1,1,1) | 2 | 0.426717 |
| (2,2,1,1) | 3 | 0.466800 |
| (3,1,1,1) | 3 | 0.479558 |
| (2,1,1), (2,2,1), (2,1,1,1) | 3 | none below 0.5 |
| (3,1,1,1) | 4 | none below 0.5 |

| weights | quota | η | predicted Φ |
|---|---:|---:|---:|
| (2,1,1) | 2 | 0.48 | −0.035601859 |
| (2,1,1,1) | 2 | 0.45 | −0.091047020 |
| (2,2,1,1) | 3 | 0.49 | −0.021516548 |

**Control.** C1: the symmetric 2-of-4 hub, run through the same code, has effect state all-off at
0.451808 − 1e-5 and hub-on at 0.451808 + 1e-5 (#1394).

## H1 — switch points

For the four predicted switchers, the PyPhi effect state is all-off at switch − 1e-5 and hub-on at
switch + 1e-5.

## H2 — non-switchers

The four predicted non-switchers stay all-off at η = 0.30, 0.31, …, 0.49 and 0.499.

## H3 — negative Φ

The three predicted Φ values match exact Φ within 1e-9, each with cut {S} / rest.

## Prediction

H1–H3 hold. If anything fails, the likeliest failure is H3, because with unequal weights a cut
through the heavy party might be weaker than {S} / rest.
