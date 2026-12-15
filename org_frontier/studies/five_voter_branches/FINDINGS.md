# five_voter_branches — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`e0add250`, before any code). No amendment. Full-run output: `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings. --jobs 2, no other run of this study at the same time.

**Short answer.** With five voters (N = 6) the #1518 two-branch rule and the #1523 condition (branch B wins ⇔ A > κ_a V_0 (1 + e^{−D})) hold exactly, unchanged: **10,080 of 10,080** derived combinations and **72 of 72** PyPhi cut points (568,512 partitions, every one scored), and PyPhi switched branch at all **8** predicted roots. **6 of 6 pre-registered hypotheses SUPPORTED**; C1 and C2 passed. Nothing in the derivation depended on n ≤ 4. With five voters the input-severing cut (B) wins more often: 41 of the 72 cut points, and at one root a dissenting voter with ε as small as 0.0485 (2of5, hub 1, x = 10000) already lets B win.

## Test points

Rules: 1of5, 2of5, w21111q2 (weights 2,1,1,1,1, quota 2), w32111q3 (3,2,1,1,1, quota 3); f > ½ asserted. 14 fresh five-voter vectors (6 "danger": one voter at 0.2, 0.3 or 0.45 at position 1 or 3 beside (0.002, 0.003, 0.004, 0.005); 3 graded; 1 with two unreliable voters; 4 random, seed 20261216). Cheap: 3,360 points (η = 0.25). Derived: 10,080 combinations (η = 0.15, 0.25, 0.45). Cut: 48 points (4 rules × 6 danger vectors × the unreliable voter at 1, others at 0 × 2 hub values) + 24 root points (8 roots × e* − 1e-6, e*, e* + 1e-6).

## Results

- **H1 SUPPORTED.** Effect and cause states and ii equal the formulas at 3,360 of 3,360 cheap points; PyPhi's cause and effect φ equal the derived ones for every partition at 72 of 72 cut points (max abs error 4.4e-15).
- **H2 SUPPORTED.** (a) For each of the 31 non-empty M, out(M) is the only minimum-severance cut (m(6 − m) edges) with no hub-to-voter link. (b) κ = β*/π_y is the same for all 14 vectors in each of 720 groups (0 mismatches).
- **H3 SUPPORTED (main).** Derived: minimum = two-branch rule = sign of A − K at 10,080 of 10,080 (A wins 9,809, B 271, tie 0). PyPhi: true weakest-cut set and Φ equal the rule at 72 of 72 (rule gives A 23, B 41, tie 8; max |Φ true − rule| 2.9e-16 on the 48 fresh-vector points); no mixed cut in any tie set. B wins per rule at the 48 points: 1of5 8, 2of5 10, w21111q2 8, w32111q3 7.
- **H4 SUPPORTED.** Sufficient bound met at 47 combinations, B wins all 47; all 271 B wins are above the necessary bound; 224 combinations lie between the bounds. Smallest ε_D at a derived B win: 0.08561.
- **H5 SUPPORTED.** 8 roots, A below and B above each, both branches at e*, jump as predicted (largest difference 2.6e-16). e*: 2of5 hub 0: 0.472064 (x = 01111), 0.260886 (x = 10000); 2of5 hub 1: 0.419231, 0.048507; w32111q3 hub 0: 0.370414, 0.325735; hub 1: 0.245841, 0.178169 (others (0.002, 0.003, 0.004, 0.005)).
- **H6 SUPPORTED (descriptive).** `sia` equals the list-order scan that stops at the first non-positive partition at 72 of 72; it equals the true minimum at 18 of 72; `sia` − true minimum ranges over [−0.035763, +0.260609]. Not studied (FS-65 owns the early stop).
- **C1, C2 PASS** (C2 for N = 3, 4, 5, 6).

## Disclosures

- **Slip in hypotheses.md:** it says PyPhi's list has 4,683 partitions at N = 6 (the number of ordered set partitions of 6 items). PyPhi's list, matched by C2 as a sequence, has **7,896**; the derived list used everywhere has the same 7,896. No test depended on the stated number.
- **Runs seen:** one quick run (QUICK PASS; it is the same code as the committed one) and one full run, committed as `results/run_output.txt`. No probe before the hypotheses commit.
- The quick subset was fixed in hypotheses.md so that every hypothesis is tested on a non-empty set; the quick verdict requires all six, including at least one A win, one B win and one root among the PyPhi points and at least one derived B win (the quick run had 2 cut points, 1 root, 57 derived B wins).
- Cut checks are scoped to 48 + 24 points because each N = 6 point scores 7,896 partitions.
- `sia` is reported, not studied. PyPhi was built with a stub `graphillion`.
