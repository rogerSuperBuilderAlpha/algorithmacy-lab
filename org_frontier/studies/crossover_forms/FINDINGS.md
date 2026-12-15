# crossover_forms — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`ab448589`, before any code); two amendments (`ecf97f1c` after the first quick run, `d5902788` after the first full run; neither changes a hypothesis, tolerance or set, see Disclosures). Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** (a) The **log-[2/2] form** of #1537 (the logarithm of G replaced by z(6 + z)/(6 + 4z), everything else exact) predicts the crossover η_c within 0.002 at **1173 of 1173** fresh crossovers (largest error 0.00083, median 0.000003; 79 at nested pairs with a non-threshold B, 951 at unnested untied pairs, 143 at pairs with tied P_d; η_c from 0.2004 to 0.4851; 1022 below 0.40). (b) The Padé [4/4] of the series difference misses 0.002 at **70 of 1173**; the pole explanation I registered for the one miss of #1534 is **refuted**: only 4 of the 70 misses (and the old miss) have a pole next to the crossover; 26 are a numerator root cancelled by a denominator root, 21 have no pole at all, 19 are other. Padé [5/3] of the same nine coefficients is within 0.002 at 69 of the 70. **Tally: 6 of 11 hypotheses supported (H1–H4, H10, H11), 5 refuted (H5, H6, H7, H8, H9).**

## Test sets

The weighted threshold rules are exhausted: the monotone rules with f > ½ and no dummy voter number 2, 9 and 84 up to renaming voters (n = 3, 4, 5), of which 2, 8 and 44 are threshold rules (LP), and all of these are rules of #1531, #1534 or #1537 (control C4). Fresh pairs therefore use rules that are not threshold rules, or pairs that are not "B minus a voter":
- **Set N**: B one of the 40 non-threshold rules on 5 voters or the one on 4 voters (17 of these 41 rules have an A with f > ½ and no dummy voter), A = B with voter j fixed at 0, d one voter per symmetry class: 83 pairs, 79 crossovers.
- **Set U**: A on 4 voters and B on 5 (or 3 and 4) from the universes, no voter j with B|{y_j = 0} = A, d one voter per class in each: 4618 pairs, of which 557 are tied (P_d(A) = P_d(B)): U-tied 143 crossovers, U-untied 951 (3 at 3 → 4 voters).
- 4701 pairs in all, both hubs (9402 (pair, hub) rows); the crossovers involve 21 rules as A and 84 as B. **The 1173 crossovers are not independent: they have 414 distinct (hub, η_c) values** (N 31, U-tied 33, U-untied 372), because many (A, B, d) rows give the same pair of functions.

## Results

