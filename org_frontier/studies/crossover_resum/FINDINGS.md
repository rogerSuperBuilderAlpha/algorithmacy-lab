# crossover_resum — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`984d4271`, before any code); one amendment (`e64f234d`, see Disclosures) before any PyPhi result. Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** (a) The series of #1534 fails for η_c below 0.40, and the results point at the expansion of the logarithm in G as the cause (H6–H9). Keeping the exact polynomials in δ and replacing only the logarithm by its **Padé [2/2] approximant z(6 + z)/(6 + 4z)** (z = (P_a(x^d) − P_a(x))/(2 P_a(x))) gives η_c within 0.002 at **10 of 10 fresh crossovers (η_c from 0.2048 to 0.4071; largest error 0.00015)**; the Padé [4/4] of the series difference (order 9) and the [1/1] logarithm form do the same (largest errors 0.00065 and 0.00163); Padé [3/3] does not (6 of 10 miss 0.005). The sign of G_B − G_A on a grid η = 0.275 … 0.455 follows the [4/4] and [2/2] forms at 362 of 362 rows. (b) The δ³ term c_2 = g_3/g_1 gives L2 = L0(1 + c_1δ + c_2δ²), with err(L1) ≤ 80 δ² and err(L2) ≤ 260 δ³ at all 1268 rows (new rules: at most 10.2 δ² and 17.8 δ³), err(L2) ≤ 0.24% at η ≥ 0.4875, and the L1 error equals −c_2δ² within 3% at η = 0.4975. **Tally: 12 of 12 scored hypotheses SUPPORTED, 0 refuted; H11 as registered has an empty set (not scored) and was replaced by a pre-registered amendment (H11′, supported).**

## Test points

