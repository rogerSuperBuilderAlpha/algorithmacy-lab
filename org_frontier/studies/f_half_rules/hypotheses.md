# f_half_rules — pre-registered hypotheses

Written and committed before any code or PyPhi run for this study. All predicted values come from the #1492/#1498 onset formula (no PyPhi), evaluated in 50-digit decimal arithmetic by scratch scripts outside the repo; `study.py` reproduces them and checks them against the tables here. State 0…0 only. n ≤ 4.

## Question

#1498 and #1503 showed, for six rules with f > ½, that the onset η* exists for every p, q < ½ and that (½ − η*)/(½ − q) → K = n(2f − 1)/p1′(½). The backlog asks what happens for rules with f < ½ and f = ½: whether there is an onset, where it falls, what replaces the slope law, and which assumptions break. Because `sia` stops at the first cut with φ ≤ 0 (#1500), every evaluated system reports the true minimum over all cuts next to the `sia` Φ.

## Model and definitions

Hub S reads n voters through a table t, with input noise η; voters copy S, flipped with probability q; S's own output is flipped with probability p (`dummy_party_noise.run.noisy_tpm`, with the table passed directly so that non-threshold tables are allowed, then S's column flipped with p).
p1(η) = Σₓ t(x)·η^|x|·(1 − η)^(n − |x|), f = mean of t, P1 = p1(1 − p) + (1 − p1)p, F = f(1 − p) + (1 − f)p, c(q, n) = log2(2/(1 + (q/(1 − q))^n)).
ii(1) = (1 − q)^n·P1·[log2(P1/F) + c], ii(0) = (1 − q)^n·(1 − P1)·[log2((1 − P1)/(1 − F)) + c]; gap = ii(1) − ii(0).
The specified effect state is 10…0 when ii(1) > ii(0) and 0…0 when ii(0) > ii(1). Predicted Φ = (1 − q)^n·P1·log2(P1/F) when 10…0 is specified, and (1 − q)^n·(1 − P1)·log2((1 − P1)/(1 − F)) when 0…0 is specified.
"State crossing" = a root of gap in (0, ½). "Onset" in #1498 meant the specified effect state switches from 0…0 to 10…0 and Φ goes negative.

## Derivation for f ≤ ½

