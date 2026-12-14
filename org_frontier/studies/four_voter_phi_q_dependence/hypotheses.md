# four_voter_phi_q_dependence — pre-registered hypotheses

Written and committed before any PyPhi evaluation of the points of this study. No PyPhi number of this study exists anywhere.
**What I ran before registering (exact arithmetic and formula code only, no PyPhi):** the exact windows of #1549 re-derived, the closed form of #1543/#1545 for σ, the gains G_K, the choice of q values, brackets and inner points, and the formula's predicted crossings. The bracket end points of the cells at q = 0.05, 0.2, 0.35 and 0.475 differ from #1556's q (0.9 q*(p, a + δ), about 0.45 to 0.49), but they use the same table, p = 0.05, bracket (a ∓ δ, δ = a tenth of the reachable width) and the same η as #1556's orientation-a, p = 0.05 end points, so #1556 already gives PyPhi signs at one q per window (Φ > 0 at the low end, Φ < 0 at the high end, for 0.9 q*). #1556's q are 0.9 q*(p, a + δ), about 0.444 to 0.449, none of the q used here, so every point of this study is a new (q, η) point except that the table, p and bracket ends are shared. `study.py` is not pushed until after this file.

## Question

#1556 found, at one q per window, that the all-cuts minimum Φ changes sign at the window's left edge a (the root of τ0 = f). **Does that depend on q?** In particular: for small q, for q up to q* (the largest q at which the hub's own next reading σ is still 0), and for q just above q*, where σ is 1.

## Method

- Windows: w01, w05 and w21 of #1549 (the smallest left edge, a middle one, and the one that ends at exactly 1/3), orientation a, p = 0.05, state 0 0 0 0 0, `bracket` low = a − δ, high = a + δ (as #1556). 3 windows × 6 q values = 18 cells.
- q values per window: 0.05, 0.2, 0.35, 0.475 (σ = 0 across the bracket) and two q at which σ flips from 0 to 1 inside the bracket: q = q*(p, a + δ/4) and q = q*(p, a + 3δ/4), rounded to 6 decimals (q* = qstar(cstar(τ0, p, η)), the largest q at which σ = 0 at that η). At η = a itself q* = ½, and q* falls as η rises, so σ can only flip inside a bracket for q within about 0.0063 of ½ (0.4937 to 0.5; the q are in the table). "Reachable" here means q < ½; q* is at least 0.4937 at the high end of every bracket, so q = 0.475 is below q* throughout.
- Formula prediction (no PyPhi): "Φ is negative iff some voter set K has a gain G_K = s (T_K(0) − T(0)) above 1e-9", with s = +1 when the formula's σ is 1 and −1 otherwise (this is #1549's observation at 452 points, #1556's at 144 more; #1540 found tables where it fails). The predicted crossing is the 40-step bisection of that predicate on the bracket; the table gives it with the predicted classes at both ends.
- Exact PyPhi (state 0 0 0 0 0, all-cuts minimum Φ = Φ of the partition with the smallest Φ/E among new_big_phi.sia plus every SET_UNI/BI partition through evaluate_partition, ties to the larger Φ; pin b78d0e342, `/workspace/obgs-venv/bin/python`, 2 workers, cached): at both ends and 14 bisection steps on "min Φ < 0" (exactly 0 counts as not negative); the crossing is the middle of the final bracket (width below about 1e-6). In the 6 flip cells (σ = 1 at the high end) also 9 inner points at k/10 of the bracket, to see the sign pattern across the σ flip.
- A class is negative when φ_e(K, ∅) < −1e-9; "Φ negative" means min Φ < −1e-9. sia is reported next to the all-cuts minimum at every point (not studied).
- **Disclosure:** `graphillion` is a one-file stub in that environment; system Φ does not use it.

## Registered predictions (formula code, no PyPhi)

