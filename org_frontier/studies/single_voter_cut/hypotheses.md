# single_voter_cut — hypotheses (fixed before computing the tests)

**Background.** In k-of-n threshold hubs, the weakest cut of the all-off state is the single-party cut
{P1} / rest (#1389). This study tests a closed form for that cut's effect-side φ and asks which side
sets Φ.

**Formula (derived by hand; disclosed).** Let A_m = P(fewer than k observed yeses | m parties actually on),
with independent input noise η. Cutting P1's link into the hub replaces P1's input with a uniform
one, so the cut probability that the hub stays off is (A0 + A1)/2. The parties copy the hub, which is
off, so they stay off either way. Effect side:

φ_e = A0 · log2(2·A0 / (A0 + A1)).

Disclosure: in an exploratory check before this registration, `sia(...).effect.phi` for 2-of-3 at
η = 0.1 was 0.107922436. That equals the formula. The same check showed `sia(...).cause.phi` =
0.026980609 = Φ, so the cause side was the smaller one in that case. The other eight cases have not
been computed.

**Cases and predicted φ_e.**

| n | k | η | predicted φ_e |
|---|---|---:|---:|
| 3 | 2 | 0.1 | 0.107922436 (seen) |
| 3 | 2 | 0.2 | 0.146494864 |
| 4 | 2 | 0.1 | 0.147954168 |
| 4 | 2 | 0.2 | 0.179110123 |
| 4 | 3 | 0.1 | 0.015666172 |
| 4 | 3 | 0.2 | 0.042177076 |
| 5 | 2 | 0.15 | 0.202098094 |
| 5 | 3 | 0.15 | 0.050135293 |
| 5 | 4 | 0.15 | 0.005805917 |

**Control.** C1: 2-of-3 at η = 0.1 gives Φ = 0.026980609 (#1389).

## H1 — effect-side formula

In all nine cases, the reported partition's effect-side φ equals the formula within 1e-9.

## H2 — the cause side sets Φ

In all nine cases, Φ equals the cause-side φ, and the cause-side φ is below the effect-side φ.

## H3 — five-party cases use the single-voter cut

For the three n = 5 cases, the reported partition is {P1} / rest.

## Prediction

H1 and H3 hold. H2 is moderately likely (one case seen).