1. **What the old argument used.** gap(½) = c·(2f − 1)(1 − 2p). For f > ½ and p < ½ this is positive; with gap < 0 as η → 0 it forces a crossing. For f < ½ it is negative, and for f = ½ it is 0. So the old argument gives no crossing, but it says nothing about crossings in the interior.
2. **Sign of P1 − F.** P1 − F = (p1 − f)(1 − 2p). For p < ½, the sign of P1 − F is the sign of p1 − f.
3. **Which state is specified.** At η → 0, p1(0) = t(0). If t(0) = 0 then p1 < f near 0 (unless f = 0), so P1 < F, ii(1) is small and gap < 0: 0…0 is specified. If t(0) = 1 then p1(0) = 1 > f and gap > 0: 10…0 is specified.
4. **Sign of the predicted Φ.** With 0…0 specified, Φ has the sign of (1 − F) − (1 − P1) = P1 − F, i.e. of p1 − f. With 10…0 specified, Φ has the sign of P1 − F as well. So **predicted Φ is negative exactly where p1(η) > f**, whatever the specified state. (In #1498, f > ½ and the state switch happened where p1 rose past the level that makes gap zero, which is below f; so there the switch and the sign change coincided. For f ≤ ½ they need not.)
5. **Cases.**
   - **(a) t(0) = 0 and p1(η) ≤ f on [0, ½]** (all monotone threshold tables with f ≤ ½, and parity): gap < 0 throughout, 0…0 stays specified, p1 ≤ f so Φ > 0 throughout. **No onset, no state crossing, no sign change.** f = ½ is included: gap → 0 as η → ½ but does not cross.
   - **(b) t(0) = 1 and f < ½** (NOR-type tables): gap > 0 at η → 0 and gap(½) < 0, so there is a **reverse crossing** η†, where the specified state goes from 10…0 to 0…0. Before it p1 > f, so Φ > 0; after it p1 < f, so Φ < 0. The crossing runs to ½ as q → ½ and obeys the same slope law, with K = n(2f − 1)/p1′(½): here 2f − 1 < 0 and p1′(½) < 0, so K > 0. By complementing the table (t → 1 − t, which swaps the roles of the two specified states) K equals the K of the complementary rule with f > ½: **NOR2 ↔ 1of2: K = 1; NOR3 ↔ 1of3: K = 3.** What changes relative to #1498: the direction of the state switch (10…0 → 0…0) and the sign of Φ after the crossing (negative), while Φ before it is positive.
   - **(c) t(0) = 0, f < ½, p1 rises above f and returns** (non-monotone): gap can change sign twice. Example exactly1of3 = (0,1,1,0,1,0,0,0), f = 3/8: two state crossings, the first from 0…0 to 10…0 and the second back. Φ is negative in a window that starts before the first state crossing, at the root of p1(η) = f, and is positive between the state crossings.
   - **(d) f = ½ with p1 rising above ½** (non-monotone): one state crossing from 0…0 to 10…0, but Φ stays positive on both sides because p1 > f = ½ after the crossing. Example exactly1of3_or_111 = (0,1,1,0,1,0,1,0): p1(η) = 3η(1 − η), so p1 = ½ at η = 1 − 1/√2 = 0.292893218813, and F = ½ for every p, so the crossing does not depend on p or q.
6. **What replaces the slope law.** Where there is no crossing (a), there is no η* and no slope; the replacement statement is that Φ(0…0) > 0 for all η in (0, ½) and Φ → 0 as η → ½. Where a reverse crossing exists (b), the slope law survives unchanged in value, with the switch reversed. Where crossings exist because p1 crosses f (c, d), the crossing that runs to ½ as q → ½ is the one tied to the voter-copy term c (as in the slope law), while a crossing tied to p1 = f does not move with q and has no slope law: its (½ − η)/(½ − q) grows like 1/(½ − q).
7. **Edges.** At p = ½ and at q = ½ the same missing-connection argument as #1503 applies whatever f is, so Φ = 0 (PyPhi null SIA). This is predicted for all nine rules.

## Rules

| rule | table t(x), x = 0 … 2ⁿ − 1 | n | f | t(0) | class |
|---|---|---:|---:|---:|---|
| 3of4 | 0000 0001 0001 0111 | 4 | 5/16 | 0 | (a) |
| 4of4 | 0000 0000 0000 0001 | 4 | 1/16 | 0 | (a) |
| 2of2 | 0001 | 2 | 1/4 | 0 | (a) |
| 2of3 | 0001 0111 | 3 | 1/2 | 0 | (a) |
| parity3 | 0110 1001 | 3 | 1/2 | 0 | (a) |
| NOR2 | 1000 | 2 | 1/4 | 1 | (b) |
| NOR3 | 1000 0000 | 3 | 1/8 | 1 | (b) |
| exactly1of3 | 0110 1000 | 3 | 3/8 | 0 | (c) |
| exactly1of3_or_111 | 0110 1010 | 3 | 1/2 | 0 | (d) |

## Predicted state crossings (roots of gap), cells (p, q) = (0, 0), (0.1, 0.2), (0.45, 0.45), (0.1, 0.49), (0.1, 0.499)

Direction: −→+ means gap goes from negative to positive (specified state 0…0 → 10…0); +→− is the reverse.

| rule | p | q | predicted crossings |
|---|---:|---:|---|
| 3of4 | 0.0 | 0.0 | none |
| 3of4 | 0.1 | 0.2 | none |
| 3of4 | 0.45 | 0.45 | none |
| 3of4 | 0.1 | 0.49 | none |
| 3of4 | 0.1 | 0.499 | none |
| 4of4 | 0.0 | 0.0 | none |
| 4of4 | 0.1 | 0.2 | none |
| 4of4 | 0.45 | 0.45 | none |
| 4of4 | 0.1 | 0.49 | none |
| 4of4 | 0.1 | 0.499 | none |
| 2of2 | 0.0 | 0.0 | none |
| 2of2 | 0.1 | 0.2 | none |
| 2of2 | 0.45 | 0.45 | none |
| 2of2 | 0.1 | 0.49 | none |
| 2of2 | 0.1 | 0.499 | none |
| 2of3 | 0.0 | 0.0 | none |
| 2of3 | 0.1 | 0.2 | none |
| 2of3 | 0.45 | 0.45 | none |
| 2of3 | 0.1 | 0.49 | none |
| 2of3 | 0.1 | 0.499 | none |
| parity3 | 0.0 | 0.0 | none |
| parity3 | 0.1 | 0.2 | none |
| parity3 | 0.45 | 0.45 | none |
| parity3 | 0.1 | 0.49 | none |
| parity3 | 0.1 | 0.499 | none |
| NOR2 | 0.0 | 0.0 | 0.409062234927 (+→−) |
| NOR2 | 0.1 | 0.2 | 0.412555465834 (+→−) |
| NOR2 | 0.45 | 0.45 | 0.463110874770 (+→−) |
| NOR2 | 0.1 | 0.49 | 0.490687000030 (+→−) |
| NOR2 | 0.1 | 0.499 | 0.499007326210 (+→−) |
| NOR3 | 0.0 | 0.0 | 0.357989281023 (+→−) |
| NOR3 | 0.1 | 0.2 | 0.354304558408 (+→−) |
| NOR3 | 0.45 | 0.45 | 0.413748994385 (+→−) |
| NOR3 | 0.1 | 0.49 | 0.474224841466 (+→−) |
| NOR3 | 0.1 | 0.499 | 0.497049137242 (+→−) |
| exactly1of3 | 0.0 | 0.0 | 0.257386359303 (−→+); 0.415565055928 (+→−) |
| exactly1of3 | 0.1 | 0.2 | 0.256308920011 (−→+); 0.416831009290 (+→−) |
| exactly1of3 | 0.45 | 0.45 | 0.218703755443 (−→+); 0.463061574362 (+→−) |
| exactly1of3 | 0.1 | 0.49 | 0.197800938736 (−→+); 0.490664358878 (+→−) |
| exactly1of3 | 0.1 | 0.499 | 0.191702199874 (−→+); 0.499007073295 (+→−) |
| exactly1of3_or_111 | 0.0 | 0.0 | 0.292893218813 (−→+) |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.292893218813 (−→+) |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.292893218813 (−→+) |
| exactly1of3_or_111 | 0.1 | 0.49 | 0.292893218813 (−→+) |
| exactly1of3_or_111 | 0.1 | 0.499 | 0.292893218813 (−→+) |

For exactly1of3 the first predicted Φ sign change (+ to −) is at **0.190983005625** = (3 − √5)/4 for every (p, q) above; the other two Φ sign changes coincide with its two state crossings. For exactly1of3_or_111 the state crossing is **0.292893218813** = 1 − 1/√2 for every (p, q), and Φ does not change sign.

## Predicted Φ and specified state at the grid (all cuts evaluated at every grid point)

Grid: η ∈ {0.05, 0.15, 0.25, 0.35, 0.45, 0.49}, (p, q) ∈ {(0, 0), (0.1, 0.2), (0.45, 0.45)}, nine rules: 162 points. Smallest |predicted Φ| on the grid: 9.6e-8 (parity3, p = q = 0.45, η = 0.49). Sign threshold TOL = 1e-9.

| rule | p | q | η | predicted Φ | specified effect state |
|---|---:|---:|---:|---:|---|
| 3of4 | 0 | 0 | 0.05 | +5.396141e-01 | 0…0 |
| 3of4 | 0 | 0 | 0.15 | +5.169104e-01 | 0…0 |
| 3of4 | 0 | 0 | 0.25 | +4.417483e-01 | 0…0 |
| 3of4 | 0 | 0 | 0.35 | +3.017823e-01 | 0…0 |
| 3of4 | 0 | 0 | 0.45 | +1.075770e-01 | 0…0 |
| 3of4 | 0 | 0 | 0.49 | +2.165085e-02 | 0…0 |
| 3of4 | 0.1 | 0.2 | 0.05 | +1.727696e-01 | 0…0 |
| 3of4 | 0.1 | 0.2 | 0.15 | +1.655941e-01 | 0…0 |
| 3of4 | 0.1 | 0.2 | 0.25 | +1.418025e-01 | 0…0 |
| 3of4 | 0.1 | 0.2 | 0.35 | +9.731478e-02 | 0…0 |
| 3of4 | 0.1 | 0.2 | 0.45 | +3.499989e-02 | 0…0 |
| 3of4 | 0.1 | 0.2 | 0.49 | +7.083042e-03 | 0…0 |
| 3of4 | 0.45 | 0.45 | 0.05 | +4.240602e-03 | 0…0 |
| 3of4 | 0.45 | 0.45 | 0.15 | +4.080076e-03 | 0…0 |
| 3of4 | 0.45 | 0.45 | 0.25 | +3.540824e-03 | 0…0 |
| 3of4 | 0.45 | 0.45 | 0.35 | +2.499251e-03 | 0…0 |
| 3of4 | 0.45 | 0.45 | 0.45 | +9.439471e-04 | 0…0 |
| 3of4 | 0.45 | 0.45 | 0.49 | +1.962974e-04 | 0…0 |
| 4of4 | 0 | 0 | 0.05 | +9.309981e-02 | 0…0 |
| 4of4 | 0 | 0 | 0.15 | +9.233209e-02 | 0…0 |
| 4of4 | 0 | 0 | 0.25 | +8.712119e-02 | 0…0 |
| 4of4 | 0 | 0 | 0.35 | +7.022600e-02 | 0…0 |
| 4of4 | 0 | 0 | 0.45 | +3.136171e-02 | 0…0 |
| 4of4 | 0 | 0 | 0.49 | +7.018025e-03 | 0…0 |
| 4of4 | 0.1 | 0.2 | 0.05 | +3.039573e-02 | 0…0 |
| 4of4 | 0.1 | 0.2 | 0.15 | +3.014590e-02 | 0…0 |
| 4of4 | 0.1 | 0.2 | 0.25 | +2.844986e-02 | 0…0 |
| 4of4 | 0.1 | 0.2 | 0.35 | +2.294680e-02 | 0…0 |
| 4of4 | 0.1 | 0.2 | 0.45 | +1.026309e-02 | 0…0 |
| 4of4 | 0.1 | 0.2 | 0.49 | +2.298970e-03 | 0…0 |
| 4of4 | 0.45 | 0.45 | 0.05 | +8.297380e-04 | 0…0 |
| 4of4 | 0.45 | 0.45 | 0.15 | +8.230621e-04 | 0…0 |
| 4of4 | 0.45 | 0.45 | 0.25 | +7.776818e-04 | 0…0 |
| 4of4 | 0.45 | 0.45 | 0.35 | +6.297219e-04 | 0…0 |
| 4of4 | 0.45 | 0.45 | 0.45 | +2.843111e-04 | 0…0 |
| 4of4 | 0.45 | 0.45 | 0.49 | +6.408241e-05 | 0…0 |
| 2of2 | 0 | 0 | 0.05 | +4.103977e-01 | 0…0 |
| 2of2 | 0 | 0 | 0.15 | +3.736065e-01 | 0…0 |
| 2of2 | 0 | 0 | 0.25 | +3.018076e-01 | 0…0 |
| 2of2 | 0 | 0 | 0.35 | +1.987612e-01 | 0…0 |
| 2of2 | 0 | 0 | 0.45 | +7.065365e-02 | 0…0 |
| 2of2 | 0 | 0 | 0.49 | +1.437653e-02 | 0…0 |
| 2of2 | 0.1 | 0.2 | 0.05 | +2.065317e-01 | 0…0 |
| 2of2 | 0.1 | 0.2 | 0.15 | +1.882110e-01 | 0…0 |
| 2of2 | 0.1 | 0.2 | 0.25 | +1.523787e-01 | 0…0 |
| 2of2 | 0.1 | 0.2 | 0.35 | +1.007298e-01 | 0…0 |
| 2of2 | 0.1 | 0.2 | 0.45 | +3.602191e-02 | 0…0 |
| 2of2 | 0.1 | 0.2 | 0.49 | +7.353947e-03 | 0…0 |
| 2of2 | 0.45 | 0.45 | 0.05 | +1.105197e-02 | 0…0 |
| 2of2 | 0.45 | 0.45 | 0.15 | +1.014052e-02 | 0…0 |
| 2of2 | 0.45 | 0.45 | 0.25 | +8.327198e-03 | 0…0 |
| 2of2 | 0.45 | 0.45 | 0.35 | +5.631320e-03 | 0…0 |
| 2of2 | 0.45 | 0.45 | 0.45 | +2.082322e-03 | 0…0 |
| 2of2 | 0.45 | 0.45 | 0.49 | +4.324582e-04 | 0…0 |
| 2of3 | 0 | 0 | 0.05 | +9.823285e-01 | 0…0 |
| 2of3 | 0 | 0 | 0.15 | +8.543241e-01 | 0…0 |
| 2of3 | 0 | 0 | 0.25 | +6.369363e-01 | 0…0 |
| 2of3 | 0 | 0 | 0.35 | +3.753273e-01 | 0…0 |
| 2of3 | 0 | 0 | 0.45 | +1.155285e-01 | 0…0 |
| 2of3 | 0 | 0 | 0.49 | +2.195886e-02 | 0…0 |
| 2of3 | 0.1 | 0.2 | 0.05 | +3.839684e-01 | 0…0 |
| 2of3 | 0.1 | 0.2 | 0.15 | +3.347444e-01 | 0…0 |
| 2of3 | 0.1 | 0.2 | 0.25 | +2.508840e-01 | 0…0 |
| 2of3 | 0.1 | 0.2 | 0.35 | +1.492467e-01 | 0…0 |
| 2of3 | 0.1 | 0.2 | 0.45 | +4.671391e-02 | 0…0 |
| 2of3 | 0.1 | 0.2 | 0.49 | +8.968235e-03 | 0…0 |
| 2of3 | 0.45 | 0.45 | 0.05 | +1.239194e-02 | 0…0 |
| 2of3 | 0.45 | 0.45 | 0.15 | +1.099336e-02 | 0…0 |
| 2of3 | 0.45 | 0.45 | 0.25 | +8.528318e-03 | 0…0 |
| 2of3 | 0.45 | 0.45 | 0.35 | +5.351324e-03 | 0…0 |
| 2of3 | 0.45 | 0.45 | 0.45 | +1.807558e-03 | 0…0 |
| 2of3 | 0.45 | 0.45 | 0.49 | +3.605340e-04 | 0…0 |
| parity3 | 0 | 0 | 0.05 | +6.829013e-01 | 0…0 |
| parity3 | 0 | 0 | 0.15 | +2.856959e-01 | 0…0 |
| parity3 | 0 | 0 | 0.25 | +9.558281e-02 | 0…0 |
| parity3 | 0 | 0 | 0.35 | +1.973698e-02 | 0…0 |
| parity3 | 0 | 0 | 0.45 | +7.217081e-04 | 0…0 |
| parity3 | 0 | 0 | 0.49 | +5.770803e-06 | 0…0 |
| parity3 | 0.1 | 0.2 | 0.05 | +2.686499e-01 | 0…0 |
| parity3 | 0.1 | 0.2 | 0.15 | +1.141269e-01 | 0…0 |
| parity3 | 0.1 | 0.2 | 0.25 | +3.872099e-02 | 0…0 |
| parity3 | 0.1 | 0.2 | 0.35 | +8.063070e-03 | 0…0 |
| parity3 | 0.1 | 0.2 | 0.45 | +2.955821e-04 | 0…0 |
| parity3 | 0.1 | 0.2 | 0.49 | +2.363719e-06 | 0…0 |
| parity3 | 0.45 | 0.45 | 0.05 | +9.060458e-03 | 0…0 |
| parity3 | 0.45 | 0.45 | 0.15 | +4.186291e-03 | 0…0 |
| parity3 | 0.45 | 0.45 | 0.25 | +1.509515e-03 | 0…0 |
| parity3 | 0.45 | 0.45 | 0.35 | +3.244754e-04 | 0…0 |
| parity3 | 0.45 | 0.45 | 0.45 | +1.200202e-05 | 0…0 |
| parity3 | 0.45 | 0.45 | 0.49 | +9.601139e-08 | 0…0 |
| NOR2 | 0 | 0 | 0.05 | +1.671429e+00 | 10…0 |
| NOR2 | 0 | 0 | 0.15 | +1.106198e+00 | 10…0 |
| NOR2 | 0 | 0 | 0.25 | +6.580828e-01 | 10…0 |
| NOR2 | 0 | 0 | 0.35 | +3.198423e-01 | 10…0 |
| NOR2 | 0 | 0 | 0.45 | -7.302642e-02 | 0…0 |
| NOR2 | 0 | 0 | 0.49 | -1.447266e-02 | 0…0 |
| NOR2 | 0.1 | 0.2 | 0.05 | +7.650129e-01 | 10…0 |
| NOR2 | 0.1 | 0.2 | 0.15 | +5.104300e-01 | 10…0 |
| NOR2 | 0.1 | 0.2 | 0.25 | +3.078131e-01 | 10…0 |
| NOR2 | 0.1 | 0.2 | 0.35 | +1.530459e-01 | 10…0 |
| NOR2 | 0.1 | 0.2 | 0.45 | -3.759226e-02 | 0…0 |
| NOR2 | 0.1 | 0.2 | 0.49 | -7.417240e-03 | 0…0 |
| NOR2 | 0.45 | 0.45 | 0.05 | +3.034808e-02 | 10…0 |
| NOR2 | 0.45 | 0.45 | 0.15 | +2.161381e-02 | 10…0 |
| NOR2 | 0.45 | 0.45 | 0.25 | +1.407707e-02 | 10…0 |
| NOR2 | 0.45 | 0.45 | 0.35 | +7.663233e-03 | 10…0 |
| NOR2 | 0.45 | 0.45 | 0.45 | +2.303795e-03 | 10…0 |
| NOR2 | 0.45 | 0.45 | 0.49 | -4.403551e-04 | 0…0 |
| NOR3 | 0 | 0 | 0.05 | +2.381786e+00 | 10…0 |
| NOR3 | 0 | 0 | 0.15 | +1.410402e+00 | 10…0 |
| NOR3 | 0 | 0 | 0.25 | +7.403432e-01 | 10…0 |
| NOR3 | 0 | 0 | 0.35 | +3.118463e-01 | 10…0 |
| NOR3 | 0 | 0 | 0.45 | -5.825744e-02 | 0…0 |
| NOR3 | 0 | 0 | 0.49 | -1.098966e-02 | 0…0 |
| NOR3 | 0.1 | 0.2 | 0.05 | +7.944388e-01 | 10…0 |
| NOR3 | 0.1 | 0.2 | 0.15 | +4.734609e-01 | 10…0 |
| NOR3 | 0.1 | 0.2 | 0.25 | +2.529594e-01 | 10…0 |
| NOR3 | 0.1 | 0.2 | 0.35 | +1.107697e-01 | 10…0 |
| NOR3 | 0.1 | 0.2 | 0.45 | -2.393672e-02 | 0…0 |
| NOR3 | 0.1 | 0.2 | 0.49 | -4.503849e-03 | 0…0 |
| NOR3 | 0.45 | 0.45 | 0.05 | +1.890276e-02 | 10…0 |
| NOR3 | 0.45 | 0.45 | 0.15 | +1.234040e-02 | 10…0 |
| NOR3 | 0.45 | 0.45 | 0.25 | +7.349802e-03 | 10…0 |
| NOR3 | 0.45 | 0.45 | 0.35 | +3.648902e-03 | 10…0 |
| NOR3 | 0.45 | 0.45 | 0.45 | -9.892853e-04 | 0…0 |
| NOR3 | 0.45 | 0.45 | 0.49 | -1.835150e-04 | 0…0 |
| exactly1of3 | 0 | 0 | 0.05 | +4.048333e-01 | 0…0 |
| exactly1of3 | 0 | 0 | 0.15 | +7.475194e-02 | 0…0 |
| exactly1of3 | 0 | 0 | 0.25 | -6.502445e-02 | 0…0 |
| exactly1of3 | 0 | 0 | 0.35 | +1.075569e-01 | 10…0 |
| exactly1of3 | 0 | 0 | 0.45 | -4.684083e-02 | 0…0 |
| exactly1of3 | 0 | 0 | 0.49 | -1.053694e-02 | 0…0 |
| exactly1of3 | 0.1 | 0.2 | 0.05 | +1.621367e-01 | 0…0 |
| exactly1of3 | 0.1 | 0.2 | 0.15 | +3.043146e-02 | 0…0 |
| exactly1of3 | 0.1 | 0.2 | 0.25 | -2.681551e-02 | 0…0 |
| exactly1of3 | 0.1 | 0.2 | 0.35 | +4.321610e-02 | 10…0 |
| exactly1of3 | 0.1 | 0.2 | 0.45 | -1.927674e-02 | 0…0 |
| exactly1of3 | 0.1 | 0.2 | 0.49 | -4.320213e-03 | 0…0 |
| exactly1of3 | 0.45 | 0.45 | 0.05 | +5.884095e-03 | 0…0 |
| exactly1of3 | 0.45 | 0.45 | 0.15 | +1.202948e-03 | 0…0 |
| exactly1of3 | 0.45 | 0.45 | 0.25 | +1.130525e-03 | 10…0 |
| exactly1of3 | 0.45 | 0.45 | 0.35 | +1.658735e-03 | 10…0 |
| exactly1of3 | 0.45 | 0.45 | 0.45 | +8.038307e-04 | 10…0 |
| exactly1of3 | 0.45 | 0.45 | 0.49 | -1.762224e-04 | 0…0 |
| exactly1of3_or_111 | 0 | 0 | 0.05 | +6.778821e-01 | 0…0 |
| exactly1of3_or_111 | 0 | 0 | 0.15 | +2.565411e-01 | 0…0 |
| exactly1of3_or_111 | 0 | 0 | 0.25 | +4.646463e-02 | 0…0 |
| exactly1of3_or_111 | 0 | 0 | 0.35 | +3.431071e-02 | 10…0 |
| exactly1of3_or_111 | 0 | 0 | 0.45 | +2.904870e-02 | 10…0 |
| exactly1of3_or_111 | 0 | 0 | 0.49 | +6.955157e-03 | 10…0 |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.05 | +2.667110e-01 | 0…0 |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.15 | +1.026557e-01 | 0…0 |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.25 | +1.892065e-02 | 0…0 |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.35 | +1.399151e-02 | 10…0 |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.45 | +1.185331e-02 | 10…0 |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.49 | +2.846127e-03 | 10…0 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.05 | +9.002663e-03 | 0…0 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.15 | +3.796073e-03 | 0…0 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.25 | +7.524279e-04 | 0…0 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.35 | +5.593615e-04 | 10…0 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.45 | +4.749911e-04 | 10…0 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.49 | +1.152209e-04 | 10…0 |

## Protocol

- Grid points: `sia` Φ, and the minimum over all system partitions (`SET_UNI/BI`, every partition evaluated with `evaluate_partition`), with the cut attaining it. Both are compared with the prediction.
- Brackets: for every predicted state crossing in the table above (NOR2, NOR3: 5 each; exactly1of3: 10; exactly1of3_or_111: 5; total 25), a window [root − a, root + b] with offsets that vary by cell as in #1498 (a = 0.0103 + 0.00137·u, b = 0.0069 + 0.00113·u, u = (7·r + 5·k) mod 11), clipped to (1e-4, 0.4999); bisect the sign change of the specified effect state (from `sia`) until width ≤ 1e-5. The prediction must be at least 1e-7 from every depth-12 grid point of its window.
- Sign of Φ around crossings: `sia` Φ and all-cuts minimum at the two ends of each bracket, and at 0.190983005625 ± 0.01 for exactly1of3 at each of its five cells.
- Slope: R = (½ − midpoint)/(½ − q) at q = 0.49 and 0.499 for the crossings that run to ½ (NOR2, NOR3, and the second crossing of exactly1of3), compared with the predicted R; and the crossings that do not move (exactly1of3_or_111; the first Φ sign change of exactly1of3).
- Edges: p = 0.5, q = 0.2 and q = 0.5, p = 0.1, at η = 0.1, 0.3, 0.45, nine rules: 54 `sia` values.
- Cache on disk (not committed), 2 workers.

## Hypotheses

- **H1** (formula check). The decimal roots and grid predictions computed by `study.py` equal the tables above; the alignment check passes for all 25 brackets.
- **H2** (class a, no onset). For 3of4, 4of4, 2of2, 2of3 and parity3, at all 90 grid points: `sia` Φ > 1e-9, all-cuts minimum > 1e-9, and the specified effect state is 0…0.
- **H3** (grid values). At all 162 grid points, `sia` Φ and the all-cuts minimum each agree with the predicted Φ within 1e-6 relative + 1e-9 absolute, and the specified effect state is the predicted one.
- **H4** (class b, reverse crossing). For NOR2 and NOR3, the predicted crossing is inside its bracket in all 10 brackets; the specified state is 10…0 at the lower end and 0…0 at the upper end; `sia` Φ and the all-cuts minimum are > 1e-9 at the lower end and < −1e-9 at the upper end.
- **H5** (class b and c, slope). At q = 0.49 and 0.499, R from the bracket midpoint agrees with the predicted R within 1.5e-3 relative, for NOR2 (K = 1), NOR3 (K = 3) and the second crossing of exactly1of3 (predicted R 0.93356 at q = 0.49 and 0.99293 at q = 0.499): 6 comparisons. Also |R/K − 1| ≤ 0.07 at q = 0.49 and ≤ 0.008 at q = 0.499 for NOR2 and NOR3.
- **H6** (class c, two crossings). For exactly1of3, both predicted crossings are inside their brackets in all 10 brackets, with the specified state changing 0…0 → 10…0 at the first and 10…0 → 0…0 at the second. The first crossing moves down as q grows (0.2574, 0.2563, 0.2187, 0.1978, 0.1917 at the five cells) and stays above 0.190983005625.
- **H7** (class c, negative Φ before the state switch). For exactly1of3, at each of its five cells, at η = 0.180983005625 the specified state is 0…0 and `sia` Φ and the all-cuts minimum are > 1e-9; at η = 0.200983005625 the specified state is still 0…0 and both are < −1e-9.
- **H8** (class d, state switch without sign change). For exactly1of3_or_111, the predicted crossing 0.292893218813 is inside its bracket in all 5 brackets, the specified state goes 0…0 → 10…0, and `sia` Φ and the all-cuts minimum are > 1e-9 at both ends.
- **H9** (edges). At all 54 edge values `sia` returns |Φ| < 1e-9 (null SIA).
- **H10** (true minimum vs `sia`). At every grid point and bracket end, the all-cuts minimum equals the `sia` Φ within 1e-9. This is reported, not treated as the question.

## Prediction

All of H1–H10 predicted true. Riskiest: H3 where the predicted Φ is small (parity3 at p = q = 0.45, η = 0.49: 9.6e-8) or negative with specified state 0…0 (exactly1of3 at η = 0.25), H7, and H10 at points where Φ is negative (early stop).
