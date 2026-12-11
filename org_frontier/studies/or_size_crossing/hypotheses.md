# or_size_crossing — hypotheses (fixed before computing)

**Question.** In `or_and_tie_law` (#1375), the symmetric OR hub's whole Φ at η = 0.1 rose with the
number of parties: 1.854569 (3), 2.225483 (4), 2.503668 (5). At η = 0.2 it was 1.041518 (3),
1.110953 (4), 1.110953 (5). So four and five parties were equal to six decimals at η = 0.2.

Is η = 0.2 a crossing point, with five parties ahead below it and behind above it? Or is the
equality something structural?

**Cases (fixed).** Symmetric OR hubs (quota 1), independent input noise (Probe 464 `input_tpm`),
n ∈ {3, 4, 5}, η ∈ {0.15, 0.25}. That is 6 new cases. Each is read as the max-φ_s over reachable
states, using `new_big_phi.sia`. No Φ at η = 0.15 or 0.25 has been looked at.

**Control.** C1: η = 0.2 reproduces 1.041518, 1.110953 and 1.110953 for n = 3, 4 and 5 (±5e-7).

## H1 — five ahead below 0.2

At η = 0.15, Φ(OR5) > Φ(OR4) + 1e-6.

## H2 — five behind above 0.2

At η = 0.25, Φ(OR5) < Φ(OR4) − 1e-6.

## H3 — four beats three

At η = 0.15 and 0.25, Φ(OR4) > Φ(OR3).

## Prediction

H1–H3 hold. η = 0.2 is a crossing.