- **H1 SUPPORTED.** log-[2/2] within 0.002 at 79 of 79 crossovers of set N (71 below 0.40; largest error 0.000033).
- **H2 SUPPORTED.** 951 of 951 at U-untied (862 below 0.40; largest 0.000305).
- **H3 SUPPORTED.** 143 of 143 at tied pairs (89 below 0.40; largest 0.000826, at η_c = 0.2599).
- **H4 SUPPORTED.** The largest error over all 1173 is 0.000826 ≤ 0.001 (1158 are within 0.0005, 1149 within 0.0002).
- **H5 REFUTED.** log-[1/1] within 0.005 at 1158 of 1173; 15 rows miss (η_c 0.2382, 0.2479, 0.2599, 0.2721; largest error 0.0093). The 0.005 tolerance I set from the 86 older crossovers (largest 0.0014) was too tight for the new set; it is within 0.002 at 1145.
- **H6 REFUTED.** The sign of G_B^{[2/2]} − G_A^{[2/2]} equals the exact sign at 548,496 of 548,498 grid points (9402 (pair, hub) rows). The 2 misses are the same grid point, η = 0.26, of two pairs with the same functions (hub 1): exact G_B − G_A = +1.0e-4, form −5.3e-4; the exact η_c is 0.2599 and the [2/2] η_c is 0.2607, so the grid point lies between them: the form's crossing error (0.0008) is smaller than the grid step (0.005). The pre-registered grid test counts that as a miss.
- **H7 REFUTED.** At crossovers with no [4/4] pole within 0.03 (in δ) of the exact δ_c, [4/4] is within 0.002 at 1103 of 1169; it misses 70 of 1173 rows (26 distinct (hub, η_c) values) and 66 of the 70 have no such pole.
- **H8 REFUTED.** 33 of the 65 misses that have a predicted root have a pole within 0.03 of it (5 misses have no root).
- **H9 REFUTED.** [5/3] is within 0.002 at 69 of the 70 misses; the exception has no [5/3] root (a tied pair, η_c 0.2177). [5/3] is within 0.002 at 1158 of 1173 rows overall.
- **H10 SUPPORTED (PyPhi).** At 20 of 20 roots (5 pairs: 2 tied 4 → 5 pairs with η_c about 0.22 and 0.25, 2 of set N at about 0.32 and 0.35, 1 untied unnested at about 0.33; η = round(η_c^{R22}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 8.0e-15, 268,710 partitions); e* equals ε_∞(G) within the registered 1e-4 (printed values differ by at most 1e-6); sign(e*_B − e*_A) = −sign(G_B − G_A) at all 10 comparisons and flips at 5 of 5 pairs.
- **H11 SUPPORTED (descriptive).** `sia` equals the list-order scan at 60 of 60 points; it equals the true minimum at **0 of 60**; sia − true minimum ranges over [+0.000180, +0.024693]. Not studied.
- **C1–C5 PASS** (C5: none of the 4701 scored pairs is a pair of #1531, #1534 or #1537; 49 pairs there up to renaming voters).

## The Padé [4/4] misses (descriptive D4, written after the first quick run)

- The miss of #1534 (w4443 → w44433q7) is a **near-pole**: the numerator has roots at δ = 0.4129 and 0.4469, the denominator a root at 0.4202 between them, the exact δ_c is 0.4346; [5/3] gives η_c = 0.28267 (exact 0.2827). Over every threshold pair of #1531, #1534, #1537 (181 crossovers, D1) [2/2] is within 0.002 at 181 (largest 0.000146), [4/4] at 178 (the 3 misses are that one function pair under 3 labels), [5/3] at 179.
- On the fresh sets the 70 [4/4] misses (rows; distinct situations in brackets) are: **doublet 26 (8)**: a numerator root equals a denominator root within 1e-4 and the prediction is that root (a cancelling pair, e.g. δ = 0.03 at η_c = 0.4482 where the next root 0.1035 is the true one; 9 tied rows); **near-pole 4 (1)**; **no real pole 21 (5)** (plain truncation error, 0.0025 to 0.011, at η_c < 0.25); **other 19 (12)** (a pole elsewhere, or no root). 18 of the 70 are at tied pairs (125 of 143 tied crossovers are within 0.002).
- **Post hoc, not scored** (computed from `results.json` after seeing the above): dropping every numerator root that lies within 1e-4 of a denominator root and taking the smallest remaining root gives η_c within 0.002 at 24 of the 26 doublet misses and at 1127 of 1173 crossovers (against 1103). This is the next item; it must be pre-registered and tested on pairs not used here.

## Disclosures

- **Feasibility checks before the hypotheses file** are listed in it: the universe sizes, counts of nested and unnested crossovers and ties (no [2/2], [1/1], [4/4] or [5/3] value on a fresh pair), the diagnosis of the old [4/4] miss on 76 old crossovers (which set the 0.03 tolerance of H7/H8), and one PyPhi run on a nested threshold pair that is not scored.
- **Amendment 1** (`ecf97f1c`, after the first quick run): that run printed QUICK FAIL (H5, H7, H8 refuted on the quick subset). Hypotheses unchanged. The quick verdict was redefined: the CI check pins the printed verdicts (the tally line of the quick subset, which differs from the full run: H6 and H9 hold on the subset), and D4 was added.
- **Amendment 2** (`d5902788`, after the first full run): only the printed output changed (the H6 miss lines show the grid point; the miss lists are grouped). The verdict lines and numbers of the first full run and of the reported run are identical.
- The sets are large but dependent (414 distinct (hub, η_c) values); they use rules on 4 and 5 voters only (non-threshold monotone rules, 3 → 4 and 4 → 5), so the claim is for those. The range of η is 0.20–0.495. No non-monotone rule, no six-voter system.
- `sia` is reported, not studied. PyPhi was built with a stub `graphillion`. Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched.
