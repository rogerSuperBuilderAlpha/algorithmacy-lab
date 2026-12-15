# four_voter_sigma_reach — pre-registered hypotheses

Written and committed before any PyPhi evaluation of the points of this study. No PyPhi number of this study exists anywhere.
**What I ran before registering (formula code only, no PyPhi):** the exhaustive four-voter formula scan of #1538 (to get the 770 points), the closed forms below, and the choice of the PyPhi points. The closed form is #1543's, written for four voters. `study.py` in this folder is not pushed until after this file.

## Question

#1538 found, with its η grid (0.01 to 0.49, all 65,536 four-voter tables, both signs s), **770 points where no single voter, no pair and no triple moves the hub's reading toward its next output σ, but all four voters together do**. It did not check whether σ itself can be the needed value. σ is the hub's effect state, set by the hub's noise p and the voters' noise q. Which of the 770 are reachable for some (p, q) with 0 < p < ½ and 0 < q < ½, and over what (p, q) region? PyPhi must confirm a sample of reachable and unreachable points, the class signs must follow the formula, and sia is reported next to the true minimum.

## Model and closed form (four voters, as #1517 to #1543)

Hub S (node 0) reads four voters through a table t of 16 entries with input noise η; each voter copies S flipped with probability q; S's output is flipped with probability p; state 0 0 0 0 0. Let f = (number of ones in t)/16, τ0(η) = the chance the table reads 1 when all four voters read 0 through input noise η, P1 = p + (1 − 2p) τ0, F = p + (1 − 2p) f, c(q) = log2(2 / (1 + (q/(1 − q))^4)) (it falls from 1 at q = 0 to 0 at q = ½), h0(x, F) = x log2(x/F) − (1 − x) log2((1 − x)/(1 − F)).
- The hub's effect state is σ = 1 exactly when h0(P1, F) + c (2 P1 − 1) > 0.
- The gain of a voter set K is G_K = s (T_K(0) − T(0)) with s = +1 when σ = 1 and −1 when σ = 0. Its sign depends on the table and η only through the single number G_K/(1 − 2p); only s depends on (p, q). So the 770 points are the same set of "(t, s, η) with only the full set flipping" for every (p, q) at which σ matches s.
- **Complement.** Replace t by 1 − t: P1 → 1 − P1, F → 1 − F, σ → 1 − σ, and every G_K is unchanged (the sign s flips and so does the change in T). So the 770 points come in complement pairs and reachability is identical inside a pair. Below, "orientation a" is the member with f ≤ ½ and "b" its complement.
- **For f < ½** write ρ = (τ0 − f)/(½ − f), where P1 sits between F and ½ (ρ is the same for every p and q). If ρ ≥ 1 then P1 ≥ ½ and σ = 1 at every (p, q). If ρ ≤ 0 then P1 ≤ F and σ = 0 at every (p, q). If 0 < ρ < 1 then σ = 1 iff c(q) < c* = h0(P1, F)/(1 − 2 P1), i.e. iff q > q*(p) with q* = r/(1 + r), r = (2^(1 − c*) − 1)^(1/4) (no q works for σ = 0 when c* ≥ 1). As p → ½ and q → 0, the hub's threshold position tends to ln 2/(1 + ln 2) = 0.409384 and is below it everywhere else (#1543; checked on a grid for the f values here, not proved), so **σ = 0 is reachable iff ρ < ln 2/(1 + ln 2)**, and σ = 1 iff ρ > 0.
- **For f = ½**, F = ½ for every p and σ = 1 iff τ0 > ½, whatever p and q are.
- **Two-number test.** A point is σ-reachable iff the needed σ (after complementing to f ≤ ½) is 0 with ρ < ln 2/(1 + ln 2) (or ρ ≤ 0), or 1 with ρ > 0; for f = ½ iff τ0 is on the needed side of ½. It uses only τ0 and f.

## Registered predictions (formula code, exact decimals)

- the 770 points: 770 (sign +1: 385, -1: 385), 260 distinct tables, 73 symmetry classes of (table, eta), 770 of the 770 have their complement point (complement table, opposite sign, same eta) in the set
- two-number test: cond/True -> 324; half/False -> 36; rho-high/False -> 128; sigma1-need/False -> 282; reachable 324 of 770, unreachable 446
- two-number test against a brute-force search for the needed sigma over 150 (p, q) cells for each of the 403 distinct (table, sign, eta) after complementing to f <= 1/2: 770 of 770 points agree
- reachable classes: largest rho 0.398400 (rho_sup = ln2/(1+ln2) = 0.409384); smallest rho among the unreachable classes with rho above 0 0.418611; largest c*(p = 0.0001) 0.958011; q* on the p grid from 0.293060 to 0.499018; c* decreasing in p on the 101-point grid: True
- region lattice: sigma = 0 iff q <= q*(p), and the closed form equals the direct sigma, at 640 of 640 lattice points

- No PyPhi value of this study is used in any of them.

**The answer I expect.** 324 of the 770 points are σ-reachable (162 complement pairs; all 324 need the hub's output to be the one the table gives *less* often, σ = 0 for f < ½ tables, and have ρ between 0.007764 and 0.398400). The region is q ≤ q*(p) for every p in (0, ½): it contains p → 0 (c*(p = 0.0001) is at most 0.958011), and q* runs from 0.293060 to 0.499018 on the p grid. The other 446 are not reachable at any (p, q): 282 need the other σ while P1 is at or below F (ρ ≤ 0, σ is 0 at every (p, q)), 36 have f = ½ with τ0 on the wrong side of ½, and 128 have ρ ≥ 0.418611 (above 0.409384, so the hub always reads the other value).

## PyPhi sample (604 points, tables below)

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0 0 0 0 0) and, for every point, every partition of `system_partitions(…, "SET_UNI/BI")` through `evaluate_partition`, PyPhi pin b78d0e342, `/workspace/obgs-venv/bin/python`, 2 workers, cached. **Disclosure:** `graphillion` is a one-file stub in that environment; system Φ does not use it.
- 73 symmetry classes of the 770 points (voter relabelling and complement), each run in both orientations a and b.
- A **reachable class** (32 classes) gets two p values (0.05, 0.3) and at each one cell just inside the region (q = 0.9 q*, group R-in) and one outside it (q = min(1.1 q*, halfway from q* to ½), group R-out): 8 points per class.
- An **unreachable class** (41 classes) gets four corner cells (p, q) = (0.05, 0.001), (0.05, 0.2), (0.45, 0.001), (0.45, 0.2) (group U); the 10 classes with ρ at or above 0.409384 get also (0.495, 0.0005), the cell nearest to the corner where the hub's threshold is largest (group U-corner). Per class and orientation this is 4 or 5 points.
- Negative class: φ_e(K, ∅) < −1e-9 for a voter set K (15 sets). "Quad-only" means the negative classes are exactly {0 1 2 3}. "Set-only" means no single class is negative and some class of two or more voters is.

## Hypotheses