- reachable windows of #1549 re-derived exactly: 12; windows used here: w01 w05 w21 with left edges (roots of tau0 = f) 0.0803566 0.1339746 0.3190795; every left edge is a tau0 = f root: True
- cells 18 (3 windows x 6 q values, p = 0.05, orientation a), 14 bisection steps each, plus 54 inner points in the flip cells; predicted sign change at 18 cells, none at 0
- At every cell the predicted crossing is the left edge a (within 2.1e-9, the formula's 1e-9 gain threshold), whatever q is: at the low end σ is 0 and no class is negative; just right of a the all-four gain makes {0 1 2 3} negative; at the flip cells σ then turns 1 and the negative classes become the 14 sets other than {0 1 2 3}, so min Φ stays negative across the flip.

## Hypotheses

- **H1.** The study code reproduces the tables below (18 cell rows, 54 inner rows) and re-derives the 12 reachable windows.
- **H2.** At all 36 end points (low and high of the 18 cells) the sign of min Φ, the negative classes, and the effect-state σ equal the formula's.
- **H3.** For the 12 cells with q = 0.05, 0.2, 0.35, 0.475 the crossing is within 2e-6 of the left edge a (12 of 12), so it does not depend on q while σ = 0.
- **H4.** For all 18 cells (including the flip cells) the crossing is within 2e-6 of the formula's predicted crossing, which is a (18 of 18), so it also does not move when q is large enough for σ to flip inside the bracket.
- **H5.** At all 54 inner points of the flip cells min Φ < −1e-9 exactly when the formula lists a negative class, the negative classes equal the formula's list and PyPhi's effect-state σ equals the formula's (54 of 54): Φ stays negative across the σ flip and only the class list changes.
- **H6.** The sign of sia's Φ (negative or not, 0 counts as not negative) equals the sign of the all-cuts minimum at every point evaluated.
- **Reported, not predicted:** sia against the all-cuts minimum (equal, above, below) at every point; the number of points; the largest offsets from a and from the predicted crossing.

I am least sure of H5 and H4 at the flip cells: #1540 found tables where Φ > 0 although a voter set pushes toward σ, and at σ = 1 the negative classes are the 14 other sets, which this study has not seen at a crossing before.

## Limits fixed in advance

- Four voters, three windows, p = 0.05, orientation a, state 0 0 0 0 0. p = 0.3 and orientation b gave the same crossing in #1556 and are not repeated.
- The flip q lie within 0.0063 of ½ (the largest is w21's 0.499622, ½ − 0.000378): "just past the flip" means q that close to ½.
- The crossing is located to about 1e-6 (14 steps), not to machine precision; "does not depend on q" means to within that bracket and to the 2e-6 tolerance.
- The bisection assumes one sign change inside each bracket; the 9 inner points of the 6 flip cells check the pattern there, the other 12 cells have no inner points.
- Stay off six voters, dummy tables, κ and the fifth-voter threshold; no study of the `sia` early stop.

## Cell table (18 cells)

| cell | window | table | p | q rule | q | q* at high end | bracket low eta | bracket high eta | left edge a | sigma at low | negative classes at low | sigma at high | negative classes at high | predicted crossing | predicted - a |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c01 | w01 | 0110100010000000 | 0.05 | fixed | 0.05 | 0.493971 | 0.075388 | 0.085326 | 0.080356622 | 0 | - | 0 | 0123 | 0.080356623 | +4.840e-10 |
| c02 | w01 | 0110100010000000 | 0.05 | fixed | 0.2 | 0.493971 | 0.075388 | 0.085326 | 0.080356622 | 0 | - | 0 | 0123 | 0.080356623 | +4.840e-10 |
| c03 | w01 | 0110100010000000 | 0.05 | fixed | 0.35 | 0.493971 | 0.075388 | 0.085326 | 0.080356622 | 0 | - | 0 | 0123 | 0.080356623 | +4.840e-10 |
| c04 | w01 | 0110100010000000 | 0.05 | fixed | 0.475 | 0.493971 | 0.075388 | 0.085326 | 0.080356622 | 0 | - | 0 | 0123 | 0.080356623 | +4.840e-10 |
| c05 | w01 | 0110100010000000 | 0.05 | flip at a + d/4 | 0.498554 | 0.493971 | 0.075388 | 0.085326 | 0.080356622 | 0 | - | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | 0.080356623 | +4.840e-10 |
| c06 | w01 | 0110100010000000 | 0.05 | flip at a + 3d/4 | 0.495541 | 0.493971 | 0.075388 | 0.085326 | 0.080356622 | 0 | - | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | 0.080356623 | +4.840e-10 |
| c07 | w05 | 0110101011000000 | 0.05 | fixed | 0.05 | 0.493729 | 0.130567 | 0.137383 | 0.133974596 | 0 | - | 0 | 0123 | 0.133974597 | +6.415e-10 |
| c08 | w05 | 0110101011000000 | 0.05 | fixed | 0.2 | 0.493729 | 0.130567 | 0.137383 | 0.133974596 | 0 | - | 0 | 0123 | 0.133974597 | +6.415e-10 |
| c09 | w05 | 0110101011000000 | 0.05 | fixed | 0.35 | 0.493729 | 0.130567 | 0.137383 | 0.133974596 | 0 | - | 0 | 0123 | 0.133974597 | +6.415e-10 |
| c10 | w05 | 0110101011000000 | 0.05 | fixed | 0.475 | 0.493729 | 0.130567 | 0.137383 | 0.133974596 | 0 | - | 0 | 0123 | 0.133974597 | +6.415e-10 |
| c11 | w05 | 0110101011000000 | 0.05 | flip at a + d/4 | 0.498502 | 0.493729 | 0.130567 | 0.137383 | 0.133974596 | 0 | - | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | 0.133974597 | +6.415e-10 |
| c12 | w05 | 0110101011000000 | 0.05 | flip at a + 3d/4 | 0.495369 | 0.493729 | 0.130567 | 0.137383 | 0.133974596 | 0 | - | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | 0.133974597 | +6.415e-10 |
| c13 | w21 | 0001111011100000 | 0.05 | fixed | 0.05 | 0.498475 | 0.317654 | 0.320504 | 0.319079470 | 0 | - | 0 | 0123 | 0.319079472 | +2.097e-09 |
| c14 | w21 | 0001111011100000 | 0.05 | fixed | 0.2 | 0.498475 | 0.317654 | 0.320504 | 0.319079470 | 0 | - | 0 | 0123 | 0.319079472 | +2.097e-09 |
| c15 | w21 | 0001111011100000 | 0.05 | fixed | 0.35 | 0.498475 | 0.317654 | 0.320504 | 0.319079470 | 0 | - | 0 | 0123 | 0.319079472 | +2.097e-09 |
| c16 | w21 | 0001111011100000 | 0.05 | fixed | 0.475 | 0.498475 | 0.317654 | 0.320504 | 0.319079470 | 0 | - | 0 | 0123 | 0.319079472 | +2.097e-09 |
| c17 | w21 | 0001111011100000 | 0.05 | flip at a + d/4 | 0.499622 | 0.498475 | 0.317654 | 0.320504 | 0.319079470 | 0 | - | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | 0.319079472 | +2.097e-09 |
| c18 | w21 | 0001111011100000 | 0.05 | flip at a + 3d/4 | 0.498859 | 0.498475 | 0.317654 | 0.320504 | 0.319079470 | 0 | - | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | 0.319079472 | +2.097e-09 |

## Inner table (54 points)

| point | cell | eta | sigma | negative classes | Phi negative |
|---|---|---|---|---|---|
| i001 | c05 | 0.076381800000 | 0 | - | no |
| i002 | c05 | 0.077375600000 | 0 | - | no |
| i003 | c05 | 0.078369400000 | 0 | - | no |
| i004 | c05 | 0.079363200000 | 0 | - | no |
| i005 | c05 | 0.080357000000 | 0 | 0123 | yes |
| i006 | c05 | 0.081350800000 | 0 | 0123 | yes |
| i007 | c05 | 0.082344600000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i008 | c05 | 0.083338400000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i009 | c05 | 0.084332200000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i010 | c06 | 0.076381800000 | 0 | - | no |
| i011 | c06 | 0.077375600000 | 0 | - | no |
| i012 | c06 | 0.078369400000 | 0 | - | no |
| i013 | c06 | 0.079363200000 | 0 | - | no |
| i014 | c06 | 0.080357000000 | 0 | 0123 | yes |
| i015 | c06 | 0.081350800000 | 0 | 0123 | yes |
| i016 | c06 | 0.082344600000 | 0 | 0123 | yes |
| i017 | c06 | 0.083338400000 | 0 | 0123 | yes |
| i018 | c06 | 0.084332200000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i019 | c11 | 0.131248600000 | 0 | - | no |
| i020 | c11 | 0.131930200000 | 0 | - | no |
| i021 | c11 | 0.132611800000 | 0 | - | no |
| i022 | c11 | 0.133293400000 | 0 | - | no |
| i023 | c11 | 0.133975000000 | 0 | 0123 | yes |
| i024 | c11 | 0.134656600000 | 0 | 0123 | yes |
| i025 | c11 | 0.135338200000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i026 | c11 | 0.136019800000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i027 | c11 | 0.136701400000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i028 | c12 | 0.131248600000 | 0 | - | no |
| i029 | c12 | 0.131930200000 | 0 | - | no |
| i030 | c12 | 0.132611800000 | 0 | - | no |
| i031 | c12 | 0.133293400000 | 0 | - | no |
| i032 | c12 | 0.133975000000 | 0 | 0123 | yes |
| i033 | c12 | 0.134656600000 | 0 | 0123 | yes |
| i034 | c12 | 0.135338200000 | 0 | 0123 | yes |
| i035 | c12 | 0.136019800000 | 0 | 0123 | yes |
| i036 | c12 | 0.136701400000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i037 | c17 | 0.317939000000 | 0 | - | no |
| i038 | c17 | 0.318224000000 | 0 | - | no |
| i039 | c17 | 0.318509000000 | 0 | - | no |
| i040 | c17 | 0.318794000000 | 0 | - | no |
| i041 | c17 | 0.319079000000 | 0 | - | no |
| i042 | c17 | 0.319364000000 | 0 | 0123 | yes |
| i043 | c17 | 0.319649000000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i044 | c17 | 0.319934000000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i045 | c17 | 0.320219000000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
| i046 | c18 | 0.317939000000 | 0 | - | no |
| i047 | c18 | 0.318224000000 | 0 | - | no |
| i048 | c18 | 0.318509000000 | 0 | - | no |
| i049 | c18 | 0.318794000000 | 0 | - | no |
| i050 | c18 | 0.319079000000 | 0 | - | no |
| i051 | c18 | 0.319364000000 | 0 | 0123 | yes |
| i052 | c18 | 0.319649000000 | 0 | 0123 | yes |
| i053 | c18 | 0.319934000000 | 0 | 0123 | yes |
| i054 | c18 | 0.320219000000 | 1 | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 | yes |
