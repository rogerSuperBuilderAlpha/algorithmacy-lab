# negative_phi_formula — hypotheses (fixed before computing)

**Derivation (on paper and in plain Python before this file).** Above the switch point of #1394, the
specified effect state of the all-off k-of-n hub is hub-on (parties off), reached with probability
1 − A0. #1393 and #1394 found the weakest cut there is {S} / rest, which cuts the parties' inputs to
the hub. With those inputs replaced by noise, the hub fires with probability 1 − Ā, while the parties
still copy the hub. So the effect-side φ of that cut, and hence Φ, should be

Φ = (1 − A0) · log2((1 − A0) / (1 − Ā)),

with A_m = P(fewer than k observed yeses | m parties on), Ā = Σ_m C(n, m) A_m / 2^n. This is negative
because A0 > Ā. For OR hubs it reduces to the above-η* closed form of #1388.

**Already-known checks (not counted).** The formula reproduces the five negative values already
printed: 2-of-4 at 0.49 (−0.021611355, #1392) exactly, and the four just-above-switch values of #1393
and #1394 to the 6 printed digits of η.

**New predictions (never computed with PyPhi).**

| hub | η | predicted Φ |
|---|---:|---:|
| 2-of-4 | 0.47 | −0.064486657 |
| 2-of-5 | 0.45 | −0.094822606 |
| 2-of-5 | 0.48 | −0.036902269 |
| 2-of-6 | 0.42 | −0.128313314 |
| 3-of-6 | 0.48 | −0.053486859 |

**Control.** C1: 2-of-4 at η = 0.49 gives Φ = −0.021611355 (#1392).

## H1 — the value

All five exact Φ values match the prediction within 1e-9.

## H2 — the cut and the side

In all five, the reported cut is {S} / rest and Φ equals the effect-side φ.

## H3 — the states

In all five, the specified effect state is hub-on and the specified cause state is all-off.
