# branch_b_condition — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`824e62ae`, before any code of this study). No amendment was made. Full-run output: `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings.
Model: as #1511 and #1518 (both unmerged and not edited here; this study carries its own copies of the code it needs). Hub S and n voters; S' reads the voters through flips of probability η; voter j' is S flipped with probability ε_j. No patch of PyPhi.

**Short answer.** Branch B (severing only some voters' inputs to the hub) beats branch A (#1511's closed form) exactly when

  **A(ε⃗) > κ_a · V_0 · (1 + e^{−D})**,

where A = min_k T_k/((n − k + 1)k) is the branch-A sum (T_k = sum of the k smallest t_j), V_0 = Π(1 − ε_j), D is the reliability-weighted majority margin, and κ_a = β*_a/π_y is a constant with no ε_j in it (it depends on rule, hub value, voters, η and the effect hub value a). The sign of A − K (K the right-hand side) gave the winner, Φ and tie set at **30,300 of 30,300** derived combinations and **1,676 of 1,676** PyPhi cut points on fresh ε vectors, and PyPhi switched branch at all **26** roots the equation predicted. **7 of 7 pre-registered hypotheses SUPPORTED**; controls C1, C2 passed.

## Test points

Fresh vectors (none in #1511's or #1518's lists; asserted in code): 16 (n = 2), 34 (n = 3), 37 (n = 4), most of them a voter at 0.18, 0.2, 0.21 or 0.23 beside very reliable voters, near #1518's 0.22 counterexample; random ones with seed 20261215. Cheap points: 12,120. Derived grid (no PyPhi): 30,300 (state, vector, η, c0) combinations at η = 0.05, 0.15, 0.25, 0.35, 0.45. Cut points (every partition scored by PyPhi's `evaluate_partition`, 911,144 partitions): 1,676 = 1,546 on fresh vectors (rules 1of2, 1of3, w211q2, 1of4, 2of4, w3211q3, η = 0.25) + 130 family points (26 roots × 5 offsets).

## Results

- **H1 SUPPORTED.** Formulas for effect and cause states and ii at 12,120 of 12,120 cheap points; PyPhi's cause and effect φ equal the derived φ_c and φ_e for every partition at 1,676 of 1,676 cut points (max abs error 1.2e-13).
- **H2 SUPPORTED.** κ = β*/π_y is the same for all fresh vectors in each of 840 derived groups (0 mismatches); PyPhi's φ of out(M*) divided by V_0 π_y is the same across the vectors of 100 groups (max spread 1.1e-14).
- **H3 SUPPORTED (main).** Derived: the sign of A − K gives the minimum's winner, Φ and tie set at 30,300 of 30,300 (A wins 30,167, B 133, tie 0). PyPhi: true weakest-cut set and Φ follow the sign at 1,676 of 1,676 cut points (sign gives A 1,578, B 72, tie 26; max |Φ true − implied| 1.2e-13).
- **H4 SUPPORTED.** Sufficient bound (ε_D > ½·2^{K+τ}): met at 38 combinations, B wins at all 38. Necessary bound (B wins ⇒ ε_D > ½·2^{n(K+τ)}): holds at 133 of 133 B wins. 95 combinations lie between the bounds, where only the full equation decides.
- **H5 SUPPORTED.** 26 roots (24 e-families, one voter's ε varied; 2 s-families, voter 1 fixed at 0.22 or 0.24 and the others at a common s): PyPhi's weakest cut is on the predicted side at ±1e-4 and ±1e-6, contains both branches at the root, and Φ jumps by the predicted amount (largest difference 2.8e-16). Examples: 2of4, hub 1, x = 1000, others (0.002, 0.003, 0.004): e* = 0.208691; s-families 2of4 hub 1 x = 1000: ε_1 = 0.22 gives s* = 0.018803, ε_1 = 0.24 gives s* = 0.046659 (B below s*, A above). Only 2 of the 96 s-families scanned have a root in [0.0005, 0.3].
- **H6 SUPPORTED.** B wins at 16 derived combinations with ε_D ≤ 0.21; the smallest ε_D at a B win is 0.2 (2of4, hub 1, one dissenter at 0.2 beside (0.001, 0.002, 0.003), η = 0.15). No fixed ε_D threshold at 0.22 holds.
- **H7 SUPPORTED (descriptive).** PyPhi's `sia` equals the list-order scan that stops at the first non-positive partition at 1,676 of 1,676 points; it equals the true minimum at 32 of 1,676; `sia` − true minimum ranges over [−0.019324, +1.568256]. Not studied here (FS-65 owns the early stop).
- **C1, C2 PASS. C3 (not in the tally):** the roots of A − K equal #1518's 32 crossing e* (max difference 1.1e-16); at #1518's counterexample A − K = +0.024664 (η = 0.15) and +0.009570 (η = 0.25), and ε_D = 0.22 is above the necessary bound (0.2055 and 0.2142).

## Disclosures

- I ran no code for this study before the hypotheses commit. The condition is an exact rewriting of #1518's two-branch rule (b_val = π*·K, a_val = π*·A); what is new is the factoring into an ε-free κ_a, V_0 and 1 + e^{−D}, the per-state bounds on ε_D, and the fresh tests.
- **Runs seen:** quick1 printed `QUICK FAIL` only because H6 (a claim about the full grid) has no B win in the quick subset. I then excluded H6 from the quick verdict (code comment says so) before the full run; the quick tally still prints `H6 R`, and the full run scores H6. quick2 (after that change) ran at the same time as the full run, briefly 3 worker processes. **One full run**, committed as `results/run_output.txt`.
- s-families: most of the pre-registered 96 have no root in the scanned range; the 2 found are the only s-direction tests.
- `sia` is reported, not studied. PyPhi was built with a stub `graphillion`.
