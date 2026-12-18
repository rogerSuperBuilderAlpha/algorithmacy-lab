# four_voter_eta_windows — pre-registered hypotheses

Written and committed before any PyPhi evaluation of the points of this study. No PyPhi number of this study exists anywhere.
**What I ran before registering (exact arithmetic and formula code only, no PyPhi):** the exact η windows for all 131,072 (table, sign) pairs of four voters, an independent float scan at 1,000 η values off #1538's grid, the closed form of #1543/#1545 for σ, and the choice of the PyPhi points. `study.py` in this folder is not pushed until after this file.

## Question

#1538 scanned η = 0.01, 0.02, …, 0.49 and found 770 four-voter points (a table, a sign s, an η) where no single voter, no pair and no triple moves the hub's reading toward σ, but all four voters together do. #1545 showed which of the 770 the hub's own reading σ can match (324 of 770). Both worked on the 0.01 grid. Here the grid is removed: for each symmetry class of (table, sign), what is the exact set of η in (0, ½) where the point is "all four only", and which part of it can σ match at some (p, q)?

## Method (exact)

Let τ_x(η) be the chance that the table reads 1 when the four voters read x (0 to 15), through input noise η. The gain of a voter set K is G_K = s (1 − 2p) (average of τ_x over the states of K with the other voters 0, minus τ_0), so its sign is s times the sign of g_K(η) = Σ_{x ⊆ K} τ_x − 2^|K| τ_0, a polynomial in η of degree at most 4 with integer coefficients. A point is "all four only" at η when g_K·s ≤ 0 for every set K of fewer than four voters and g_{0123}·s > 0. For each (table, sign) class (voter relabelling and table complement, 3,984 classes) the study finds every real root of every g_K in (0, ½) exactly (square-free part, exact Sturm count, 50-digit Newton), tests each stretch between roots at its midpoint with exact rational arithmetic, and merges the stretches where the condition holds into windows (open intervals).
- **Identity.** The sum of τ_x over the 16 reads is the constant "number of ones in the table", so g_{0123} = ones − 16 τ_0 and G_{0123} = s (1 − 2p)(f − τ_0), f = ones/16. The left edge of every window is therefore the root of τ_0 = f.
- **Reachability** is as in #1545 (the closed form of #1543 for four voters; its supremum ρ_sup = ln 2/(1 + ln 2) = 0.409384 is proved in #1544 and used here, not studied). After complementing to f ≤ ½: write ρ = (τ_0 − f)/(½ − f). σ = 0 is possible at some (p, q) iff ρ < ρ_sup, and σ = 1 iff ρ > 0 (so the hub reads 0 at every (p, q) if ρ ≤ 0 and reads 1 at every (p, q) if ρ ≥ ρ_sup); for f = ½, σ = 1 iff τ_0 > ½ whatever p and q are. With the identity: s = +1 (needs σ = 1) means τ_0 < f, so ρ < 0 and σ = 0 always: **unreachable**. s = −1 and f = ½ means τ_0 > ½, σ = 1 always: **unreachable**. s = −1 and f < ½ means ρ > 0, reachable iff ρ < ρ_sup. So a window can be reachable only if its oriented sign is −1 and f < ½, and then the reachable part is the stretch with τ_0 < f + ρ_sup (½ − f); it ends at that η (an end where σ stops being possible, a supremum, not attained) or at the window's own right edge.
- **Region at a reachable η:** σ = 0 iff q ≤ q*(p, η), as in #1545; the points below use q = 0.9 q*.

## Registered predictions (exact code, no PyPhi)

- all 65536 tables: the sum over the 16 reads of tau_x(eta) is the constant (ones in the table), so the full set's gain is s (1 - 2p) (f - tau0), f = ones/16: 65536 of 65536
- (table, sign) pairs 131072 in 3984 symmetry classes; classes with a quad-only window: 22, each with one window: True
- the 22 windows: left edge is the root of tau0 = f at 22 of 22; widths from 0.0103411 to 0.0590170; every window holds a grid eta: True (1 to 6 grid values each)
- exact evaluation at eta = k/100, k = 1..49: 770 points (sign +1: 385, -1: 385), 260 distinct tables, 73 (window, k) classes
- reachable windows: 12 of 22 (oriented sign -1 and f < 1/2: True), 324 of the 770 grid points; 7 end at rho_sup (ends 0.1680572, 0.1805653, 0.1959105, 0.2007430, 0.2191681), 5 end where a smaller voter set's gain turns positive
- reachable eta from 0.0803566 to 0.3333333 (the upper end is 1/3 to 40 digits: True); rho at the end of the 5 windows that end at a smaller set: at most 0.369954 (rho_sup = 0.409384)
- unreachable grid points: 282 + 36 + 128 = 446 (oriented sign +1 in 9 windows, f = 1/2 in 1 window, rho above rho_sup in the 7 windows that end at rho_sup)
- independent float scan at 1000 off-grid eta (eta = (2k+1)/4000): 14954 points; the exact windows give 14954; the same (class, eta) sets: True

- Every window is a single interval. The edges, the polynomials that give them, the windows and the reachable parts are in the tables below. The ends 1/3 (w21) and 1/4 (w12, right edge) are exact.