- **H1.** The study code reproduces both prediction tables below: 73 class rows and 604 point rows, every cell.
- **H2.** The 770 points reproduce #1538: 770 points, 385 with each sign, 260 distinct tables, 73 symmetry classes, and every point has its complement partner.
- **H3.** The two-number test classifies 324 points reachable and 446 unreachable, the unreachable split 282 (needs σ = 1 with P1 ≤ F) + 36 (f = ½ on the wrong side) + 128 (ρ ≥ ρ_sup).
- **H4.** A brute-force search for the needed σ over 150 (p, q) cells per (table, sign, η) agrees with the two-number test at 770 of 770 points.
- **H5.** The region facts above hold: for the reachable classes the largest ρ is 0.398400, c*(p = 0.0001) is at most 0.958011, c* falls with p on the 101-point p grid, q* on that grid lies between 0.293060 and 0.499018, and on a lattice of 640 (p, q) cells around q* the direct σ equals 0 iff q ≤ q* and equals the closed form at 640 of 640.
- **H6.** PyPhi, R-in points (128): every one is quad-only (negative classes exactly {0 1 2 3}) and set-only.
- **H7.** PyPhi, R-out and U points (476): none is quad-only; every one has at least one single class negative.
- **H8.** PyPhi: the hub's effect state is (σ, 0, 0, 0, 0) with σ from the formula at all 604 points, and no cause value is below −1e-12.
- **H9.** Class signs: at all 604 points and all 15 classes (9,060), φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9 (with σ the hub's effect state).
- **H10.** Complement pairs (302 pairs of points with the same p, q, η): σ is opposite, the 15 class signs are equal, and quad-only status is equal, at 302 of 302.
- **H11.** Φ (the minimum over all partitions) is below −1e-9 at all 604 points, and the sign of sia's Φ matches.

## Expected result and the less sure predictions

I expect H1 to H11 to hold. I am least sure of H10 (it asks PyPhi to respect a symmetry that I derived from the formula, not from the code), H8 (cause values: #1543 had none negative for three voters) and H7's "at least one single class negative" at the eight U points whose negative classes are 8 of 15 (they include singles by the table).

## Limits fixed in advance

- Four voters, 770 points of #1538's η grid (0.01 steps), f ≤ ½ orientation for the formulas and both orientations for PyPhi. Fixed state 0 0 0 0 0, p < ½, q < ½, one hub, equally reliable voters. "ρ below ln 2/(1 + ln 2) is exactly the reachable range" rests on the p-dependence being monotone, which is checked on grids here and in #1543, not proved.
- The 604 points are chosen near the region's boundary (q = 0.9 q* and 1.1 q*) and at corners; they test the boundary, not a random sample of the region.
- Stay off reliability ε vectors, dummy tables, six voters, κ and the fifth-voter threshold; off the ρθ-monotonicity proof, the two-voter 16-table scan and the X/Y three-voter region; no study of the `sia` early stop (sia is reported next to the true minimum only).

## Class table (73 classes; one row each, representative with f ≤ ½; "points of the 770" counts both orientations)

| class | table (voter order 0123, entries for voter-read states 0..15) | s | eta | points of the 770 | ones/16 | rho | two-number test | reachable | c*(p=0.0001) | q*(p=0.2) | q*(p=0.495) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| c01 | 0110100010000000 | -1 | 0.09 | 2 | 4 | 0.085142 | cond | yes | 0.136083 | 0.487719 | 0.487772 |
| c02 | 0110100010000000 | -1 | 0.1 | 2 | 4 | 0.166400 | cond | yes | 0.295278 | 0.471704 | 0.471950 |
| c03 | 0110100010000000 | -1 | 0.11 | 2 | 4 | 0.240745 | cond | yes | 0.473566 | 0.450473 | 0.451152 |
| c04 | 0111100010000000 | -1 | 0.11 | 12 | 5 | 0.038777 | cond | yes | 0.058382 | 0.494846 | 0.494851 |
| c05 | 0110100010000000 | -1 | 0.12 | 2 | 4 | 0.308426 | cond | yes | 0.671437 | 0.419504 | 0.421190 |
| c06 | 0111100010000000 | -1 | 0.12 | 12 | 5 | 0.137376 | cond | yes | 0.232183 | 0.478133 | 0.478216 |
| c07 | 0110100110000000 | -1 | 0.12 | 8 | 5 | 0.086012 | cond | yes | 0.136686 | 0.487599 | 0.487628 |
| c08 | 0110100010000001 | -1 | 0.12 | 2 | 5 | 0.079008 | cond | yes | 0.124534 | 0.488751 | 0.488775 |
| c09 | 0110100010000000 | -1 | 0.13 | 2 | 4 | 0.369686 | cond | yes | 0.888956 | 0.361261 | 0.366760 |
| c10 | 0111100010000000 | -1 | 0.13 | 12 | 5 | 0.227804 | cond | yes | 0.432773 | 0.455103 | 0.455413 |
| c11 | 0110100110000000 | -1 | 0.13 | 8 | 5 | 0.169776 | cond | yes | 0.298822 | 0.471027 | 0.471167 |
| c12 | 0110100010000001 | -1 | 0.13 | 2 | 5 | 0.161105 | cond | yes | 0.280460 | 0.473031 | 0.473154 |
| c13 | 0110101011000000 | -1 | 0.14 | 6 | 6 | 0.081469 | cond | yes | 0.128297 | 0.488364 | 0.488375 |
| c14 | 0110100010000001 | -1 | 0.14 | 2 | 5 | 0.235069 | cond | yes | 0.451031 | 0.452721 | 0.453062 |
| c15 | 0110101011000000 | -1 | 0.15 | 6 | 6 | 0.207900 | cond | yes | 0.381081 | 0.461265 | 0.461369 |
| c16 | 0110101011000000 | -1 | 0.16 | 6 | 6 | 0.323658 | cond | yes | 0.696952 | 0.411083 | 0.411581 |
| c17 | 0111111010000000 | -1 | 0.17 | 8 | 7 | 0.176685 | cond | yes | 0.310012 | 0.469508 | 0.469525 |
| c18 | 0110101011000000 | -1 | 0.17 | 6 | 6 | 0.429069 | rho-high | no | - | - | - |
| c19 | 0111101011000000 | -1 | 0.17 | 24 | 7 | 0.176685 | cond | yes | 0.310012 | 0.469508 | 0.469525 |
| c20 | 0111111010000000 | -1 | 0.18 | 8 | 7 | 0.397476 | cond | yes | 0.954318 | 0.299419 | 0.300454 |
| c21 | 0110101011000000 | -1 | 0.18 | 6 | 6 | 0.524452 | rho-high | no | - | - | - |
| c22 | 0111101011000000 | -1 | 0.18 | 24 | 7 | 0.397476 | cond | yes | 0.954318 | 0.299419 | 0.300454 |
| c23 | 0110101111000000 | -1 | 0.18 | 24 | 7 | 0.125420 | cond | yes | 0.207087 | 0.480573 | 0.480580 |
| c24 | 0110100111100000 | -1 | 0.18 | 24 | 7 | 0.125420 | cond | yes | 0.207087 | 0.480573 | 0.480580 |
| c25 | 0110101011000001 | -1 | 0.18 | 6 | 7 | 0.065700 | cond | yes | 0.101502 | 0.490877 | 0.490878 |
| c26 | 0111111010000000 | -1 | 0.19 | 8 | 7 | 0.599213 | rho-high | no | - | - | - |
| c27 | 0110101011000000 | -1 | 0.19 | 6 | 6 | 0.610125 | rho-high | no | - | - | - |
| c28 | 0111101011000000 | -1 | 0.19 | 24 | 7 | 0.599213 | rho-high | no | - | - | - |
| c29 | 0110101111000000 | -1 | 0.19 | 24 | 7 | 0.309142 | cond | yes | 0.646986 | 0.420675 | 0.420773 |
| c30 | 0110100111100000 | -1 | 0.19 | 24 | 7 | 0.309142 | cond | yes | 0.646986 | 0.420675 | 0.420773 |
| c31 | 0110100110011000 | -1 | 0.19 | 12 | 7 | 0.019071 | cond | yes | 0.028053 | 0.497546 | 0.497546 |
| c32 | 0110101011000001 | -1 | 0.19 | 6 | 7 | 0.241101 | cond | yes | 0.459145 | 0.450991 | 0.451030 |
| c33 | 0110101111000000 | -1 | 0.2 | 24 | 7 | 0.475200 | rho-high | no | - | - | - |
| c34 | 0110111011100000 | -1 | 0.2 | 6 | 8 | - | half | no | - | - | - |
| c35 | 0110100111100000 | -1 | 0.2 | 24 | 7 | 0.475200 | rho-high | no | - | - | - |
| c36 | 0110100110011000 | -1 | 0.2 | 12 | 7 | 0.168000 | cond | yes | 0.291679 | 0.471566 | 0.471580 |
| c37 | 0110101011000001 | -1 | 0.2 | 6 | 7 | 0.398400 | cond | yes | 0.958011 | 0.295123 | 0.296239 |
| c38 | 0110111011100000 | -1 | 0.21 | 6 | 8 | - | half | no | - | - | - |
| c39 | 0110100110011000 | -1 | 0.21 | 12 | 7 | 0.300927 | cond | yes | 0.622362 | 0.425311 | 0.425399 |
| c40 | 0110101011000001 | -1 | 0.21 | 6 | 7 | 0.538291 | rho-high | no | - | - | - |
| c41 | 0110111011100000 | -1 | 0.22 | 6 | 8 | - | half | no | - | - | - |
| c42 | 0110100110011000 | -1 | 0.22 | 12 | 7 | 0.418611 | rho-high | no | - | - | - |
| c43 | 1001000100010111 | +1 | 0.22 | 12 | 7 | -0.037417 | sigma1-need | no | - | - | - |
| c44 | 0110111011100000 | -1 | 0.23 | 6 | 8 | - | half | no | - | - | - |
| c45 | 0110100110011000 | -1 | 0.23 | 12 | 7 | 0.521791 | rho-high | no | - | - | - |
| c46 | 0110111011100000 | -1 | 0.24 | 6 | 8 | - | half | no | - | - | - |
| c47 | 1000001101010101 | +1 | 0.24 | 24 | 7 | -0.040036 | sigma1-need | no | - | - | - |
| c48 | 1000001100110101 | +1 | 0.24 | 24 | 7 | -0.040036 | sigma1-need | no | - | - | - |
| c49 | 0110111011100000 | -1 | 0.25 | 6 | 8 | - | half | no | - | - | - |
| c50 | 1000001101010110 | +1 | 0.25 | 6 | 7 | -0.062500 | sigma1-need | no | - | - | - |
| c51 | 1000001101010101 | +1 | 0.25 | 24 | 7 | -0.187500 | sigma1-need | no | - | - | - |
| c52 | 1000001100110101 | +1 | 0.25 | 24 | 7 | -0.187500 | sigma1-need | no | - | - | - |
| c53 | 1000000100010111 | +1 | 0.25 | 2 | 6 | -0.062500 | sigma1-need | no | - | - | - |
| c54 | 1000001101010110 | +1 | 0.26 | 6 | 7 | -0.185180 | sigma1-need | no | - | - | - |
| c55 | 1000000100010111 | +1 | 0.26 | 2 | 6 | -0.148316 | sigma1-need | no | - | - | - |
| c56 | 1000001101011001 | +1 | 0.27 | 24 | 7 | -0.046732 | sigma1-need | no | - | - | - |
| c57 | 1000000100010111 | +1 | 0.27 | 2 | 6 | -0.225831 | sigma1-need | no | - | - | - |
| c58 | 1000001101011001 | +1 | 0.28 | 24 | 7 | -0.145221 | sigma1-need | no | - | - | - |
| c59 | 1000000100010111 | +1 | 0.28 | 2 | 6 | -0.295145 | sigma1-need | no | - | - | - |
| c60 | 1000001101011001 | +1 | 0.29 | 24 | 7 | -0.231897 | sigma1-need | no | - | - | - |
| c61 | 1000000100010111 | +1 | 0.29 | 2 | 6 | -0.356365 | sigma1-need | no | - | - | - |
| c62 | 1000001101011001 | +1 | 0.3 | 24 | 7 | -0.307200 | sigma1-need | no | - | - | - |
| c63 | 1000000100010101 | +1 | 0.3 | 8 | 5 | -0.040533 | sigma1-need | no | - | - | - |
| c64 | 1000000100010110 | +1 | 0.31 | 2 | 5 | -0.019230 | sigma1-need | no | - | - | - |
| c65 | 1000000100010101 | +1 | 0.31 | 8 | 5 | -0.079606 | sigma1-need | no | - | - | - |
| c66 | 0001111011100000 | -1 | 0.32 | 12 | 7 | 0.007764 | cond | yes | 0.011290 | 0.499018 | 0.499018 |
| c67 | 1000000100010110 | +1 | 0.32 | 2 | 5 | -0.050972 | sigma1-need | no | - | - | - |
| c68 | 1000000100010101 | +1 | 0.32 | 8 | 5 | -0.113887 | sigma1-need | no | - | - | - |
| c69 | 0001111011100000 | -1 | 0.33 | 12 | 7 | 0.086874 | cond | yes | 0.137349 | 0.487481 | 0.487484 |
| c70 | 1000000100010110 | +1 | 0.33 | 2 | 5 | -0.078281 | sigma1-need | no | - | - | - |
| c71 | 1000000100011001 | +1 | 0.33 | 12 | 5 | -0.011140 | sigma1-need | no | - | - | - |
| c72 | 1000000100010110 | +1 | 0.34 | 2 | 5 | -0.101280 | sigma1-need | no | - | - | - |
| c73 | 1000000100011001 | +1 | 0.34 | 12 | 5 | -0.038147 | sigma1-need | no | - | - | - |

## Point table (604 points: 128 R-in, 128 R-out, 328 U, 20 U-corner; "negative classes" are the voter sets K with G_K > 1e-9 under the formula's sigma)

| point | class | orient | table | p | q | eta | group | needs sigma | sigma (direct) | sigma (c < c*) | in region | negative classes | set-only | quad-only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p001 | c01 | a | 0110100010000000 | 0.05 | 0.4389 | 0.09 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p002 | c01 | a | 0110100010000000 | 0.05 | 0.4938 | 0.09 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p003 | c01 | a | 0110100010000000 | 0.3 | 0.439 | 0.09 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p004 | c01 | a | 0110100010000000 | 0.3 | 0.4939 | 0.09 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p005 | c01 | b | 1001011101111111 | 0.05 | 0.4389 | 0.09 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p006 | c01 | b | 1001011101111111 | 0.05 | 0.4938 | 0.09 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p007 | c01 | b | 1001011101111111 | 0.3 | 0.439 | 0.09 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p008 | c01 | b | 1001011101111111 | 0.3 | 0.4939 | 0.09 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p009 | c02 | a | 0110100010000000 | 0.05 | 0.4242 | 0.1 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p010 | c02 | a | 0110100010000000 | 0.05 | 0.4857 | 0.1 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p011 | c02 | a | 0110100010000000 | 0.3 | 0.4247 | 0.1 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p012 | c02 | a | 0110100010000000 | 0.3 | 0.4859 | 0.1 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p013 | c02 | b | 1001011101111111 | 0.05 | 0.4242 | 0.1 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p014 | c02 | b | 1001011101111111 | 0.05 | 0.4857 | 0.1 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p015 | c02 | b | 1001011101111111 | 0.3 | 0.4247 | 0.1 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p016 | c02 | b | 1001011101111111 | 0.3 | 0.4859 | 0.1 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p017 | c03 | a | 0110100010000000 | 0.05 | 0.4045 | 0.11 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p018 | c03 | a | 0110100010000000 | 0.05 | 0.4747 | 0.11 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p019 | c03 | a | 0110100010000000 | 0.3 | 0.4058 | 0.11 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p020 | c03 | a | 0110100010000000 | 0.3 | 0.4754 | 0.11 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p021 | c03 | b | 1001011101111111 | 0.05 | 0.4045 | 0.11 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p022 | c03 | b | 1001011101111111 | 0.05 | 0.4747 | 0.11 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p023 | c03 | b | 1001011101111111 | 0.3 | 0.4058 | 0.11 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p024 | c03 | b | 1001011101111111 | 0.3 | 0.4754 | 0.11 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p025 | c04 | a | 0111100010000000 | 0.05 | 0.4454 | 0.11 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p026 | c04 | a | 0111100010000000 | 0.05 | 0.4974 | 0.11 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p027 | c04 | a | 0111100010000000 | 0.3 | 0.4454 | 0.11 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p028 | c04 | a | 0111100010000000 | 0.3 | 0.4974 | 0.11 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p029 | c04 | b | 1000011101111111 | 0.05 | 0.4454 | 0.11 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p030 | c04 | b | 1000011101111111 | 0.05 | 0.4974 | 0.11 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p031 | c04 | b | 1000011101111111 | 0.3 | 0.4454 | 0.11 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p032 | c04 | b | 1000011101111111 | 0.3 | 0.4974 | 0.11 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p033 | c05 | a | 0110100010000000 | 0.05 | 0.3752 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p034 | c05 | a | 0110100010000000 | 0.05 | 0.4585 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p035 | c05 | a | 0110100010000000 | 0.3 | 0.3784 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p036 | c05 | a | 0110100010000000 | 0.3 | 0.4602 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p037 | c05 | b | 1001011101111111 | 0.05 | 0.3752 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p038 | c05 | b | 1001011101111111 | 0.05 | 0.4585 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p039 | c05 | b | 1001011101111111 | 0.3 | 0.3784 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p040 | c05 | b | 1001011101111111 | 0.3 | 0.4602 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p041 | c06 | a | 0111100010000000 | 0.05 | 0.4302 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p042 | c06 | a | 0111100010000000 | 0.05 | 0.489 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p043 | c06 | a | 0111100010000000 | 0.3 | 0.4304 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p044 | c06 | a | 0111100010000000 | 0.3 | 0.4891 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p045 | c06 | b | 1000011101111111 | 0.05 | 0.4302 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p046 | c06 | b | 1000011101111111 | 0.05 | 0.489 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p047 | c06 | b | 1000011101111111 | 0.3 | 0.4304 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p048 | c06 | b | 1000011101111111 | 0.3 | 0.4891 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p049 | c07 | a | 0110100110000000 | 0.05 | 0.4388 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p050 | c07 | a | 0110100110000000 | 0.05 | 0.4938 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p051 | c07 | a | 0110100110000000 | 0.3 | 0.4389 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p052 | c07 | a | 0110100110000000 | 0.3 | 0.4938 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p053 | c07 | b | 1001011001111111 | 0.05 | 0.4388 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p054 | c07 | b | 1001011001111111 | 0.05 | 0.4938 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p055 | c07 | b | 1001011001111111 | 0.3 | 0.4389 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p056 | c07 | b | 1001011001111111 | 0.3 | 0.4938 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p057 | c08 | a | 0110100010000001 | 0.05 | 0.4398 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p058 | c08 | a | 0110100010000001 | 0.05 | 0.4944 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p059 | c08 | a | 0110100010000001 | 0.3 | 0.4399 | 0.12 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p060 | c08 | a | 0110100010000001 | 0.3 | 0.4944 | 0.12 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p061 | c08 | b | 1001011101111110 | 0.05 | 0.4398 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p062 | c08 | b | 1001011101111110 | 0.05 | 0.4944 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p063 | c08 | b | 1001011101111110 | 0.3 | 0.4399 | 0.12 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p064 | c08 | b | 1001011101111110 | 0.3 | 0.4944 | 0.12 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p065 | c09 | a | 0110100010000000 | 0.05 | 0.3169 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p066 | c09 | a | 0110100010000000 | 0.05 | 0.3874 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p067 | c09 | a | 0110100010000000 | 0.3 | 0.328 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p068 | c09 | a | 0110100010000000 | 0.3 | 0.4009 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p069 | c09 | b | 1001011101111111 | 0.05 | 0.3169 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p070 | c09 | b | 1001011101111111 | 0.05 | 0.3874 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p071 | c09 | b | 1001011101111111 | 0.3 | 0.328 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p072 | c09 | b | 1001011101111111 | 0.3 | 0.4009 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p073 | c10 | a | 0111100010000000 | 0.05 | 0.4092 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p074 | c10 | a | 0111100010000000 | 0.05 | 0.4773 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p075 | c10 | a | 0111100010000000 | 0.3 | 0.4098 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p076 | c10 | a | 0111100010000000 | 0.3 | 0.4776 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p077 | c10 | b | 1000011101111111 | 0.05 | 0.4092 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p078 | c10 | b | 1000011101111111 | 0.05 | 0.4773 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p079 | c10 | b | 1000011101111111 | 0.3 | 0.4098 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p080 | c10 | b | 1000011101111111 | 0.3 | 0.4776 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p081 | c11 | a | 0110100110000000 | 0.05 | 0.4237 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p082 | c11 | a | 0110100110000000 | 0.05 | 0.4854 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p083 | c11 | a | 0110100110000000 | 0.3 | 0.424 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p084 | c11 | a | 0110100110000000 | 0.3 | 0.4856 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p085 | c11 | b | 1001011001111111 | 0.05 | 0.4237 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p086 | c11 | b | 1001011001111111 | 0.05 | 0.4854 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p087 | c11 | b | 1001011001111111 | 0.3 | 0.424 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p088 | c11 | b | 1001011001111111 | 0.3 | 0.4856 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p089 | c12 | a | 0110100010000001 | 0.05 | 0.4256 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p090 | c12 | a | 0110100010000001 | 0.05 | 0.4864 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p091 | c12 | a | 0110100010000001 | 0.3 | 0.4258 | 0.13 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p092 | c12 | a | 0110100010000001 | 0.3 | 0.4866 | 0.13 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p093 | c12 | b | 1001011101111110 | 0.05 | 0.4256 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p094 | c12 | b | 1001011101111110 | 0.05 | 0.4864 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p095 | c12 | b | 1001011101111110 | 0.3 | 0.4258 | 0.13 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p096 | c12 | b | 1001011101111110 | 0.3 | 0.4866 | 0.13 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p097 | c13 | a | 0110101011000000 | 0.05 | 0.4395 | 0.14 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p098 | c13 | a | 0110101011000000 | 0.05 | 0.4942 | 0.14 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p099 | c13 | a | 0110101011000000 | 0.3 | 0.4395 | 0.14 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p100 | c13 | a | 0110101011000000 | 0.3 | 0.4942 | 0.14 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p101 | c13 | b | 1001010100111111 | 0.05 | 0.4395 | 0.14 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p102 | c13 | b | 1001010100111111 | 0.05 | 0.4942 | 0.14 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p103 | c13 | b | 1001010100111111 | 0.3 | 0.4395 | 0.14 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p104 | c13 | b | 1001010100111111 | 0.3 | 0.4942 | 0.14 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p105 | c14 | a | 0110100010000001 | 0.05 | 0.407 | 0.14 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p106 | c14 | a | 0110100010000001 | 0.05 | 0.4761 | 0.14 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p107 | c14 | a | 0110100010000001 | 0.3 | 0.4076 | 0.14 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p108 | c14 | a | 0110100010000001 | 0.3 | 0.4765 | 0.14 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p109 | c14 | b | 1001011101111110 | 0.05 | 0.407 | 0.14 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p110 | c14 | b | 1001011101111110 | 0.05 | 0.4761 | 0.14 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p111 | c14 | b | 1001011101111110 | 0.3 | 0.4076 | 0.14 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p112 | c14 | b | 1001011101111110 | 0.3 | 0.4765 | 0.14 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p113 | c15 | a | 0110101011000000 | 0.05 | 0.415 | 0.15 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p114 | c15 | a | 0110101011000000 | 0.05 | 0.4806 | 0.15 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p115 | c15 | a | 0110101011000000 | 0.3 | 0.4152 | 0.15 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p116 | c15 | a | 0110101011000000 | 0.3 | 0.4807 | 0.15 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p117 | c15 | b | 1001010100111111 | 0.05 | 0.415 | 0.15 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p118 | c15 | b | 1001010100111111 | 0.05 | 0.4806 | 0.15 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p119 | c15 | b | 1001010100111111 | 0.3 | 0.4152 | 0.15 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p120 | c15 | b | 1001010100111111 | 0.3 | 0.4807 | 0.15 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p121 | c16 | a | 0110101011000000 | 0.05 | 0.3694 | 0.16 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p122 | c16 | a | 0110101011000000 | 0.05 | 0.4515 | 0.16 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p123 | c16 | a | 0110101011000000 | 0.3 | 0.3702 | 0.16 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p124 | c16 | a | 0110101011000000 | 0.3 | 0.4525 | 0.16 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p125 | c16 | b | 1001010100111111 | 0.05 | 0.3694 | 0.16 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p126 | c16 | b | 1001010100111111 | 0.05 | 0.4515 | 0.16 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p127 | c16 | b | 1001010100111111 | 0.3 | 0.3702 | 0.16 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p128 | c16 | b | 1001010100111111 | 0.3 | 0.4525 | 0.16 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p129 | c17 | a | 0111111010000000 | 0.05 | 0.4225 | 0.17 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p130 | c17 | a | 0111111010000000 | 0.05 | 0.4847 | 0.17 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p131 | c17 | a | 0111111010000000 | 0.3 | 0.4226 | 0.17 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p132 | c17 | a | 0111111010000000 | 0.3 | 0.4848 | 0.17 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p133 | c17 | b | 1000000101111111 | 0.05 | 0.4225 | 0.17 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p134 | c17 | b | 1000000101111111 | 0.05 | 0.4847 | 0.17 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p135 | c17 | b | 1000000101111111 | 0.3 | 0.4226 | 0.17 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p136 | c17 | b | 1000000101111111 | 0.3 | 0.4848 | 0.17 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p137 | c18 | a | 0110101011000000 | 0.05 | 0.001 | 0.17 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p138 | c18 | a | 0110101011000000 | 0.05 | 0.2 | 0.17 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p139 | c18 | a | 0110101011000000 | 0.45 | 0.001 | 0.17 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p140 | c18 | a | 0110101011000000 | 0.45 | 0.2 | 0.17 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p141 | c18 | a | 0110101011000000 | 0.495 | 0.0005 | 0.17 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p142 | c18 | b | 1001010100111111 | 0.05 | 0.001 | 0.17 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p143 | c18 | b | 1001010100111111 | 0.05 | 0.2 | 0.17 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p144 | c18 | b | 1001010100111111 | 0.45 | 0.001 | 0.17 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p145 | c18 | b | 1001010100111111 | 0.45 | 0.2 | 0.17 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p146 | c18 | b | 1001010100111111 | 0.495 | 0.0005 | 0.17 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p147 | c19 | a | 0111101011000000 | 0.05 | 0.4225 | 0.17 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p148 | c19 | a | 0111101011000000 | 0.05 | 0.4847 | 0.17 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p149 | c19 | a | 0111101011000000 | 0.3 | 0.4226 | 0.17 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p150 | c19 | a | 0111101011000000 | 0.3 | 0.4848 | 0.17 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p151 | c19 | b | 1000010100111111 | 0.05 | 0.4225 | 0.17 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p152 | c19 | b | 1000010100111111 | 0.05 | 0.4847 | 0.17 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p153 | c19 | b | 1000010100111111 | 0.3 | 0.4226 | 0.17 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p154 | c19 | b | 1000010100111111 | 0.3 | 0.4848 | 0.17 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p155 | c20 | a | 0111111010000000 | 0.05 | 0.2683 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p156 | c20 | a | 0111111010000000 | 0.05 | 0.3279 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p157 | c20 | a | 0111111010000000 | 0.3 | 0.27 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p158 | c20 | a | 0111111010000000 | 0.3 | 0.33 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p159 | c20 | b | 1000000101111111 | 0.05 | 0.2683 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p160 | c20 | b | 1000000101111111 | 0.05 | 0.3279 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p161 | c20 | b | 1000000101111111 | 0.3 | 0.27 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p162 | c20 | b | 1000000101111111 | 0.3 | 0.33 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p163 | c21 | a | 0110101011000000 | 0.05 | 0.001 | 0.18 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p164 | c21 | a | 0110101011000000 | 0.05 | 0.2 | 0.18 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p165 | c21 | a | 0110101011000000 | 0.45 | 0.001 | 0.18 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p166 | c21 | a | 0110101011000000 | 0.45 | 0.2 | 0.18 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p167 | c21 | a | 0110101011000000 | 0.495 | 0.0005 | 0.18 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p168 | c21 | b | 1001010100111111 | 0.05 | 0.001 | 0.18 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p169 | c21 | b | 1001010100111111 | 0.05 | 0.2 | 0.18 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p170 | c21 | b | 1001010100111111 | 0.45 | 0.001 | 0.18 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p171 | c21 | b | 1001010100111111 | 0.45 | 0.2 | 0.18 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p172 | c21 | b | 1001010100111111 | 0.495 | 0.0005 | 0.18 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p173 | c22 | a | 0111101011000000 | 0.05 | 0.2683 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p174 | c22 | a | 0111101011000000 | 0.05 | 0.3279 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p175 | c22 | a | 0111101011000000 | 0.3 | 0.27 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p176 | c22 | a | 0111101011000000 | 0.3 | 0.33 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p177 | c22 | b | 1000010100111111 | 0.05 | 0.2683 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p178 | c22 | b | 1000010100111111 | 0.05 | 0.3279 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p179 | c22 | b | 1000010100111111 | 0.3 | 0.27 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p180 | c22 | b | 1000010100111111 | 0.3 | 0.33 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p181 | c23 | a | 0110101111000000 | 0.05 | 0.4325 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p182 | c23 | a | 0110101111000000 | 0.05 | 0.4903 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p183 | c23 | a | 0110101111000000 | 0.3 | 0.4325 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p184 | c23 | a | 0110101111000000 | 0.3 | 0.4903 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p185 | c23 | b | 1001010000111111 | 0.05 | 0.4325 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p186 | c23 | b | 1001010000111111 | 0.05 | 0.4903 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p187 | c23 | b | 1001010000111111 | 0.3 | 0.4325 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p188 | c23 | b | 1001010000111111 | 0.3 | 0.4903 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p189 | c24 | a | 0110100111100000 | 0.05 | 0.4325 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p190 | c24 | a | 0110100111100000 | 0.05 | 0.4903 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p191 | c24 | a | 0110100111100000 | 0.3 | 0.4325 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p192 | c24 | a | 0110100111100000 | 0.3 | 0.4903 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p193 | c24 | b | 1001011000011111 | 0.05 | 0.4325 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p194 | c24 | b | 1001011000011111 | 0.05 | 0.4903 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p195 | c24 | b | 1001011000011111 | 0.3 | 0.4325 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p196 | c24 | b | 1001011000011111 | 0.3 | 0.4903 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p197 | c25 | a | 0110101011000001 | 0.05 | 0.4418 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p198 | c25 | a | 0110101011000001 | 0.05 | 0.4954 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p199 | c25 | a | 0110101011000001 | 0.3 | 0.4418 | 0.18 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p200 | c25 | a | 0110101011000001 | 0.3 | 0.4954 | 0.18 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p201 | c25 | b | 1001010100111110 | 0.05 | 0.4418 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p202 | c25 | b | 1001010100111110 | 0.05 | 0.4954 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p203 | c25 | b | 1001010100111110 | 0.3 | 0.4418 | 0.18 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p204 | c25 | b | 1001010100111110 | 0.3 | 0.4954 | 0.18 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p205 | c26 | a | 0111111010000000 | 0.05 | 0.001 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p206 | c26 | a | 0111111010000000 | 0.05 | 0.2 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p207 | c26 | a | 0111111010000000 | 0.45 | 0.001 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p208 | c26 | a | 0111111010000000 | 0.45 | 0.2 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p209 | c26 | a | 0111111010000000 | 0.495 | 0.0005 | 0.19 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p210 | c26 | b | 1000000101111111 | 0.05 | 0.001 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p211 | c26 | b | 1000000101111111 | 0.05 | 0.2 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p212 | c26 | b | 1000000101111111 | 0.45 | 0.001 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p213 | c26 | b | 1000000101111111 | 0.45 | 0.2 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p214 | c26 | b | 1000000101111111 | 0.495 | 0.0005 | 0.19 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p215 | c27 | a | 0110101011000000 | 0.05 | 0.001 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p216 | c27 | a | 0110101011000000 | 0.05 | 0.2 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p217 | c27 | a | 0110101011000000 | 0.45 | 0.001 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p218 | c27 | a | 0110101011000000 | 0.45 | 0.2 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p219 | c27 | a | 0110101011000000 | 0.495 | 0.0005 | 0.19 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p220 | c27 | b | 1001010100111111 | 0.05 | 0.001 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p221 | c27 | b | 1001010100111111 | 0.05 | 0.2 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p222 | c27 | b | 1001010100111111 | 0.45 | 0.001 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p223 | c27 | b | 1001010100111111 | 0.45 | 0.2 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p224 | c27 | b | 1001010100111111 | 0.495 | 0.0005 | 0.19 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p225 | c28 | a | 0111101011000000 | 0.05 | 0.001 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p226 | c28 | a | 0111101011000000 | 0.05 | 0.2 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p227 | c28 | a | 0111101011000000 | 0.45 | 0.001 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p228 | c28 | a | 0111101011000000 | 0.45 | 0.2 | 0.19 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p229 | c28 | a | 0111101011000000 | 0.495 | 0.0005 | 0.19 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p230 | c28 | b | 1000010100111111 | 0.05 | 0.001 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p231 | c28 | b | 1000010100111111 | 0.05 | 0.2 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p232 | c28 | b | 1000010100111111 | 0.45 | 0.001 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p233 | c28 | b | 1000010100111111 | 0.45 | 0.2 | 0.19 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p234 | c28 | b | 1000010100111111 | 0.495 | 0.0005 | 0.19 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p235 | c29 | a | 0110101111000000 | 0.05 | 0.3785 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p236 | c29 | a | 0110101111000000 | 0.05 | 0.4603 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p237 | c29 | a | 0110101111000000 | 0.3 | 0.3787 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p238 | c29 | a | 0110101111000000 | 0.3 | 0.4604 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p239 | c29 | b | 1001010000111111 | 0.05 | 0.3785 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p240 | c29 | b | 1001010000111111 | 0.05 | 0.4603 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p241 | c29 | b | 1001010000111111 | 0.3 | 0.3787 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p242 | c29 | b | 1001010000111111 | 0.3 | 0.4604 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p243 | c30 | a | 0110100111100000 | 0.05 | 0.3785 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p244 | c30 | a | 0110100111100000 | 0.05 | 0.4603 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p245 | c30 | a | 0110100111100000 | 0.3 | 0.3787 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p246 | c30 | a | 0110100111100000 | 0.3 | 0.4604 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p247 | c30 | b | 1001011000011111 | 0.05 | 0.3785 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p248 | c30 | b | 1001011000011111 | 0.05 | 0.4603 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p249 | c30 | b | 1001011000011111 | 0.3 | 0.3787 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p250 | c30 | b | 1001011000011111 | 0.3 | 0.4604 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p251 | c31 | a | 0110100110011000 | 0.05 | 0.4478 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p252 | c31 | a | 0110100110011000 | 0.05 | 0.4988 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p253 | c31 | a | 0110100110011000 | 0.3 | 0.4478 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p254 | c31 | a | 0110100110011000 | 0.3 | 0.4988 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p255 | c31 | b | 1001011001100111 | 0.05 | 0.4478 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p256 | c31 | b | 1001011001100111 | 0.05 | 0.4988 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p257 | c31 | b | 1001011001100111 | 0.3 | 0.4478 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p258 | c31 | b | 1001011001100111 | 0.3 | 0.4988 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p259 | c32 | a | 0110101011000001 | 0.05 | 0.4058 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p260 | c32 | a | 0110101011000001 | 0.05 | 0.4755 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p261 | c32 | a | 0110101011000001 | 0.3 | 0.4059 | 0.19 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p262 | c32 | a | 0110101011000001 | 0.3 | 0.4755 | 0.19 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p263 | c32 | b | 1001010100111110 | 0.05 | 0.4058 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p264 | c32 | b | 1001010100111110 | 0.05 | 0.4755 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p265 | c32 | b | 1001010100111110 | 0.3 | 0.4059 | 0.19 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p266 | c32 | b | 1001010100111110 | 0.3 | 0.4755 | 0.19 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p267 | c33 | a | 0110101111000000 | 0.05 | 0.001 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p268 | c33 | a | 0110101111000000 | 0.05 | 0.2 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p269 | c33 | a | 0110101111000000 | 0.45 | 0.001 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p270 | c33 | a | 0110101111000000 | 0.45 | 0.2 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p271 | c33 | a | 0110101111000000 | 0.495 | 0.0005 | 0.2 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p272 | c33 | b | 1001010000111111 | 0.05 | 0.001 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p273 | c33 | b | 1001010000111111 | 0.05 | 0.2 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p274 | c33 | b | 1001010000111111 | 0.45 | 0.001 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p275 | c33 | b | 1001010000111111 | 0.45 | 0.2 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p276 | c33 | b | 1001010000111111 | 0.495 | 0.0005 | 0.2 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p277 | c34 | a | 0110111011100000 | 0.05 | 0.001 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p278 | c34 | a | 0110111011100000 | 0.05 | 0.2 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p279 | c34 | a | 0110111011100000 | 0.45 | 0.001 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p280 | c34 | a | 0110111011100000 | 0.45 | 0.2 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p281 | c34 | b | 1001000100011111 | 0.05 | 0.001 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p282 | c34 | b | 1001000100011111 | 0.05 | 0.2 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p283 | c34 | b | 1001000100011111 | 0.45 | 0.001 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p284 | c34 | b | 1001000100011111 | 0.45 | 0.2 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p285 | c35 | a | 0110100111100000 | 0.05 | 0.001 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p286 | c35 | a | 0110100111100000 | 0.05 | 0.2 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p287 | c35 | a | 0110100111100000 | 0.45 | 0.001 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p288 | c35 | a | 0110100111100000 | 0.45 | 0.2 | 0.2 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p289 | c35 | a | 0110100111100000 | 0.495 | 0.0005 | 0.2 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p290 | c35 | b | 1001011000011111 | 0.05 | 0.001 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p291 | c35 | b | 1001011000011111 | 0.05 | 0.2 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p292 | c35 | b | 1001011000011111 | 0.45 | 0.001 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p293 | c35 | b | 1001011000011111 | 0.45 | 0.2 | 0.2 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p294 | c35 | b | 1001011000011111 | 0.495 | 0.0005 | 0.2 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p295 | c36 | a | 0110100110011000 | 0.05 | 0.4244 | 0.2 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p296 | c36 | a | 0110100110011000 | 0.05 | 0.4858 | 0.2 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p297 | c36 | a | 0110100110011000 | 0.3 | 0.4244 | 0.2 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p298 | c36 | a | 0110100110011000 | 0.3 | 0.4858 | 0.2 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p299 | c36 | b | 1001011001100111 | 0.05 | 0.4244 | 0.2 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p300 | c36 | b | 1001011001100111 | 0.05 | 0.4858 | 0.2 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p301 | c36 | b | 1001011001100111 | 0.3 | 0.4244 | 0.2 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p302 | c36 | b | 1001011001100111 | 0.3 | 0.4858 | 0.2 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p303 | c37 | a | 0110101011000001 | 0.05 | 0.2643 | 0.2 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p304 | c37 | a | 0110101011000001 | 0.05 | 0.3231 | 0.2 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p305 | c37 | a | 0110101011000001 | 0.3 | 0.2662 | 0.2 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p306 | c37 | a | 0110101011000001 | 0.3 | 0.3253 | 0.2 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p307 | c37 | b | 1001010100111110 | 0.05 | 0.2643 | 0.2 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p308 | c37 | b | 1001010100111110 | 0.05 | 0.3231 | 0.2 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p309 | c37 | b | 1001010100111110 | 0.3 | 0.2662 | 0.2 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p310 | c37 | b | 1001010100111110 | 0.3 | 0.3253 | 0.2 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p311 | c38 | a | 0110111011100000 | 0.05 | 0.001 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p312 | c38 | a | 0110111011100000 | 0.05 | 0.2 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p313 | c38 | a | 0110111011100000 | 0.45 | 0.001 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p314 | c38 | a | 0110111011100000 | 0.45 | 0.2 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p315 | c38 | b | 1001000100011111 | 0.05 | 0.001 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p316 | c38 | b | 1001000100011111 | 0.05 | 0.2 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p317 | c38 | b | 1001000100011111 | 0.45 | 0.001 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p318 | c38 | b | 1001000100011111 | 0.45 | 0.2 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p319 | c39 | a | 0110100110011000 | 0.05 | 0.3827 | 0.21 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p320 | c39 | a | 0110100110011000 | 0.05 | 0.4626 | 0.21 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p321 | c39 | a | 0110100110011000 | 0.3 | 0.3828 | 0.21 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p322 | c39 | a | 0110100110011000 | 0.3 | 0.4627 | 0.21 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p323 | c39 | b | 1001011001100111 | 0.05 | 0.3827 | 0.21 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p324 | c39 | b | 1001011001100111 | 0.05 | 0.4626 | 0.21 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p325 | c39 | b | 1001011001100111 | 0.3 | 0.3828 | 0.21 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p326 | c39 | b | 1001011001100111 | 0.3 | 0.4627 | 0.21 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p327 | c40 | a | 0110101011000001 | 0.05 | 0.001 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p328 | c40 | a | 0110101011000001 | 0.05 | 0.2 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p329 | c40 | a | 0110101011000001 | 0.45 | 0.001 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p330 | c40 | a | 0110101011000001 | 0.45 | 0.2 | 0.21 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p331 | c40 | a | 0110101011000001 | 0.495 | 0.0005 | 0.21 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p332 | c40 | b | 1001010100111110 | 0.05 | 0.001 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p333 | c40 | b | 1001010100111110 | 0.05 | 0.2 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p334 | c40 | b | 1001010100111110 | 0.45 | 0.001 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p335 | c40 | b | 1001010100111110 | 0.45 | 0.2 | 0.21 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p336 | c40 | b | 1001010100111110 | 0.495 | 0.0005 | 0.21 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p337 | c41 | a | 0110111011100000 | 0.05 | 0.001 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p338 | c41 | a | 0110111011100000 | 0.05 | 0.2 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p339 | c41 | a | 0110111011100000 | 0.45 | 0.001 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p340 | c41 | a | 0110111011100000 | 0.45 | 0.2 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p341 | c41 | b | 1001000100011111 | 0.05 | 0.001 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p342 | c41 | b | 1001000100011111 | 0.05 | 0.2 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p343 | c41 | b | 1001000100011111 | 0.45 | 0.001 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p344 | c41 | b | 1001000100011111 | 0.45 | 0.2 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p345 | c42 | a | 0110100110011000 | 0.05 | 0.001 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p346 | c42 | a | 0110100110011000 | 0.05 | 0.2 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p347 | c42 | a | 0110100110011000 | 0.45 | 0.001 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p348 | c42 | a | 0110100110011000 | 0.45 | 0.2 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p349 | c42 | a | 0110100110011000 | 0.495 | 0.0005 | 0.22 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p350 | c42 | b | 1001011001100111 | 0.05 | 0.001 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p351 | c42 | b | 1001011001100111 | 0.05 | 0.2 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p352 | c42 | b | 1001011001100111 | 0.45 | 0.001 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p353 | c42 | b | 1001011001100111 | 0.45 | 0.2 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p354 | c42 | b | 1001011001100111 | 0.495 | 0.0005 | 0.22 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p355 | c43 | a | 1001000100010111 | 0.05 | 0.001 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p356 | c43 | a | 1001000100010111 | 0.05 | 0.2 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p357 | c43 | a | 1001000100010111 | 0.45 | 0.001 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p358 | c43 | a | 1001000100010111 | 0.45 | 0.2 | 0.22 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p359 | c43 | b | 0110111011101000 | 0.05 | 0.001 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p360 | c43 | b | 0110111011101000 | 0.05 | 0.2 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p361 | c43 | b | 0110111011101000 | 0.45 | 0.001 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p362 | c43 | b | 0110111011101000 | 0.45 | 0.2 | 0.22 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p363 | c44 | a | 0110111011100000 | 0.05 | 0.001 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p364 | c44 | a | 0110111011100000 | 0.05 | 0.2 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p365 | c44 | a | 0110111011100000 | 0.45 | 0.001 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p366 | c44 | a | 0110111011100000 | 0.45 | 0.2 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p367 | c44 | b | 1001000100011111 | 0.05 | 0.001 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p368 | c44 | b | 1001000100011111 | 0.05 | 0.2 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p369 | c44 | b | 1001000100011111 | 0.45 | 0.001 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p370 | c44 | b | 1001000100011111 | 0.45 | 0.2 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p371 | c45 | a | 0110100110011000 | 0.05 | 0.001 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p372 | c45 | a | 0110100110011000 | 0.05 | 0.2 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p373 | c45 | a | 0110100110011000 | 0.45 | 0.001 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p374 | c45 | a | 0110100110011000 | 0.45 | 0.2 | 0.23 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p375 | c45 | a | 0110100110011000 | 0.495 | 0.0005 | 0.23 | U-corner | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p376 | c45 | b | 1001011001100111 | 0.05 | 0.001 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p377 | c45 | b | 1001011001100111 | 0.05 | 0.2 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p378 | c45 | b | 1001011001100111 | 0.45 | 0.001 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p379 | c45 | b | 1001011001100111 | 0.45 | 0.2 | 0.23 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p380 | c45 | b | 1001011001100111 | 0.495 | 0.0005 | 0.23 | U-corner | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p381 | c46 | a | 0110111011100000 | 0.05 | 0.001 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p382 | c46 | a | 0110111011100000 | 0.05 | 0.2 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p383 | c46 | a | 0110111011100000 | 0.45 | 0.001 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p384 | c46 | a | 0110111011100000 | 0.45 | 0.2 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p385 | c46 | b | 1001000100011111 | 0.05 | 0.001 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p386 | c46 | b | 1001000100011111 | 0.05 | 0.2 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p387 | c46 | b | 1001000100011111 | 0.45 | 0.001 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p388 | c46 | b | 1001000100011111 | 0.45 | 0.2 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p389 | c47 | a | 1000001101010101 | 0.05 | 0.001 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p390 | c47 | a | 1000001101010101 | 0.05 | 0.2 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p391 | c47 | a | 1000001101010101 | 0.45 | 0.001 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p392 | c47 | a | 1000001101010101 | 0.45 | 0.2 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p393 | c47 | b | 0111110010101010 | 0.05 | 0.001 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p394 | c47 | b | 0111110010101010 | 0.05 | 0.2 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p395 | c47 | b | 0111110010101010 | 0.45 | 0.001 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p396 | c47 | b | 0111110010101010 | 0.45 | 0.2 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p397 | c48 | a | 1000001100110101 | 0.05 | 0.001 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p398 | c48 | a | 1000001100110101 | 0.05 | 0.2 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p399 | c48 | a | 1000001100110101 | 0.45 | 0.001 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p400 | c48 | a | 1000001100110101 | 0.45 | 0.2 | 0.24 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p401 | c48 | b | 0111110011001010 | 0.05 | 0.001 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p402 | c48 | b | 0111110011001010 | 0.05 | 0.2 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p403 | c48 | b | 0111110011001010 | 0.45 | 0.001 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p404 | c48 | b | 0111110011001010 | 0.45 | 0.2 | 0.24 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p405 | c49 | a | 0110111011100000 | 0.05 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 02 03 12 13 | no | no |
| p406 | c49 | a | 0110111011100000 | 0.05 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 02 03 12 13 | no | no |
| p407 | c49 | a | 0110111011100000 | 0.45 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 02 03 12 13 | no | no |
| p408 | c49 | a | 0110111011100000 | 0.45 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 02 03 12 13 | no | no |
| p409 | c49 | b | 1001000100011111 | 0.05 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 02 03 12 13 | no | no |
| p410 | c49 | b | 1001000100011111 | 0.05 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 02 03 12 13 | no | no |
| p411 | c49 | b | 1001000100011111 | 0.45 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 02 03 12 13 | no | no |
| p412 | c49 | b | 1001000100011111 | 0.45 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 02 03 12 13 | no | no |
| p413 | c50 | a | 1000001101010110 | 0.05 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p414 | c50 | a | 1000001101010110 | 0.05 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p415 | c50 | a | 1000001101010110 | 0.45 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p416 | c50 | a | 1000001101010110 | 0.45 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p417 | c50 | b | 0111110010101001 | 0.05 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p418 | c50 | b | 0111110010101001 | 0.05 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p419 | c50 | b | 0111110010101001 | 0.45 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p420 | c50 | b | 0111110010101001 | 0.45 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p421 | c51 | a | 1000001101010101 | 0.05 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p422 | c51 | a | 1000001101010101 | 0.05 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p423 | c51 | a | 1000001101010101 | 0.45 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p424 | c51 | a | 1000001101010101 | 0.45 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p425 | c51 | b | 0111110010101010 | 0.05 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p426 | c51 | b | 0111110010101010 | 0.05 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p427 | c51 | b | 0111110010101010 | 0.45 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p428 | c51 | b | 0111110010101010 | 0.45 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p429 | c52 | a | 1000001100110101 | 0.05 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p430 | c52 | a | 1000001100110101 | 0.05 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p431 | c52 | a | 1000001100110101 | 0.45 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p432 | c52 | a | 1000001100110101 | 0.45 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p433 | c52 | b | 0111110011001010 | 0.05 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p434 | c52 | b | 0111110011001010 | 0.05 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p435 | c52 | b | 0111110011001010 | 0.45 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p436 | c52 | b | 0111110011001010 | 0.45 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p437 | c53 | a | 1000000100010111 | 0.05 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p438 | c53 | a | 1000000100010111 | 0.05 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p439 | c53 | a | 1000000100010111 | 0.45 | 0.001 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p440 | c53 | a | 1000000100010111 | 0.45 | 0.2 | 0.25 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p441 | c53 | b | 0111111011101000 | 0.05 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p442 | c53 | b | 0111111011101000 | 0.05 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p443 | c53 | b | 0111111011101000 | 0.45 | 0.001 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p444 | c53 | b | 0111111011101000 | 0.45 | 0.2 | 0.25 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p445 | c54 | a | 1000001101010110 | 0.05 | 0.001 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p446 | c54 | a | 1000001101010110 | 0.05 | 0.2 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p447 | c54 | a | 1000001101010110 | 0.45 | 0.001 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p448 | c54 | a | 1000001101010110 | 0.45 | 0.2 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p449 | c54 | b | 0111110010101001 | 0.05 | 0.001 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p450 | c54 | b | 0111110010101001 | 0.05 | 0.2 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p451 | c54 | b | 0111110010101001 | 0.45 | 0.001 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p452 | c54 | b | 0111110010101001 | 0.45 | 0.2 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p453 | c55 | a | 1000000100010111 | 0.05 | 0.001 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p454 | c55 | a | 1000000100010111 | 0.05 | 0.2 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p455 | c55 | a | 1000000100010111 | 0.45 | 0.001 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p456 | c55 | a | 1000000100010111 | 0.45 | 0.2 | 0.26 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p457 | c55 | b | 0111111011101000 | 0.05 | 0.001 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p458 | c55 | b | 0111111011101000 | 0.05 | 0.2 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p459 | c55 | b | 0111111011101000 | 0.45 | 0.001 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p460 | c55 | b | 0111111011101000 | 0.45 | 0.2 | 0.26 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p461 | c56 | a | 1000001101011001 | 0.05 | 0.001 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p462 | c56 | a | 1000001101011001 | 0.05 | 0.2 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p463 | c56 | a | 1000001101011001 | 0.45 | 0.001 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p464 | c56 | a | 1000001101011001 | 0.45 | 0.2 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p465 | c56 | b | 0111110010100110 | 0.05 | 0.001 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p466 | c56 | b | 0111110010100110 | 0.05 | 0.2 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p467 | c56 | b | 0111110010100110 | 0.45 | 0.001 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p468 | c56 | b | 0111110010100110 | 0.45 | 0.2 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p469 | c57 | a | 1000000100010111 | 0.05 | 0.001 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p470 | c57 | a | 1000000100010111 | 0.05 | 0.2 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p471 | c57 | a | 1000000100010111 | 0.45 | 0.001 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p472 | c57 | a | 1000000100010111 | 0.45 | 0.2 | 0.27 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p473 | c57 | b | 0111111011101000 | 0.05 | 0.001 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p474 | c57 | b | 0111111011101000 | 0.05 | 0.2 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p475 | c57 | b | 0111111011101000 | 0.45 | 0.001 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p476 | c57 | b | 0111111011101000 | 0.45 | 0.2 | 0.27 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p477 | c58 | a | 1000001101011001 | 0.05 | 0.001 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p478 | c58 | a | 1000001101011001 | 0.05 | 0.2 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p479 | c58 | a | 1000001101011001 | 0.45 | 0.001 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p480 | c58 | a | 1000001101011001 | 0.45 | 0.2 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p481 | c58 | b | 0111110010100110 | 0.05 | 0.001 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p482 | c58 | b | 0111110010100110 | 0.05 | 0.2 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p483 | c58 | b | 0111110010100110 | 0.45 | 0.001 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p484 | c58 | b | 0111110010100110 | 0.45 | 0.2 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p485 | c59 | a | 1000000100010111 | 0.05 | 0.001 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p486 | c59 | a | 1000000100010111 | 0.05 | 0.2 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p487 | c59 | a | 1000000100010111 | 0.45 | 0.001 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p488 | c59 | a | 1000000100010111 | 0.45 | 0.2 | 0.28 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p489 | c59 | b | 0111111011101000 | 0.05 | 0.001 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p490 | c59 | b | 0111111011101000 | 0.05 | 0.2 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p491 | c59 | b | 0111111011101000 | 0.45 | 0.001 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p492 | c59 | b | 0111111011101000 | 0.45 | 0.2 | 0.28 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p493 | c60 | a | 1000001101011001 | 0.05 | 0.001 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p494 | c60 | a | 1000001101011001 | 0.05 | 0.2 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p495 | c60 | a | 1000001101011001 | 0.45 | 0.001 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p496 | c60 | a | 1000001101011001 | 0.45 | 0.2 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p497 | c60 | b | 0111110010100110 | 0.05 | 0.001 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p498 | c60 | b | 0111110010100110 | 0.05 | 0.2 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p499 | c60 | b | 0111110010100110 | 0.45 | 0.001 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p500 | c60 | b | 0111110010100110 | 0.45 | 0.2 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p501 | c61 | a | 1000000100010111 | 0.05 | 0.001 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p502 | c61 | a | 1000000100010111 | 0.05 | 0.2 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p503 | c61 | a | 1000000100010111 | 0.45 | 0.001 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p504 | c61 | a | 1000000100010111 | 0.45 | 0.2 | 0.29 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p505 | c61 | b | 0111111011101000 | 0.05 | 0.001 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p506 | c61 | b | 0111111011101000 | 0.05 | 0.2 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p507 | c61 | b | 0111111011101000 | 0.45 | 0.001 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p508 | c61 | b | 0111111011101000 | 0.45 | 0.2 | 0.29 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p509 | c62 | a | 1000001101011001 | 0.05 | 0.001 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p510 | c62 | a | 1000001101011001 | 0.05 | 0.2 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p511 | c62 | a | 1000001101011001 | 0.45 | 0.001 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p512 | c62 | a | 1000001101011001 | 0.45 | 0.2 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p513 | c62 | b | 0111110010100110 | 0.05 | 0.001 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p514 | c62 | b | 0111110010100110 | 0.05 | 0.2 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p515 | c62 | b | 0111110010100110 | 0.45 | 0.001 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p516 | c62 | b | 0111110010100110 | 0.45 | 0.2 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p517 | c63 | a | 1000000100010101 | 0.05 | 0.001 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p518 | c63 | a | 1000000100010101 | 0.05 | 0.2 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p519 | c63 | a | 1000000100010101 | 0.45 | 0.001 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p520 | c63 | a | 1000000100010101 | 0.45 | 0.2 | 0.3 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p521 | c63 | b | 0111111011101010 | 0.05 | 0.001 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p522 | c63 | b | 0111111011101010 | 0.05 | 0.2 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p523 | c63 | b | 0111111011101010 | 0.45 | 0.001 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p524 | c63 | b | 0111111011101010 | 0.45 | 0.2 | 0.3 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p525 | c64 | a | 1000000100010110 | 0.05 | 0.001 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p526 | c64 | a | 1000000100010110 | 0.05 | 0.2 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p527 | c64 | a | 1000000100010110 | 0.45 | 0.001 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p528 | c64 | a | 1000000100010110 | 0.45 | 0.2 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p529 | c64 | b | 0111111011101001 | 0.05 | 0.001 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p530 | c64 | b | 0111111011101001 | 0.05 | 0.2 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p531 | c64 | b | 0111111011101001 | 0.45 | 0.001 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p532 | c64 | b | 0111111011101001 | 0.45 | 0.2 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p533 | c65 | a | 1000000100010101 | 0.05 | 0.001 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p534 | c65 | a | 1000000100010101 | 0.05 | 0.2 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p535 | c65 | a | 1000000100010101 | 0.45 | 0.001 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p536 | c65 | a | 1000000100010101 | 0.45 | 0.2 | 0.31 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p537 | c65 | b | 0111111011101010 | 0.05 | 0.001 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p538 | c65 | b | 0111111011101010 | 0.05 | 0.2 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p539 | c65 | b | 0111111011101010 | 0.45 | 0.001 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p540 | c65 | b | 0111111011101010 | 0.45 | 0.2 | 0.31 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p541 | c66 | a | 0001111011100000 | 0.05 | 0.4491 | 0.32 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p542 | c66 | a | 0001111011100000 | 0.05 | 0.4995 | 0.32 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p543 | c66 | a | 0001111011100000 | 0.3 | 0.4491 | 0.32 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p544 | c66 | a | 0001111011100000 | 0.3 | 0.4995 | 0.32 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p545 | c66 | b | 1110000100011111 | 0.05 | 0.4491 | 0.32 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p546 | c66 | b | 1110000100011111 | 0.05 | 0.4995 | 0.32 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p547 | c66 | b | 1110000100011111 | 0.3 | 0.4491 | 0.32 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p548 | c66 | b | 1110000100011111 | 0.3 | 0.4995 | 0.32 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p549 | c67 | a | 1000000100010110 | 0.05 | 0.001 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p550 | c67 | a | 1000000100010110 | 0.05 | 0.2 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p551 | c67 | a | 1000000100010110 | 0.45 | 0.001 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p552 | c67 | a | 1000000100010110 | 0.45 | 0.2 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p553 | c67 | b | 0111111011101001 | 0.05 | 0.001 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p554 | c67 | b | 0111111011101001 | 0.05 | 0.2 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p555 | c67 | b | 0111111011101001 | 0.45 | 0.001 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p556 | c67 | b | 0111111011101001 | 0.45 | 0.2 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p557 | c68 | a | 1000000100010101 | 0.05 | 0.001 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p558 | c68 | a | 1000000100010101 | 0.05 | 0.2 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p559 | c68 | a | 1000000100010101 | 0.45 | 0.001 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p560 | c68 | a | 1000000100010101 | 0.45 | 0.2 | 0.32 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p561 | c68 | b | 0111111011101010 | 0.05 | 0.001 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p562 | c68 | b | 0111111011101010 | 0.05 | 0.2 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p563 | c68 | b | 0111111011101010 | 0.45 | 0.001 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p564 | c68 | b | 0111111011101010 | 0.45 | 0.2 | 0.32 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p565 | c69 | a | 0001111011100000 | 0.05 | 0.4387 | 0.33 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p566 | c69 | a | 0001111011100000 | 0.05 | 0.4937 | 0.33 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p567 | c69 | a | 0001111011100000 | 0.3 | 0.4387 | 0.33 | R-in | 0 | 0 | 0 | yes | 0123 | yes | yes |
| p568 | c69 | a | 0001111011100000 | 0.3 | 0.4937 | 0.33 | R-out | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p569 | c69 | b | 1110000100011111 | 0.05 | 0.4387 | 0.33 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p570 | c69 | b | 1110000100011111 | 0.05 | 0.4937 | 0.33 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p571 | c69 | b | 1110000100011111 | 0.3 | 0.4387 | 0.33 | R-in | 1 | 1 | 1 | yes | 0123 | yes | yes |
| p572 | c69 | b | 1110000100011111 | 0.3 | 0.4937 | 0.33 | R-out | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p573 | c70 | a | 1000000100010110 | 0.05 | 0.001 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p574 | c70 | a | 1000000100010110 | 0.05 | 0.2 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p575 | c70 | a | 1000000100010110 | 0.45 | 0.001 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p576 | c70 | a | 1000000100010110 | 0.45 | 0.2 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p577 | c70 | b | 0111111011101001 | 0.05 | 0.001 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p578 | c70 | b | 0111111011101001 | 0.05 | 0.2 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p579 | c70 | b | 0111111011101001 | 0.45 | 0.001 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p580 | c70 | b | 0111111011101001 | 0.45 | 0.2 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p581 | c71 | a | 1000000100011001 | 0.05 | 0.001 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p582 | c71 | a | 1000000100011001 | 0.05 | 0.2 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p583 | c71 | a | 1000000100011001 | 0.45 | 0.001 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p584 | c71 | a | 1000000100011001 | 0.45 | 0.2 | 0.33 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p585 | c71 | b | 0111111011100110 | 0.05 | 0.001 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p586 | c71 | b | 0111111011100110 | 0.05 | 0.2 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p587 | c71 | b | 0111111011100110 | 0.45 | 0.001 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p588 | c71 | b | 0111111011100110 | 0.45 | 0.2 | 0.33 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p589 | c72 | a | 1000000100010110 | 0.05 | 0.001 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p590 | c72 | a | 1000000100010110 | 0.05 | 0.2 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p591 | c72 | a | 1000000100010110 | 0.45 | 0.001 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p592 | c72 | a | 1000000100010110 | 0.45 | 0.2 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p593 | c72 | b | 0111111011101001 | 0.05 | 0.001 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p594 | c72 | b | 0111111011101001 | 0.05 | 0.2 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p595 | c72 | b | 0111111011101001 | 0.45 | 0.001 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p596 | c72 | b | 0111111011101001 | 0.45 | 0.2 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p597 | c73 | a | 1000000100011001 | 0.05 | 0.001 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p598 | c73 | a | 1000000100011001 | 0.05 | 0.2 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p599 | c73 | a | 1000000100011001 | 0.45 | 0.001 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p600 | c73 | a | 1000000100011001 | 0.45 | 0.2 | 0.34 | U | 1 | 0 | 0 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p601 | c73 | b | 0111111011100110 | 0.05 | 0.001 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p602 | c73 | b | 0111111011100110 | 0.05 | 0.2 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p603 | c73 | b | 0111111011100110 | 0.45 | 0.001 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
| p604 | c73 | b | 0111111011100110 | 0.45 | 0.2 | 0.34 | U | 0 | 1 | 1 | no | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | no | no |