η ∈ {0.455, 0.475, 0.4875, 0.4975} for (b); sign grid {0.275, 0.325, 0.375, 0.425, 0.455}. **New rules** (9 weighted threshold functions with n = 5, none among the 19 of #1531 or the 29 of #1534 up to relabelling): w54322q8, w54321q7, w54221q6, w53321q7, w53311q6, w53221q5, w53211q5, w52221q6, w52211q5; and the 48 prior rules as a second set. **Fresh pairs:** 26 pairs 4 → 5 (B among the 9 new rules) and 12 pairs 3 → 4 (B among the 9 rules with n = 4), both hubs. (b) rows: 1268 (272 on the new rules, 996 on the prior rules). PyPhi: 20 roots × 3 points = 60 cut points, every partition scored (175,758 partitions).

## Results

- **H1 SUPPORTED.** err(L1) ≤ 80 δ² at 1268 of 1268 rows; the largest err/δ² is 71.18 (a prior rule at η = 0.455) and 10.17 on the new rules.
- **H2 SUPPORTED.** err(L2) ≤ 260 δ³ at 1268 of 1268 rows; largest 237.6 (prior), 17.8 on the new rules.
- **H3 SUPPORTED.** err(L2) < err(L1) at 1268 of 1268 rows.
- **H4 SUPPORTED.** err(L2) ≤ 0.5% at 636 of 636 rows (η 0.4875, 0.4975); max 0.00240.
- **H5 SUPPORTED.** The L1 error equals −c_2 δ² within 10% at η = 0.4975 and 25% at 0.4875 at 636 of 636 rows; the largest deviations are 0.030 and 0.159.
- **H6 SUPPORTED (Padé [4/4] of the series difference).** η_c within 0.002 of the exact η_c at 10 of 10 fresh crossovers (largest error 0.00065, at η_c = 0.2394).
- **H7 SUPPORTED (Padé [2/2] logarithm form).** 10 of 10, largest error 0.00015.
- **H8 SUPPORTED (Padé [1/1] logarithm form).** 10 of 10, largest error 0.00163 (at η_c = 0.2394; within the 0.002 registered, not by much).
- **H9 SUPPORTED (Padé [3/3] is not enough).** It misses 0.005 at 6 of 10 fresh crossovers: no root found at 3, and errors 0.0136, 0.0773 and 0.00565 at the others. (The "largest error 9.0000" in the printed line is the placeholder for "no root".)
- **H10 SUPPORTED (sign grid).** The sign of G_B − G_A equals the [4/4] sign and the [2/2] logarithm-form sign at 362 of 362 (pair, hub, η) rows (18 skipped for a ≠ 1 or a difference below 1e-6).
- **H11 NOT SCORED (registered set empty).** The registered family was the first 3 fresh 4 → 5 crossovers with η_c in [0.30, 0.40]; the fresh 4 → 5 crossovers lie at 0.2048–0.2802, so there are none (see Disclosures).
- **H11′ SUPPORTED (amended PyPhi family).** At 20 of 20 roots (3 pairs 4 → 5 with η_c 0.2394, 0.2432, 0.2802, and the 2 pairs 3 → 4 with η_c 0.3139, 0.3148; η = round(η_c^{pred}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e* (per-partition φ as derived, max abs error 3.6e-15); e* equals ε_∞(G) within the registered 1e-4 (the printed values agree to 6 digits); and sign(e*_B − e*_A) = −sign(G_B − G_A) at all 10 (pair, η) comparisons and flips between the two η at 5 of 5 pairs. Example: w211 → w2111q2, voter 1 as dissenter, hub 1: η = 0.30: e* 0.347143 (A) → 0.352270 (B); η = 0.32: 0.351368 → 0.349217.
- **H12 SUPPORTED (descriptive).** `sia` equals the list-order scan at 60 of 60 points; it equals the true minimum at **4 of 60**; `sia` − true minimum ranges over [+0.000000, +0.067689]. Not studied.
- **C1–C4 PASS.**

## Descriptive: the 76 crossovers of #1534's pairs (not scored)

The crossovers of the 113 pairs of #1534 in [0.20, 0.495] (42 in [0.30, 0.495], the feasibility set, plus 34 in [0.20, 0.30)): Padé [2/2] logarithm form within 0.002 at 76 of 76 (largest error 0.00012); [1/1] at 76 of 76 (0.0014); Padé [4/4] at 75 of 76 (the miss: w4443 → w44433q7, voter 1 as dissenter, hub 0, η_c = 0.2827, predicted 0.2935); Padé [3/3] at 41 of 76 within 0.002 and 52 within 0.005 (no root at 3).

## Disclosures

- **Feasibility checks before the hypotheses file** are listed in it: the forms on the 42 crossovers of #1534, the δ³ term and the constants 80 and 260 on the 996 rows of the 48 prior rules, and the counts of the fresh sets. The constants K = 80, 260 were set from the prior rules; the new-rule rows (10.2 δ², 17.8 δ³) are the independent test and have large margins.
- **Amendment 1** (`e64f234d`, after the first quick run, before the full run and before any PyPhi root of this study): the registered PyPhi family (H11) was empty; H11 is reported as not scored, and H11′ was registered with a different family (first 3 fresh 4 → 5 crossovers with η_c in [0.20, 0.30) and the fresh 3 → 4 crossovers with η_c in [0.30, 0.40)). The formula-level results of that quick run (H1–H10) were seen before the amendment; neither they nor the code were changed by it. The quick verdict ignores H11 and requires the others.
- The fresh crossover set is small (10, all at untied P_d) and its 4 → 5 members all lie below 0.30; η_c between 0.30 and 0.40 is tested by two 3 → 4 pairs only (and by the 42 feasibility crossovers, not scored). PyPhi covers 5 of the 10 crossovers (η_c 0.2394, 0.2432, 0.2802, 0.3139, 0.3148).
- **CI.** The quick run executes all formula-level hypotheses in full and one PyPhi pair (4 roots); its verdict prints `QUICK PASS`.
- `sia` is reported, not studied. PyPhi was built with a stub `graphillion`. Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched.