## PyPhi sample (452 points, tables below)

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi pin b78d0e342, `/workspace/obgs-venv/bin/python`, 2 workers, cached. **Disclosure:** `graphillion` is a one-file stub in that environment; system Φ does not use it.
- Each point is run in orientation a (the window's oriented table and sign) and b (its complement, with the sign flipped); a complement pair has the same (p, q, η).
- **Reachable windows (12; 212 points, 106 per orientation).** Let w be the width of the reachable part and δ = w/10 (η rounded to 6 decimals). Points at the left edge (η = left ± δ), the right edge of the reachable part (η = right ∓ δ, "in" and "out") and the middle of the reachable part. "In" and "mid" points lie inside the window; "out" points lie outside the reachable part. p = 0.05 and 0.3 everywhere, except at an end at ρ_sup, where only p = 0.495 is used (the end is a supremum reached at p → ½). q = 0.9 q*(p, η_in), where η_in is the inside η of that edge; the "out" point at the same edge and p uses the same q. No cell was dropped (q* > 0 at all of them).
- **Unreachable windows (10; 240 points).** The middle of the quad-only window at the four corner cells (p, q) = (0.05, 0.001), (0.05, 0.2), (0.45, 0.001), (0.45, 0.2), and η = left ± δ and right ∓ δ (δ = width/10) at (0.05, 0.2) and (0.45, 0.001).
- Negative class: φ_e(K, ∅) < −1e-9 for a voter set K (15 sets). "Quad-only" means the negative classes are exactly {0 1 2 3}. The predicted negative classes in the table use the hub's formula σ and G_K > 1e-9. The smallest |G_K| over all 452 points and 15 sets is 5.0e-5.

**Registered group predictions** (from the table, formula only): reachable "in" 82 and "mid" 48 points: σ is the needed one and all 130 are quad-only. Reachable "out" 82 points: σ is the needed one at 64 (48 beyond a left edge, where no class is negative at all, and 16 beyond a right edge at a smaller set's edge), not at 18 (14 beyond a ρ_sup end and 4 beyond the right edge of the window w01, where ρ has already passed ρ_sup); none is quad-only. Unreachable windows: σ is the needed one at 4 of 240 points (all "out" beyond a left edge, with no class negative), none is quad-only.

## Hypotheses

- **H1.** The study code reproduces the three tables below: 22 window rows, 22 edge rows and 452 point rows, every cell.
- **H2.** The exact scan: 131,072 (table, sign) pairs in 3,984 classes; 22 classes have a quad-only window, each a single interval; every window holds at least one grid η (no window is missed by the 0.01 grid); exact evaluation at η = k/100 gives 770 points (385 each sign), 260 distinct tables and 73 (window, k) classes, as #1538 and #1545.
- **H3.** The identity holds for all 65,536 tables (65,536 of 65,536), and the left edge of every window is the root of τ_0 = f (22 of 22).
- **H4.** Reachable windows: 12 of 22, all with oriented sign −1 and f < ½, holding 324 of the 770 grid points; 7 end at ρ_sup (ends 0.1680572, 0.1805653, 0.1959105, 0.2007430, 0.2191681) and 5 at a smaller set's edge; the largest reachable η is 1/3 and the smallest left edge 0.0803566; the 446 unreachable grid points are 282 (sign +1, 9 windows) + 36 (f = ½, 1 window) + 128 (above ρ_sup in the 7 windows that end at ρ_sup).
- **H5.** An independent float scan in the style of #1538 at 1,000 η values off the grid (η = (2k + 1)/4000) finds 14,954 points; the exact windows predict the same 14,954 points, and the same (class, η) sets.
- **H6.** PyPhi: the 130 reachable "in" and "mid" points are quad-only (negative classes exactly {0 1 2 3}) with σ the needed one.
- **H7.** PyPhi: none of the 82 reachable "out" points is quad-only.
- **H8.** PyPhi: none of the 240 points of the unreachable windows is quad-only.
- **H9.** PyPhi: the hub's effect state is (σ, 0, 0, 0, 0) with σ from the direct formula and from the closed form at all 452 points; no cause value below −1e-12.
- **H10.** Class signs: at all 452 points and 15 classes each (6,780), φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9; the measured negative classes equal the table's.
- **H11.** Complement pairs (226 pairs, same p, q, η): σ is opposite, the 15 class signs are equal and quad-only status is equal.
- **H12.** At the 130 "in" and "mid" points the all-cuts minimum Φ is below −1e-9, the sign of sia's Φ is negative, and sia's Φ equals the all-cuts minimum.
- **Reported, not predicted:** Φ at the "out" and unreachable points (including the 52 points with no negative class), and sia against the all-cuts minimum at every point (smallest Φ/E, ties to the larger Φ).

I am least sure of H12 (#1545 found sia equal to the minimum at all 128 of its inside points, but these points are closer to the window edges) and of H10 at the "out" points beside a left edge, where the gains are small (smallest |G_K| 5.0e-5, which may sit near the size of φ_e).

## Limits fixed in advance

- Four voters, η in (0, ½), fixed state 0 0 0 0 0, p < ½, q < ½, one hub, equally reliable voters, tables and signs exactly as in #1538 (no new tables). Isolated single η values (a root where a gain touches 0 without changing sign) are not searched; the float scan at 1,000 η checks that no window was missed between roots.
- The 452 points sit at the edges and middles of the windows; they test the windows, not a random sample of η or (p, q). The reachable part of a window is described by η only; its (p, q) region (q ≤ q*(p, η)) shrinks toward p → ½, q → 0 at a ρ_sup end and is not mapped here.
- σ = 0 iff ρ < ρ_sup relies on the p-dependence proved in #1544; not studied here.
- Stay off reliability ε vectors, dummy tables, six voters, κ and the fifth-voter threshold; off ρθ, the two-voter scan and the X/Y three-voter region; no study of the `sia` early stop (sia is reported next to the true minimum only).

## Window table (22 windows; one row each; "(table, sign) pairs" counts both orientations of the class)

| window | table (oriented, f <= 1/2) | s | ones/16 | (table, sign) pairs | quad-only window, left edge | right edge | width | grid eta inside | grid k (eta = k/100) | points of the 770 | reachable | reachable window right edge | reachable points of the 770 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w01 | 0110100010000000 | -1 | 4 | 2 | 0.0803566 [g0123/tau0=f] | 0.1300461 [g012/g013/g023/g123] | 0.0496894 | 5 | 9-13 | 10 | yes | 0.1300461 [g012/g013/g023/g123] | 10 |
| w02 | 0111100010000000 | -1 | 5 | 12 | 0.1062839 [g0123/tau0=f] | 0.1320438 [g023/g123] | 0.0257599 | 3 | 11-13 | 36 | yes | 0.1320438 [g023/g123] | 36 |
| w03 | 0110100110000000 | -1 | 5 | 8 | 0.1106272 [g0123/tau0=f] | 0.1392895 [g013/g023/g123] | 0.0286624 | 2 | 12-13 | 16 | yes | 0.1392895 [g013/g023/g123] | 16 |
| w04 | 0110100010000001 | -1 | 5 | 2 | 0.1112247 [g0123/tau0=f] | 0.1406452 [g012/g013/g023/g123] | 0.0294204 | 3 | 12-14 | 6 | yes | 0.1406452 [g012/g013/g023/g123] | 6 |
| w05 | 0110101011000000 | -1 | 6 | 6 | 0.1339746 [g0123/tau0=f] | 0.1909830 [g012/g013/g023/g123] | 0.0570084 | 6 | 14-19 | 36 | yes | 0.1680572 [rho_sup] | 18 |
| w06 | 0111111010000000 | -1 | 7 | 8 | 0.1625701 [g0123/tau0=f] | 0.1909830 [g013/g023/g123] | 0.0284129 | 3 | 17-19 | 24 | yes | 0.1805653 [rho_sup] | 16 |
| w07 | 0111101011000000 | -1 | 7 | 24 | 0.1625701 [g0123/tau0=f] | 0.1909830 [g023/g123] | 0.0284129 | 3 | 17-19 | 72 | yes | 0.1805653 [rho_sup] | 48 |
| w08 | 0110101111000000 | -1 | 7 | 24 | 0.1736847 [g0123/tau0=f] | 0.2072857 [g013/g023/g123] | 0.0336010 | 3 | 18-20 | 72 | yes | 0.1959105 [rho_sup] | 48 |
| w09 | 0110100111100000 | -1 | 7 | 24 | 0.1736847 [g0123/tau0=f] | 0.2072857 [g012/g023/g123] | 0.0336010 | 3 | 18-20 | 72 | yes | 0.1959105 [rho_sup] | 48 |
| w10 | 0111100010001001 | -1 | 7 | 6 | 0.1765050 [g0123/tau0=f] | 0.2127976 [g012/g013/g023/g123] | 0.0362926 | 4 | 18-21 | 24 | yes | 0.2007430 [rho_sup] | 18 |
| w11 | 0110100110011000 | -1 | 7 | 12 | 0.1887945 [g0123/tau0=f] | 0.2315822 [g012/g013/g023/g123] | 0.0427878 | 5 | 19-23 | 60 | yes | 0.2191681 [rho_sup] | 36 |
| w12 | 0110111011100000 | -1 | 8 | 6 | 0.1909830 [g0123/tau0=f] | 0.2500000 [g01/g012/g013/g023/g123/g23] | 0.0590170 | 6 | 20-25 | 36 | no | - | 0 |
| w13 | 1000000100011111 | +1 | 7 | 12 | 0.2181484 [g0123/tau0=f] | 0.2284895 [g23] | 0.0103411 | 1 | 22-22 | 12 | no | - | 0 |
| w14 | 1000011000010111 | +1 | 7 | 24 | 0.2374489 [g0123/tau0=f] | 0.2553557 [g02/g12] | 0.0179068 | 2 | 24-25 | 48 | no | - | 0 |
| w15 | 1001000000011111 | +1 | 7 | 24 | 0.2374489 [g0123/tau0=f] | 0.2553557 [g23] | 0.0179068 | 2 | 24-25 | 48 | no | - | 0 |
| w16 | 1000000100010111 | +1 | 6 | 2 | 0.2432676 [g0123/tau0=f] | 0.2986251 [g012/g013/g023/g123] | 0.0553575 | 5 | 25-29 | 10 | no | - | 0 |
| w17 | 1000001101010110 | +1 | 7 | 6 | 0.2453177 [g0123/tau0=f] | 0.2690379 [g03/g12] | 0.0237202 | 2 | 25-26 | 12 | no | - | 0 |
| w18 | 1001010000100111 | +1 | 7 | 24 | 0.2656419 [g0123/tau0=f] | 0.3021030 [g01/g02/g13] | 0.0364611 | 4 | 27-30 | 96 | no | - | 0 |
| w19 | 1000000000010111 | +1 | 5 | 8 | 0.2907366 [g0123/tau0=f] | 0.3216005 [g013/g023/g123] | 0.0308639 | 3 | 30-32 | 24 | no | - | 0 |
| w20 | 1000000100010110 | +1 | 5 | 2 | 0.3045444 [g0123/tau0=f] | 0.3419846 [g012/g013/g023/g123] | 0.0374402 | 4 | 31-34 | 8 | no | - | 0 |
| w21 | 0001111011100000 | -1 | 7 | 12 | 0.3190795 [g0123/tau0=f] | 0.3333333 [g0/g01/g1] | 0.0142539 | 2 | 32-33 | 24 | yes | 0.3333333 [g0/g01/g1] | 24 |
| w22 | 1001000000000111 | +1 | 5 | 12 | 0.3262495 [g0123/tau0=f] | 0.3427019 [g01] | 0.0164524 | 2 | 33-34 | 24 | no | - | 0 |

## Edge polynomials (integer coefficients, η⁰ first; roots in (0, ½) are the edges)

| window | left edge: 16 tau0 - ones, coefficients (eta^0 first) | right edge: set | right edge: g_K, coefficients | reachable end at rho_sup |
|---|---|---|---|---|
| w01 | -4,64,-192,192,-64 | g012 | 3,-34,96,-96,32 | - |
| w02 | -5,64,-176,160,-48 | g023 | 3,-33,88,-80,24 | - |
| w03 | -5,64,-192,208,-80 | g013 | 3,-33,96,-104,40 | - |
| w04 | -5,64,-192,192,-48 | g012 | 1,-11,32,-32,8 | - |
| w05 | -6,64,-160,128,-32 | g012 | 2,-17,40,-32,8 | 16 tau0 - 6 = rho_sup (8 - 6), 16 tau0 - 6: -6,64,-160,128,-32 |
| w06 | -7,64,-144,96,-16 | g013 | 4,-33,72,-48,8 | 16 tau0 - 7 = rho_sup (8 - 7), 16 tau0 - 7: -7,64,-144,96,-16 |
| w07 | -7,64,-144,96,-16 | g023 | 4,-33,72,-48,8 | 16 tau0 - 7 = rho_sup (8 - 7), 16 tau0 - 7: -7,64,-144,96,-16 |
| w08 | -7,64,-160,144,-48 | g013 | 4,-33,80,-72,24 | 16 tau0 - 7 = rho_sup (8 - 7), 16 tau0 - 7: -7,64,-160,144,-48 |
| w09 | -7,64,-160,144,-48 | g012 | 4,-33,80,-72,24 | 16 tau0 - 7 = rho_sup (8 - 7), 16 tau0 - 7: -7,64,-160,144,-48 |
| w10 | -7,64,-160,128,-16 | g012 | 4,-33,80,-64,8 | 16 tau0 - 7 = rho_sup (8 - 7), 16 tau0 - 7: -7,64,-160,128,-16 |
| w11 | -7,64,-176,192,-80 | g012 | 4,-33,88,-96,40 | 16 tau0 - 7 = rho_sup (8 - 7), 16 tau0 - 7: -7,64,-176,192,-80 |
| w12 | -8,64,-128,64,0 | g01 | 1,-7,14,-8,0 | - |
| w13 | 9,-64,112,-32,-16 | g23 | -2,14,-25,8,4 | - |
| w14 | 9,-64,128,-80,16 | g02 | -2,14,-29,20,-4 | - |
| w15 | 9,-64,128,-80,16 | g23 | -2,14,-29,20,-4 | - |
| w16 | 10,-64,96,0,-32 | g012 | -3,17,-24,0,8 | - |
| w17 | 9,-64,128,-64,-16 | g03 | -2,14,-29,16,4 | - |
| w18 | 9,-64,144,-128,48 | g01 | -2,14,-33,32,-12 | - |
| w19 | 11,-64,96,-16,-16 | g013 | -6,33,-48,8,8 | - |
| w20 | 11,-64,96,0,-48 | g012 | -2,11,-16,0,8 | - |
| w21 | -7,32,-16,-64,48 | g0 | 0,1,-6,11,-6 | - |
| w22 | 11,-64,112,-64,16 | g01 | -2,12,-23,16,-4 | - |

## Point table (452 points)

| point | window | orient | table | p | q | eta | role | edge | edge kind | needs sigma | sigma (direct) | sigma (c < c*) | in quad window | sigma = needed | negative classes | quad-only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p001 | w01 | a | 0110100010000000 | 0.05 | 0.4446 | 0.085326 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p002 | w01 | b | 1001011101111111 | 0.05 | 0.4446 | 0.085326 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p003 | w01 | a | 0110100010000000 | 0.3 | 0.4446 | 0.085326 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p004 | w01 | b | 1001011101111111 | 0.3 | 0.4446 | 0.085326 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p005 | w01 | a | 0110100010000000 | 0.05 | 0.4446 | 0.075388 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p006 | w01 | b | 1001011101111111 | 0.05 | 0.4446 | 0.075388 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p007 | w01 | a | 0110100010000000 | 0.3 | 0.4446 | 0.075388 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p008 | w01 | b | 1001011101111111 | 0.3 | 0.4446 | 0.075388 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p009 | w01 | a | 0110100010000000 | 0.05 | 0.3524 | 0.125077 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p010 | w01 | b | 1001011101111111 | 0.05 | 0.3524 | 0.125077 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p011 | w01 | a | 0110100010000000 | 0.3 | 0.3579 | 0.125077 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p012 | w01 | b | 1001011101111111 | 0.3 | 0.3579 | 0.125077 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p013 | w01 | a | 0110100010000000 | 0.05 | 0.3524 | 0.135015 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p014 | w01 | b | 1001011101111111 | 0.05 | 0.3524 | 0.135015 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p015 | w01 | a | 0110100010000000 | 0.3 | 0.3579 | 0.135015 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p016 | w01 | b | 1001011101111111 | 0.3 | 0.3579 | 0.135015 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p017 | w01 | a | 0110100010000000 | 0.05 | 0.4148 | 0.105201 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p018 | w01 | b | 1001011101111111 | 0.05 | 0.4148 | 0.105201 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p019 | w01 | a | 0110100010000000 | 0.3 | 0.4156 | 0.105201 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p020 | w01 | b | 1001011101111111 | 0.3 | 0.4156 | 0.105201 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p021 | w02 | a | 0111100010000000 | 0.05 | 0.4468 | 0.108860 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p022 | w02 | b | 1000011101111111 | 0.05 | 0.4468 | 0.108860 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p023 | w02 | a | 0111100010000000 | 0.3 | 0.4468 | 0.108860 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p024 | w02 | b | 1000011101111111 | 0.3 | 0.4468 | 0.108860 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p025 | w02 | a | 0111100010000000 | 0.05 | 0.4468 | 0.103708 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p026 | w02 | b | 1000011101111111 | 0.05 | 0.4468 | 0.103708 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p027 | w02 | a | 0111100010000000 | 0.3 | 0.4468 | 0.103708 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p028 | w02 | b | 1000011101111111 | 0.3 | 0.4468 | 0.103708 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p029 | w02 | a | 0111100010000000 | 0.05 | 0.4105 | 0.129468 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p030 | w02 | b | 1000011101111111 | 0.05 | 0.4105 | 0.129468 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p031 | w02 | a | 0111100010000000 | 0.3 | 0.4111 | 0.129468 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p032 | w02 | b | 1000011101111111 | 0.3 | 0.4111 | 0.129468 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p033 | w02 | a | 0111100010000000 | 0.05 | 0.4105 | 0.134620 | out | R | K | 0 | 0 | 0 | no | yes | 023 123 0123 | no |
| p034 | w02 | b | 1000011101111111 | 0.05 | 0.4105 | 0.134620 | out | R | K | 1 | 1 | 1 | no | yes | 023 123 0123 | no |
| p035 | w02 | a | 0111100010000000 | 0.3 | 0.4111 | 0.134620 | out | R | K | 0 | 0 | 0 | no | yes | 023 123 0123 | no |
| p036 | w02 | b | 1000011101111111 | 0.3 | 0.4111 | 0.134620 | out | R | K | 1 | 1 | 1 | no | yes | 023 123 0123 | no |
| p037 | w02 | a | 0111100010000000 | 0.05 | 0.4317 | 0.119164 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p038 | w02 | b | 1000011101111111 | 0.05 | 0.4317 | 0.119164 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p039 | w02 | a | 0111100010000000 | 0.3 | 0.4318 | 0.119164 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p040 | w02 | b | 1000011101111111 | 0.3 | 0.4318 | 0.119164 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p041 | w03 | a | 0110100110000000 | 0.05 | 0.4468 | 0.113493 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p042 | w03 | b | 1001011001111111 | 0.05 | 0.4468 | 0.113493 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p043 | w03 | a | 0110100110000000 | 0.3 | 0.4468 | 0.113493 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p044 | w03 | b | 1001011001111111 | 0.3 | 0.4468 | 0.113493 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p045 | w03 | a | 0110100110000000 | 0.05 | 0.4468 | 0.107761 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p046 | w03 | b | 1001011001111111 | 0.05 | 0.4468 | 0.107761 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p047 | w03 | a | 0110100110000000 | 0.3 | 0.4468 | 0.107761 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p048 | w03 | b | 1001011001111111 | 0.3 | 0.4468 | 0.107761 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p049 | w03 | a | 0110100110000000 | 0.05 | 0.4116 | 0.136424 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p050 | w03 | b | 1001011001111111 | 0.05 | 0.4116 | 0.136424 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p051 | w03 | a | 0110100110000000 | 0.3 | 0.4121 | 0.136424 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p052 | w03 | b | 1001011001111111 | 0.3 | 0.4121 | 0.136424 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p053 | w03 | a | 0110100110000000 | 0.05 | 0.4116 | 0.142156 | out | R | K | 0 | 0 | 0 | no | yes | 013 023 123 0123 | no |
| p054 | w03 | b | 1001011001111111 | 0.05 | 0.4116 | 0.142156 | out | R | K | 1 | 1 | 1 | no | yes | 013 023 123 0123 | no |
| p055 | w03 | a | 0110100110000000 | 0.3 | 0.4121 | 0.142156 | out | R | K | 0 | 0 | 0 | no | yes | 013 023 123 0123 | no |
| p056 | w03 | b | 1001011001111111 | 0.3 | 0.4121 | 0.142156 | out | R | K | 1 | 1 | 1 | no | yes | 013 023 123 0123 | no |
| p057 | w03 | a | 0110100110000000 | 0.05 | 0.4318 | 0.124958 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p058 | w03 | b | 1001011001111111 | 0.05 | 0.4318 | 0.124958 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p059 | w03 | a | 0110100110000000 | 0.3 | 0.4319 | 0.124958 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p060 | w03 | b | 1001011001111111 | 0.3 | 0.4319 | 0.124958 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p061 | w04 | a | 0110100010000001 | 0.05 | 0.4468 | 0.114167 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p062 | w04 | b | 1001011101111110 | 0.05 | 0.4468 | 0.114167 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p063 | w04 | a | 0110100010000001 | 0.3 | 0.4468 | 0.114167 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p064 | w04 | b | 1001011101111110 | 0.3 | 0.4468 | 0.114167 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p065 | w04 | a | 0110100010000001 | 0.05 | 0.4468 | 0.108283 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p066 | w04 | b | 1001011101111110 | 0.05 | 0.4468 | 0.108283 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p067 | w04 | a | 0110100010000001 | 0.3 | 0.4468 | 0.108283 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p068 | w04 | b | 1001011101111110 | 0.3 | 0.4468 | 0.108283 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p069 | w04 | a | 0110100010000001 | 0.05 | 0.4118 | 0.137703 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p070 | w04 | b | 1001011101111110 | 0.05 | 0.4118 | 0.137703 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p071 | w04 | a | 0110100010000001 | 0.3 | 0.4123 | 0.137703 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p072 | w04 | b | 1001011101111110 | 0.3 | 0.4123 | 0.137703 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p073 | w04 | a | 0110100010000001 | 0.05 | 0.4118 | 0.143587 | out | R | K | 0 | 0 | 0 | no | yes | 012 013 023 123 0123 | no |
| p074 | w04 | b | 1001011101111110 | 0.05 | 0.4118 | 0.143587 | out | R | K | 1 | 1 | 1 | no | yes | 012 013 023 123 0123 | no |
| p075 | w04 | a | 0110100010000001 | 0.3 | 0.4123 | 0.143587 | out | R | K | 0 | 0 | 0 | no | yes | 012 013 023 123 0123 | no |
| p076 | w04 | b | 1001011101111110 | 0.3 | 0.4123 | 0.143587 | out | R | K | 1 | 1 | 1 | no | yes | 012 013 023 123 0123 | no |
| p077 | w04 | a | 0110100010000001 | 0.05 | 0.4318 | 0.125935 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p078 | w04 | b | 1001011101111110 | 0.05 | 0.4318 | 0.125935 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p079 | w04 | a | 0110100010000001 | 0.3 | 0.4319 | 0.125935 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p080 | w04 | b | 1001011101111110 | 0.3 | 0.4319 | 0.125935 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p081 | w05 | a | 0110101011000000 | 0.05 | 0.4444 | 0.137383 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p082 | w05 | b | 1001010100111111 | 0.05 | 0.4444 | 0.137383 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p083 | w05 | a | 0110101011000000 | 0.3 | 0.4444 | 0.137383 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p084 | w05 | b | 1001010100111111 | 0.3 | 0.4444 | 0.137383 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p085 | w05 | a | 0110101011000000 | 0.05 | 0.4444 | 0.130567 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p086 | w05 | b | 1001010100111111 | 0.05 | 0.4444 | 0.130567 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p087 | w05 | a | 0110101011000000 | 0.3 | 0.4444 | 0.130567 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p088 | w05 | b | 1001010100111111 | 0.3 | 0.4444 | 0.130567 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p089 | w05 | a | 0110101011000000 | 0.495 | 0.3243 | 0.164649 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p090 | w05 | b | 1001010100111111 | 0.495 | 0.3243 | 0.164649 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p091 | w05 | a | 0110101011000000 | 0.495 | 0.3243 | 0.171465 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p092 | w05 | b | 1001010100111111 | 0.495 | 0.3243 | 0.171465 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p093 | w05 | a | 0110101011000000 | 0.05 | 0.4118 | 0.151016 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p094 | w05 | b | 1001010100111111 | 0.05 | 0.4118 | 0.151016 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p095 | w05 | a | 0110101011000000 | 0.3 | 0.412 | 0.151016 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p096 | w05 | b | 1001010100111111 | 0.3 | 0.412 | 0.151016 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p097 | w06 | a | 0111111010000000 | 0.05 | 0.4447 | 0.164370 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p098 | w06 | b | 1000000101111111 | 0.05 | 0.4447 | 0.164370 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p099 | w06 | a | 0111111010000000 | 0.3 | 0.4447 | 0.164370 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p100 | w06 | b | 1000000101111111 | 0.3 | 0.4447 | 0.164370 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p101 | w06 | a | 0111111010000000 | 0.05 | 0.4447 | 0.160770 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p102 | w06 | b | 1000000101111111 | 0.05 | 0.4447 | 0.160770 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p103 | w06 | a | 0111111010000000 | 0.3 | 0.4447 | 0.160770 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p104 | w06 | b | 1000000101111111 | 0.3 | 0.4447 | 0.160770 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p105 | w06 | a | 0111111010000000 | 0.495 | 0.328 | 0.178765 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p106 | w06 | b | 1000000101111111 | 0.495 | 0.328 | 0.178765 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p107 | w06 | a | 0111111010000000 | 0.495 | 0.328 | 0.182365 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p108 | w06 | b | 1000000101111111 | 0.495 | 0.328 | 0.182365 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p109 | w06 | a | 0111111010000000 | 0.05 | 0.414 | 0.171568 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p110 | w06 | b | 1000000101111111 | 0.05 | 0.414 | 0.171568 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p111 | w06 | a | 0111111010000000 | 0.3 | 0.414 | 0.171568 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p112 | w06 | b | 1000000101111111 | 0.3 | 0.414 | 0.171568 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p113 | w07 | a | 0111101011000000 | 0.05 | 0.4447 | 0.164370 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p114 | w07 | b | 1000010100111111 | 0.05 | 0.4447 | 0.164370 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p115 | w07 | a | 0111101011000000 | 0.3 | 0.4447 | 0.164370 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p116 | w07 | b | 1000010100111111 | 0.3 | 0.4447 | 0.164370 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p117 | w07 | a | 0111101011000000 | 0.05 | 0.4447 | 0.160770 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p118 | w07 | b | 1000010100111111 | 0.05 | 0.4447 | 0.160770 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p119 | w07 | a | 0111101011000000 | 0.3 | 0.4447 | 0.160770 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p120 | w07 | b | 1000010100111111 | 0.3 | 0.4447 | 0.160770 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p121 | w07 | a | 0111101011000000 | 0.495 | 0.328 | 0.178765 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p122 | w07 | b | 1000010100111111 | 0.495 | 0.328 | 0.178765 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p123 | w07 | a | 0111101011000000 | 0.495 | 0.328 | 0.182365 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p124 | w07 | b | 1000010100111111 | 0.495 | 0.328 | 0.182365 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p125 | w07 | a | 0111101011000000 | 0.05 | 0.414 | 0.171568 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p126 | w07 | b | 1000010100111111 | 0.05 | 0.414 | 0.171568 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p127 | w07 | a | 0111101011000000 | 0.3 | 0.414 | 0.171568 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p128 | w07 | b | 1000010100111111 | 0.3 | 0.414 | 0.171568 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p129 | w08 | a | 0110101111000000 | 0.05 | 0.4446 | 0.175908 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p130 | w08 | b | 1001010000111111 | 0.05 | 0.4446 | 0.175908 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p131 | w08 | a | 0110101111000000 | 0.3 | 0.4446 | 0.175908 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p132 | w08 | b | 1001010000111111 | 0.3 | 0.4446 | 0.175908 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p133 | w08 | a | 0110101111000000 | 0.05 | 0.4446 | 0.171462 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p134 | w08 | b | 1001010000111111 | 0.05 | 0.4446 | 0.171462 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p135 | w08 | a | 0110101111000000 | 0.3 | 0.4446 | 0.171462 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p136 | w08 | b | 1001010000111111 | 0.3 | 0.4446 | 0.171462 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p137 | w08 | a | 0110101111000000 | 0.495 | 0.3265 | 0.193687 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p138 | w08 | b | 1001010000111111 | 0.495 | 0.3265 | 0.193687 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p139 | w08 | a | 0110101111000000 | 0.495 | 0.3265 | 0.198133 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p140 | w08 | b | 1001010000111111 | 0.495 | 0.3265 | 0.198133 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p141 | w08 | a | 0110101111000000 | 0.05 | 0.4131 | 0.184798 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p142 | w08 | b | 1001010000111111 | 0.05 | 0.4131 | 0.184798 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p143 | w08 | a | 0110101111000000 | 0.3 | 0.4132 | 0.184798 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p144 | w08 | b | 1001010000111111 | 0.3 | 0.4132 | 0.184798 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p145 | w09 | a | 0110100111100000 | 0.05 | 0.4446 | 0.175908 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p146 | w09 | b | 1001011000011111 | 0.05 | 0.4446 | 0.175908 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p147 | w09 | a | 0110100111100000 | 0.3 | 0.4446 | 0.175908 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p148 | w09 | b | 1001011000011111 | 0.3 | 0.4446 | 0.175908 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p149 | w09 | a | 0110100111100000 | 0.05 | 0.4446 | 0.171462 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p150 | w09 | b | 1001011000011111 | 0.05 | 0.4446 | 0.171462 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p151 | w09 | a | 0110100111100000 | 0.3 | 0.4446 | 0.171462 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p152 | w09 | b | 1001011000011111 | 0.3 | 0.4446 | 0.171462 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p153 | w09 | a | 0110100111100000 | 0.495 | 0.3265 | 0.193687 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p154 | w09 | b | 1001011000011111 | 0.495 | 0.3265 | 0.193687 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p155 | w09 | a | 0110100111100000 | 0.495 | 0.3265 | 0.198133 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p156 | w09 | b | 1001011000011111 | 0.495 | 0.3265 | 0.198133 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p157 | w09 | a | 0110100111100000 | 0.05 | 0.4131 | 0.184798 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p158 | w09 | b | 1001011000011111 | 0.05 | 0.4131 | 0.184798 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p159 | w09 | a | 0110100111100000 | 0.3 | 0.4132 | 0.184798 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p160 | w09 | b | 1001011000011111 | 0.3 | 0.4132 | 0.184798 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p161 | w10 | a | 0111100010001001 | 0.05 | 0.4445 | 0.178929 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p162 | w10 | b | 1000011101110110 | 0.05 | 0.4445 | 0.178929 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p163 | w10 | a | 0111100010001001 | 0.3 | 0.4445 | 0.178929 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p164 | w10 | b | 1000011101110110 | 0.3 | 0.4445 | 0.178929 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p165 | w10 | a | 0111100010001001 | 0.05 | 0.4445 | 0.174081 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p166 | w10 | b | 1000011101110110 | 0.05 | 0.4445 | 0.174081 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p167 | w10 | a | 0111100010001001 | 0.3 | 0.4445 | 0.174081 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p168 | w10 | b | 1000011101110110 | 0.3 | 0.4445 | 0.174081 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p169 | w10 | a | 0111100010001001 | 0.495 | 0.3253 | 0.198319 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p170 | w10 | b | 1000011101110110 | 0.495 | 0.3253 | 0.198319 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p171 | w10 | a | 0111100010001001 | 0.495 | 0.3253 | 0.203167 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p172 | w10 | b | 1000011101110110 | 0.495 | 0.3253 | 0.203167 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p173 | w10 | a | 0111100010001001 | 0.05 | 0.4125 | 0.188624 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p174 | w10 | b | 1000011101110110 | 0.05 | 0.4125 | 0.188624 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p175 | w10 | a | 0111100010001001 | 0.3 | 0.4126 | 0.188624 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p176 | w10 | b | 1000011101110110 | 0.3 | 0.4126 | 0.188624 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p177 | w11 | a | 0110100110011000 | 0.05 | 0.4442 | 0.191831 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p178 | w11 | b | 1001011001100111 | 0.05 | 0.4442 | 0.191831 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p179 | w11 | a | 0110100110011000 | 0.3 | 0.4442 | 0.191831 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p180 | w11 | b | 1001011001100111 | 0.3 | 0.4442 | 0.191831 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p181 | w11 | a | 0110100110011000 | 0.05 | 0.4442 | 0.185757 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p182 | w11 | b | 1001011001100111 | 0.05 | 0.4442 | 0.185757 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p183 | w11 | a | 0110100110011000 | 0.3 | 0.4442 | 0.185757 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p184 | w11 | b | 1001011001100111 | 0.3 | 0.4442 | 0.185757 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p185 | w11 | a | 0110100110011000 | 0.495 | 0.3229 | 0.216131 | in | R | rho_sup | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p186 | w11 | b | 1001011001100111 | 0.495 | 0.3229 | 0.216131 | in | R | rho_sup | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p187 | w11 | a | 0110100110011000 | 0.495 | 0.3229 | 0.222205 | out | R | rho_sup | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p188 | w11 | b | 1001011001100111 | 0.495 | 0.3229 | 0.222205 | out | R | rho_sup | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p189 | w11 | a | 0110100110011000 | 0.05 | 0.4112 | 0.203981 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p190 | w11 | b | 1001011001100111 | 0.05 | 0.4112 | 0.203981 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p191 | w11 | a | 0110100110011000 | 0.3 | 0.4113 | 0.203981 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p192 | w11 | b | 1001011001100111 | 0.3 | 0.4113 | 0.203981 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p193 | w12 | a | 0110111011100000 | 0.05 | 0.001 | 0.220492 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p194 | w12 | b | 1001000100011111 | 0.05 | 0.001 | 0.220492 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p195 | w12 | a | 0110111011100000 | 0.05 | 0.2 | 0.220492 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p196 | w12 | b | 1001000100011111 | 0.05 | 0.2 | 0.220492 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p197 | w12 | a | 0110111011100000 | 0.45 | 0.001 | 0.220492 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p198 | w12 | b | 1001000100011111 | 0.45 | 0.001 | 0.220492 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p199 | w12 | a | 0110111011100000 | 0.45 | 0.2 | 0.220492 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p200 | w12 | b | 1001000100011111 | 0.45 | 0.2 | 0.220492 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p201 | w12 | a | 0110111011100000 | 0.05 | 0.2 | 0.196885 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p202 | w12 | b | 1001000100011111 | 0.05 | 0.2 | 0.196885 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p203 | w12 | a | 0110111011100000 | 0.45 | 0.001 | 0.196885 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p204 | w12 | b | 1001000100011111 | 0.45 | 0.001 | 0.196885 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p205 | w12 | a | 0110111011100000 | 0.05 | 0.2 | 0.185081 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p206 | w12 | b | 1001000100011111 | 0.05 | 0.2 | 0.185081 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p207 | w12 | a | 0110111011100000 | 0.45 | 0.001 | 0.185081 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p208 | w12 | b | 1001000100011111 | 0.45 | 0.001 | 0.185081 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p209 | w12 | a | 0110111011100000 | 0.05 | 0.2 | 0.244098 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p210 | w12 | b | 1001000100011111 | 0.05 | 0.2 | 0.244098 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p211 | w12 | a | 0110111011100000 | 0.45 | 0.001 | 0.244098 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p212 | w12 | b | 1001000100011111 | 0.45 | 0.001 | 0.244098 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p213 | w12 | a | 0110111011100000 | 0.05 | 0.2 | 0.255902 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 02 03 12 13 | no |
| p214 | w12 | b | 1001000100011111 | 0.05 | 0.2 | 0.255902 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 02 03 12 13 | no |
| p215 | w12 | a | 0110111011100000 | 0.45 | 0.001 | 0.255902 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 02 03 12 13 | no |
| p216 | w12 | b | 1001000100011111 | 0.45 | 0.001 | 0.255902 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 02 03 12 13 | no |
| p217 | w13 | a | 1000000100011111 | 0.05 | 0.001 | 0.223319 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p218 | w13 | b | 0111111011100000 | 0.05 | 0.001 | 0.223319 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p219 | w13 | a | 1000000100011111 | 0.05 | 0.2 | 0.223319 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p220 | w13 | b | 0111111011100000 | 0.05 | 0.2 | 0.223319 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p221 | w13 | a | 1000000100011111 | 0.45 | 0.001 | 0.223319 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p222 | w13 | b | 0111111011100000 | 0.45 | 0.001 | 0.223319 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p223 | w13 | a | 1000000100011111 | 0.45 | 0.2 | 0.223319 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p224 | w13 | b | 0111111011100000 | 0.45 | 0.2 | 0.223319 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p225 | w13 | a | 1000000100011111 | 0.05 | 0.2 | 0.219182 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p226 | w13 | b | 0111111011100000 | 0.05 | 0.2 | 0.219182 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p227 | w13 | a | 1000000100011111 | 0.45 | 0.001 | 0.219182 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p228 | w13 | b | 0111111011100000 | 0.45 | 0.001 | 0.219182 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p229 | w13 | a | 1000000100011111 | 0.05 | 0.2 | 0.217114 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p230 | w13 | b | 0111111011100000 | 0.05 | 0.2 | 0.217114 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p231 | w13 | a | 1000000100011111 | 0.45 | 0.001 | 0.217114 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p232 | w13 | b | 0111111011100000 | 0.45 | 0.001 | 0.217114 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p233 | w13 | a | 1000000100011111 | 0.05 | 0.2 | 0.227455 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p234 | w13 | b | 0111111011100000 | 0.05 | 0.2 | 0.227455 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p235 | w13 | a | 1000000100011111 | 0.45 | 0.001 | 0.227455 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p236 | w13 | b | 0111111011100000 | 0.45 | 0.001 | 0.227455 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p237 | w13 | a | 1000000100011111 | 0.05 | 0.2 | 0.229523 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p238 | w13 | b | 0111111011100000 | 0.05 | 0.2 | 0.229523 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p239 | w13 | a | 1000000100011111 | 0.45 | 0.001 | 0.229523 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p240 | w13 | b | 0111111011100000 | 0.45 | 0.001 | 0.229523 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p241 | w14 | a | 1000011000010111 | 0.05 | 0.001 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p242 | w14 | b | 0111100111101000 | 0.05 | 0.001 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p243 | w14 | a | 1000011000010111 | 0.05 | 0.2 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p244 | w14 | b | 0111100111101000 | 0.05 | 0.2 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p245 | w14 | a | 1000011000010111 | 0.45 | 0.001 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p246 | w14 | b | 0111100111101000 | 0.45 | 0.001 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p247 | w14 | a | 1000011000010111 | 0.45 | 0.2 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p248 | w14 | b | 0111100111101000 | 0.45 | 0.2 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p249 | w14 | a | 1000011000010111 | 0.05 | 0.2 | 0.239240 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p250 | w14 | b | 0111100111101000 | 0.05 | 0.2 | 0.239240 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p251 | w14 | a | 1000011000010111 | 0.45 | 0.001 | 0.239240 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p252 | w14 | b | 0111100111101000 | 0.45 | 0.001 | 0.239240 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p253 | w14 | a | 1000011000010111 | 0.05 | 0.2 | 0.235658 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p254 | w14 | b | 0111100111101000 | 0.05 | 0.2 | 0.235658 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p255 | w14 | a | 1000011000010111 | 0.45 | 0.001 | 0.235658 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p256 | w14 | b | 0111100111101000 | 0.45 | 0.001 | 0.235658 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p257 | w14 | a | 1000011000010111 | 0.05 | 0.2 | 0.253565 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p258 | w14 | b | 0111100111101000 | 0.05 | 0.2 | 0.253565 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p259 | w14 | a | 1000011000010111 | 0.45 | 0.001 | 0.253565 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p260 | w14 | b | 0111100111101000 | 0.45 | 0.001 | 0.253565 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p261 | w14 | a | 1000011000010111 | 0.05 | 0.2 | 0.257147 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 03 13 23 012 013 023 123 | no |
| p262 | w14 | b | 0111100111101000 | 0.05 | 0.2 | 0.257147 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 03 13 23 012 013 023 123 | no |
| p263 | w14 | a | 1000011000010111 | 0.45 | 0.001 | 0.257147 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 03 13 23 012 013 023 123 | no |
| p264 | w14 | b | 0111100111101000 | 0.45 | 0.001 | 0.257147 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 03 13 23 012 013 023 123 | no |
| p265 | w15 | a | 1001000000011111 | 0.05 | 0.001 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p266 | w15 | b | 0110111111100000 | 0.05 | 0.001 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p267 | w15 | a | 1001000000011111 | 0.05 | 0.2 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p268 | w15 | b | 0110111111100000 | 0.05 | 0.2 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p269 | w15 | a | 1001000000011111 | 0.45 | 0.001 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p270 | w15 | b | 0110111111100000 | 0.45 | 0.001 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p271 | w15 | a | 1001000000011111 | 0.45 | 0.2 | 0.246402 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p272 | w15 | b | 0110111111100000 | 0.45 | 0.2 | 0.246402 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p273 | w15 | a | 1001000000011111 | 0.05 | 0.2 | 0.239240 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p274 | w15 | b | 0110111111100000 | 0.05 | 0.2 | 0.239240 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p275 | w15 | a | 1001000000011111 | 0.45 | 0.001 | 0.239240 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p276 | w15 | b | 0110111111100000 | 0.45 | 0.001 | 0.239240 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p277 | w15 | a | 1001000000011111 | 0.05 | 0.2 | 0.235658 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p278 | w15 | b | 0110111111100000 | 0.05 | 0.2 | 0.235658 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p279 | w15 | a | 1001000000011111 | 0.45 | 0.001 | 0.235658 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p280 | w15 | b | 0110111111100000 | 0.45 | 0.001 | 0.235658 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p281 | w15 | a | 1001000000011111 | 0.05 | 0.2 | 0.253565 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p282 | w15 | b | 0110111111100000 | 0.05 | 0.2 | 0.253565 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p283 | w15 | a | 1001000000011111 | 0.45 | 0.001 | 0.253565 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p284 | w15 | b | 0110111111100000 | 0.45 | 0.001 | 0.253565 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p285 | w15 | a | 1001000000011111 | 0.05 | 0.2 | 0.257147 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p286 | w15 | b | 0110111111100000 | 0.05 | 0.2 | 0.257147 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p287 | w15 | a | 1001000000011111 | 0.45 | 0.001 | 0.257147 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p288 | w15 | b | 0110111111100000 | 0.45 | 0.001 | 0.257147 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 012 013 023 123 | no |
| p289 | w16 | a | 1000000100010111 | 0.05 | 0.001 | 0.270946 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p290 | w16 | b | 0111111011101000 | 0.05 | 0.001 | 0.270946 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p291 | w16 | a | 1000000100010111 | 0.05 | 0.2 | 0.270946 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p292 | w16 | b | 0111111011101000 | 0.05 | 0.2 | 0.270946 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p293 | w16 | a | 1000000100010111 | 0.45 | 0.001 | 0.270946 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p294 | w16 | b | 0111111011101000 | 0.45 | 0.001 | 0.270946 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p295 | w16 | a | 1000000100010111 | 0.45 | 0.2 | 0.270946 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p296 | w16 | b | 0111111011101000 | 0.45 | 0.2 | 0.270946 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p297 | w16 | a | 1000000100010111 | 0.05 | 0.2 | 0.248804 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p298 | w16 | b | 0111111011101000 | 0.05 | 0.2 | 0.248804 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p299 | w16 | a | 1000000100010111 | 0.45 | 0.001 | 0.248804 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p300 | w16 | b | 0111111011101000 | 0.45 | 0.001 | 0.248804 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p301 | w16 | a | 1000000100010111 | 0.05 | 0.2 | 0.237732 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p302 | w16 | b | 0111111011101000 | 0.05 | 0.2 | 0.237732 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p303 | w16 | a | 1000000100010111 | 0.45 | 0.001 | 0.237732 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p304 | w16 | b | 0111111011101000 | 0.45 | 0.001 | 0.237732 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p305 | w16 | a | 1000000100010111 | 0.05 | 0.2 | 0.293089 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p306 | w16 | b | 0111111011101000 | 0.05 | 0.2 | 0.293089 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p307 | w16 | a | 1000000100010111 | 0.45 | 0.001 | 0.293089 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p308 | w16 | b | 0111111011101000 | 0.45 | 0.001 | 0.293089 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p309 | w16 | a | 1000000100010111 | 0.05 | 0.2 | 0.304161 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p310 | w16 | b | 0111111011101000 | 0.05 | 0.2 | 0.304161 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p311 | w16 | a | 1000000100010111 | 0.45 | 0.001 | 0.304161 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p312 | w16 | b | 0111111011101000 | 0.45 | 0.001 | 0.304161 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p313 | w17 | a | 1000001101010110 | 0.05 | 0.001 | 0.257178 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p314 | w17 | b | 0111110010101001 | 0.05 | 0.001 | 0.257178 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p315 | w17 | a | 1000001101010110 | 0.05 | 0.2 | 0.257178 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p316 | w17 | b | 0111110010101001 | 0.05 | 0.2 | 0.257178 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p317 | w17 | a | 1000001101010110 | 0.45 | 0.001 | 0.257178 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p318 | w17 | b | 0111110010101001 | 0.45 | 0.001 | 0.257178 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p319 | w17 | a | 1000001101010110 | 0.45 | 0.2 | 0.257178 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p320 | w17 | b | 0111110010101001 | 0.45 | 0.2 | 0.257178 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p321 | w17 | a | 1000001101010110 | 0.05 | 0.2 | 0.247690 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p322 | w17 | b | 0111110010101001 | 0.05 | 0.2 | 0.247690 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p323 | w17 | a | 1000001101010110 | 0.45 | 0.001 | 0.247690 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p324 | w17 | b | 0111110010101001 | 0.45 | 0.001 | 0.247690 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p325 | w17 | a | 1000001101010110 | 0.05 | 0.2 | 0.242946 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p326 | w17 | b | 0111110010101001 | 0.05 | 0.2 | 0.242946 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p327 | w17 | a | 1000001101010110 | 0.45 | 0.001 | 0.242946 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p328 | w17 | b | 0111110010101001 | 0.45 | 0.001 | 0.242946 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p329 | w17 | a | 1000001101010110 | 0.05 | 0.2 | 0.266666 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p330 | w17 | b | 0111110010101001 | 0.05 | 0.2 | 0.266666 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p331 | w17 | a | 1000001101010110 | 0.45 | 0.001 | 0.266666 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p332 | w17 | b | 0111110010101001 | 0.45 | 0.001 | 0.266666 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p333 | w17 | a | 1000001101010110 | 0.05 | 0.2 | 0.271410 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 13 23 012 013 023 123 | no |
| p334 | w17 | b | 0111110010101001 | 0.05 | 0.2 | 0.271410 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 13 23 012 013 023 123 | no |
| p335 | w17 | a | 1000001101010110 | 0.45 | 0.001 | 0.271410 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 13 23 012 013 023 123 | no |
| p336 | w17 | b | 0111110010101001 | 0.45 | 0.001 | 0.271410 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 13 23 012 013 023 123 | no |
| p337 | w18 | a | 1001010000100111 | 0.05 | 0.001 | 0.283872 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p338 | w18 | b | 0110101111011000 | 0.05 | 0.001 | 0.283872 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p339 | w18 | a | 1001010000100111 | 0.05 | 0.2 | 0.283872 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p340 | w18 | b | 0110101111011000 | 0.05 | 0.2 | 0.283872 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p341 | w18 | a | 1001010000100111 | 0.45 | 0.001 | 0.283872 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p342 | w18 | b | 0110101111011000 | 0.45 | 0.001 | 0.283872 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p343 | w18 | a | 1001010000100111 | 0.45 | 0.2 | 0.283872 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p344 | w18 | b | 0110101111011000 | 0.45 | 0.2 | 0.283872 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p345 | w18 | a | 1001010000100111 | 0.05 | 0.2 | 0.269288 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p346 | w18 | b | 0110101111011000 | 0.05 | 0.2 | 0.269288 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p347 | w18 | a | 1001010000100111 | 0.45 | 0.001 | 0.269288 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p348 | w18 | b | 0110101111011000 | 0.45 | 0.001 | 0.269288 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p349 | w18 | a | 1001010000100111 | 0.05 | 0.2 | 0.261996 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p350 | w18 | b | 0110101111011000 | 0.05 | 0.2 | 0.261996 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p351 | w18 | a | 1001010000100111 | 0.45 | 0.001 | 0.261996 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p352 | w18 | b | 0110101111011000 | 0.45 | 0.001 | 0.261996 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p353 | w18 | a | 1001010000100111 | 0.05 | 0.2 | 0.298457 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p354 | w18 | b | 0110101111011000 | 0.05 | 0.2 | 0.298457 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p355 | w18 | a | 1001010000100111 | 0.45 | 0.001 | 0.298457 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p356 | w18 | b | 0110101111011000 | 0.45 | 0.001 | 0.298457 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p357 | w18 | a | 1001010000100111 | 0.05 | 0.2 | 0.305749 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 03 12 23 012 013 023 123 | no |
| p358 | w18 | b | 0110101111011000 | 0.05 | 0.2 | 0.305749 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 03 12 23 012 013 023 123 | no |
| p359 | w18 | a | 1001010000100111 | 0.45 | 0.001 | 0.305749 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 03 12 23 012 013 023 123 | no |
| p360 | w18 | b | 0110101111011000 | 0.45 | 0.001 | 0.305749 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 03 12 23 012 013 023 123 | no |
| p361 | w19 | a | 1000000000010111 | 0.05 | 0.001 | 0.306169 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p362 | w19 | b | 0111111111101000 | 0.05 | 0.001 | 0.306169 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p363 | w19 | a | 1000000000010111 | 0.05 | 0.2 | 0.306169 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p364 | w19 | b | 0111111111101000 | 0.05 | 0.2 | 0.306169 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p365 | w19 | a | 1000000000010111 | 0.45 | 0.001 | 0.306169 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p366 | w19 | b | 0111111111101000 | 0.45 | 0.001 | 0.306169 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p367 | w19 | a | 1000000000010111 | 0.45 | 0.2 | 0.306169 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p368 | w19 | b | 0111111111101000 | 0.45 | 0.2 | 0.306169 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p369 | w19 | a | 1000000000010111 | 0.05 | 0.2 | 0.293823 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p370 | w19 | b | 0111111111101000 | 0.05 | 0.2 | 0.293823 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p371 | w19 | a | 1000000000010111 | 0.45 | 0.001 | 0.293823 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p372 | w19 | b | 0111111111101000 | 0.45 | 0.001 | 0.293823 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p373 | w19 | a | 1000000000010111 | 0.05 | 0.2 | 0.287651 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p374 | w19 | b | 0111111111101000 | 0.05 | 0.2 | 0.287651 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p375 | w19 | a | 1000000000010111 | 0.45 | 0.001 | 0.287651 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p376 | w19 | b | 0111111111101000 | 0.45 | 0.001 | 0.287651 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p377 | w19 | a | 1000000000010111 | 0.05 | 0.2 | 0.318514 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p378 | w19 | b | 0111111111101000 | 0.05 | 0.2 | 0.318514 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p379 | w19 | a | 1000000000010111 | 0.45 | 0.001 | 0.318514 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p380 | w19 | b | 0111111111101000 | 0.45 | 0.001 | 0.318514 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p381 | w19 | a | 1000000000010111 | 0.05 | 0.2 | 0.324686 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 | no |
| p382 | w19 | b | 0111111111101000 | 0.05 | 0.2 | 0.324686 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 | no |
| p383 | w19 | a | 1000000000010111 | 0.45 | 0.001 | 0.324686 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 | no |
| p384 | w19 | b | 0111111111101000 | 0.45 | 0.001 | 0.324686 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 | no |
| p385 | w20 | a | 1000000100010110 | 0.05 | 0.001 | 0.323264 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p386 | w20 | b | 0111111011101001 | 0.05 | 0.001 | 0.323264 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p387 | w20 | a | 1000000100010110 | 0.05 | 0.2 | 0.323264 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p388 | w20 | b | 0111111011101001 | 0.05 | 0.2 | 0.323264 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p389 | w20 | a | 1000000100010110 | 0.45 | 0.001 | 0.323264 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p390 | w20 | b | 0111111011101001 | 0.45 | 0.001 | 0.323264 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p391 | w20 | a | 1000000100010110 | 0.45 | 0.2 | 0.323264 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p392 | w20 | b | 0111111011101001 | 0.45 | 0.2 | 0.323264 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p393 | w20 | a | 1000000100010110 | 0.05 | 0.2 | 0.308288 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p394 | w20 | b | 0111111011101001 | 0.05 | 0.2 | 0.308288 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p395 | w20 | a | 1000000100010110 | 0.45 | 0.001 | 0.308288 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p396 | w20 | b | 0111111011101001 | 0.45 | 0.001 | 0.308288 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p397 | w20 | a | 1000000100010110 | 0.05 | 0.2 | 0.300800 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p398 | w20 | b | 0111111011101001 | 0.05 | 0.2 | 0.300800 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p399 | w20 | a | 1000000100010110 | 0.45 | 0.001 | 0.300800 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p400 | w20 | b | 0111111011101001 | 0.45 | 0.001 | 0.300800 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p401 | w20 | a | 1000000100010110 | 0.05 | 0.2 | 0.338241 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p402 | w20 | b | 0111111011101001 | 0.05 | 0.2 | 0.338241 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p403 | w20 | a | 1000000100010110 | 0.45 | 0.001 | 0.338241 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p404 | w20 | b | 0111111011101001 | 0.45 | 0.001 | 0.338241 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p405 | w20 | a | 1000000100010110 | 0.05 | 0.2 | 0.345729 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p406 | w20 | b | 0111111011101001 | 0.05 | 0.2 | 0.345729 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p407 | w20 | a | 1000000100010110 | 0.45 | 0.001 | 0.345729 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p408 | w20 | b | 0111111011101001 | 0.45 | 0.001 | 0.345729 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 | no |
| p409 | w21 | a | 0001111011100000 | 0.05 | 0.4486 | 0.320504 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p410 | w21 | b | 1110000100011111 | 0.05 | 0.4486 | 0.320504 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p411 | w21 | a | 0001111011100000 | 0.3 | 0.4486 | 0.320504 | in | L | tau0=f | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p412 | w21 | b | 1110000100011111 | 0.3 | 0.4486 | 0.320504 | in | L | tau0=f | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p413 | w21 | a | 0001111011100000 | 0.05 | 0.4486 | 0.317654 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p414 | w21 | b | 1110000100011111 | 0.05 | 0.4486 | 0.317654 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p415 | w21 | a | 0001111011100000 | 0.3 | 0.4486 | 0.317654 | out | L | tau0=f | 0 | 0 | 0 | no | yes | - | no |
| p416 | w21 | b | 1110000100011111 | 0.3 | 0.4486 | 0.317654 | out | L | tau0=f | 1 | 1 | 1 | no | yes | - | no |
| p417 | w21 | a | 0001111011100000 | 0.05 | 0.4366 | 0.331908 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p418 | w21 | b | 1110000100011111 | 0.05 | 0.4366 | 0.331908 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p419 | w21 | a | 0001111011100000 | 0.3 | 0.4366 | 0.331908 | in | R | K | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p420 | w21 | b | 1110000100011111 | 0.3 | 0.4366 | 0.331908 | in | R | K | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p421 | w21 | a | 0001111011100000 | 0.05 | 0.4366 | 0.334758 | out | R | K | 0 | 0 | 0 | no | yes | 0 1 01 0123 | no |
| p422 | w21 | b | 1110000100011111 | 0.05 | 0.4366 | 0.334758 | out | R | K | 1 | 1 | 1 | no | yes | 0 1 01 0123 | no |
| p423 | w21 | a | 0001111011100000 | 0.3 | 0.4366 | 0.334758 | out | R | K | 0 | 0 | 0 | no | yes | 0 1 01 0123 | no |
| p424 | w21 | b | 1110000100011111 | 0.3 | 0.4366 | 0.334758 | out | R | K | 1 | 1 | 1 | no | yes | 0 1 01 0123 | no |
| p425 | w21 | a | 0001111011100000 | 0.05 | 0.4428 | 0.326206 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p426 | w21 | b | 1110000100011111 | 0.05 | 0.4428 | 0.326206 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p427 | w21 | a | 0001111011100000 | 0.3 | 0.4428 | 0.326206 | mid | M | - | 0 | 0 | 0 | yes | yes | 0123 | yes |
| p428 | w21 | b | 1110000100011111 | 0.3 | 0.4428 | 0.326206 | mid | M | - | 1 | 1 | 1 | yes | yes | 0123 | yes |
| p429 | w22 | a | 1001000000000111 | 0.05 | 0.001 | 0.334476 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p430 | w22 | b | 0110111111111000 | 0.05 | 0.001 | 0.334476 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p431 | w22 | a | 1001000000000111 | 0.05 | 0.2 | 0.334476 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p432 | w22 | b | 0110111111111000 | 0.05 | 0.2 | 0.334476 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p433 | w22 | a | 1001000000000111 | 0.45 | 0.001 | 0.334476 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p434 | w22 | b | 0110111111111000 | 0.45 | 0.001 | 0.334476 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p435 | w22 | a | 1001000000000111 | 0.45 | 0.2 | 0.334476 | mid | M | - | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p436 | w22 | b | 0110111111111000 | 0.45 | 0.2 | 0.334476 | mid | M | - | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p437 | w22 | a | 1001000000000111 | 0.05 | 0.2 | 0.327895 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p438 | w22 | b | 0110111111111000 | 0.05 | 0.2 | 0.327895 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p439 | w22 | a | 1001000000000111 | 0.45 | 0.001 | 0.327895 | in | L | tau0=f | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p440 | w22 | b | 0110111111111000 | 0.45 | 0.001 | 0.327895 | in | L | tau0=f | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p441 | w22 | a | 1001000000000111 | 0.05 | 0.2 | 0.324605 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p442 | w22 | b | 0110111111111000 | 0.05 | 0.2 | 0.324605 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p443 | w22 | a | 1001000000000111 | 0.45 | 0.001 | 0.324605 | out | L | tau0=f | 1 | 0 | 0 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p444 | w22 | b | 0110111111111000 | 0.45 | 0.001 | 0.324605 | out | L | tau0=f | 0 | 1 | 1 | no | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no |
| p445 | w22 | a | 1001000000000111 | 0.05 | 0.2 | 0.341057 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p446 | w22 | b | 0110111111111000 | 0.05 | 0.2 | 0.341057 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p447 | w22 | a | 1001000000000111 | 0.45 | 0.001 | 0.341057 | in | R | K | 1 | 0 | 0 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p448 | w22 | b | 0110111111111000 | 0.45 | 0.001 | 0.341057 | in | R | K | 0 | 1 | 1 | yes | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no |
| p449 | w22 | a | 1001000000000111 | 0.05 | 0.2 | 0.344347 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 02 03 12 13 23 012 013 023 123 | no |
| p450 | w22 | b | 0110111111111000 | 0.05 | 0.2 | 0.344347 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 02 03 12 13 23 012 013 023 123 | no |
| p451 | w22 | a | 1001000000000111 | 0.45 | 0.001 | 0.344347 | out | R | K | 1 | 0 | 0 | no | no | 0 1 2 3 02 03 12 13 23 012 013 023 123 | no |
| p452 | w22 | b | 0110111111111000 | 0.45 | 0.001 | 0.344347 | out | R | K | 0 | 1 | 1 | no | no | 0 1 2 3 02 03 12 13 23 012 013 023 123 | no |
