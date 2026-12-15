# weakest_cut_branches — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`ea2980d5`, before any code of this study). No amendment was made. Output of the full run: `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings.
Model: as #1511 (unmerged; this study carries its own copies of what it needs and does not edit it). Hub S and n voters; S' reads the voters through independent flips of probability η; voter j' is S flipped with probability ε_j. No patch of PyPhi anywhere in this study.
Test points: the 8 rules with n ≤ 4 and all 168 disagreeing states; **new ε vectors, none used in #1511** (the code asserts it): 20 (n = 2), 44 (n = 3) and 27 (n = 4), including a voter at ε_j = 0.3 to 0.49 beside voters at 0.0005 to 0.05, mid vectors and random vectors with a fixed seed. Cheap checks: 9,832 points. Cut checks on the 6 rules 1of2, 1of3, w211q2, 1of4, 2of4, w3211q3 (**every partition scored by PyPhi's `evaluate_partition`**, 736,614 partitions in all): 1,796 cut points = 1,622 on new vectors + 160 crossing points + 14 replay points. Derived grid (arithmetic over the derived partition list, no PyPhi): 24,580 (state, vector, η, c0) combinations at η = 0.05, 0.15, 0.25, 0.35, 0.45.

**Short answer.** The weakest cut is always one of two kinds, and the rule "take the kind with the smaller normalized value" gave PyPhi's true minimum, its Φ and its tie set, at **1,782 of 1,782 cut points** and **24,580 of 24,580 derived combinations**. This fixes #1511's 14 misses (C3: 14 of 14 predicted; all 14 are the second kind). Kind A (#1511's closed form) severs the hub's links to the most reliable disagreeing voters. Kind B severs inputs from a set M of voters to the hub, nothing else; its value is V_0 times a number that contains no ε_j. One of eight predictions failed: B can win when the smallest ε_j among the disagreeing voters is as low as 0.22, not only at 0.25 or more (H6).

## Scores

**7 of 8 pre-registered hypotheses SUPPORTED, 1 REFUTED (H6); controls C1 and C2 passed.** C3 (replay of #1511's 14 misses) is reported separately and is not in the tally.

## What was derived (hypotheses.md has it in full)

- **Cut structure.** A cut is an ordered set partition; with M = voters before S's part and J = voters after it, nsev = Σ_{i<j} |P_i||P_j|.
- **Branch A (M = ∅, #1511).** out(S ∪ R) with J = the k smallest-t voters; Φ_A = π* T_{k*}.
- **Branch B (J = ∅, M ≠ ∅).** For each M the only cut with the fewest severed edges, m(n + 1 − m) with m = |M|, is out(M). φ_c(M, ∅) ≥ 0 (monotone rule, y* maximizes the probability of S's value), so the cut's φ is φ_e(M, ∅) = V_0 P_a log2(P_a/ḡ_a(M)) when that is negative, with ḡ_1(M) = Σ_z t(z) 2^{−m} Π_{j∉M} η^[z_j≠x_j] (1−η)^[z_j=x_j] and ḡ_0 = 1 − ḡ_1. It is negative for M = {j} whenever x_j ≠ a, so at every disagreeing state. Normalized: V_0 · β(M), β = P_a log2(P_a/ḡ_a)/(m(n+1−m)), which has no ε_j: the minimizing M* and β depend on ε only through V_0 and a.
- **Two-branch rule.** Φ = the φ of the branch with the smaller normalized value; a tie within 1e-12 keeps both and Φ is the larger φ. Mixed cuts (M ≠ ∅ and J ≠ ∅) are never weakest.
- **Crossing.** With one unreliable voter ε_1 = e, branch A's normalized value → 0 as e → ½ while B's stays negative, so the winner changes at e*, solved from the formulas by bisection.

## Results

- **H1 SUPPORTED.** p(s | c) > 0 for every previous state, `Subsystem` accepted with no patch, effect state and ii_e and cause state (reliability-weighted majority) and ii_c equal the formulas, at 9,832 of 9,832 cheap points.
- **H2 SUPPORTED.** PyPhi's cause φ and effect φ equal the derived φ_c and φ_e for every partition at 1,796 of 1,796 cut points (max abs error 1.5e-13).
- **H3 SUPPORTED.** On the derived list, no PyPhi: (a) exactly one cut with M given, J = ∅ and minimum nsev m(N − m), equal to out(M), at 25 (N, M) pairs for N = 3, 4, 5; (b) φ_c(M, ∅) ≥ 0 for every M, (c) the closed form ḡ equals the derived g_e(M) (max difference 5.6e-16), and (d) branch B has a negative value, each at 24,580 of 24,580 combinations.
- **H4 SUPPORTED.** The minimizing M* and b_val/V_0 are the same for all vectors in each of 840 derived groups (0 mismatches); PyPhi's φ of the cut out(M*) divided by V_0 is the same across the vectors of 100 groups (max spread 8.0e-16).
- **H5 SUPPORTED (main).** Derived list: the minimum equals the rule at 24,580 of 24,580; branch A wins 23,556, branch B 1,024, tie 0; raw φ would have picked the other branch at 111. PyPhi: Φ and tie set equal at 1,782 of 1,782 cut points (the other 14 cut points are the C3 replay); the winner is A at 1,498, B at 252, and a tie of both at 32; raw φ would pick the other branch at 44; the closest a mixed cut comes above the true minimum is 3.98e-4 (normalized φ), and no mixed cut is in a tie set. Both branches win: the check passes.
- **H6 REFUTED.** Branch B wins at 1,024 derived combinations, and the smallest ε_j among the disagreeing voters over them is **0.22**, not ≥ 0.25. Post hoc, see P1/P2 below: only 2 of the 1,024 have it below 0.25.
- **H7 SUPPORTED.** 32 crossing families (rules 1of2, 1of3, w211q2, 1of4, w3211q3; both hub values; the lone dissenter at each position of the pattern): branch A at e* − 1e-4 and − 1e-6, B at e* + 1e-6 and + 1e-4, both at e*, and Φ across the crossing changes by the predicted amount (largest difference between measured and predicted jump 3.4e-16). e* ranges from 0.2769 (w3211q3, hub 1, x = 0111, others 0.01) to 0.4970 (1of4, hub 0, x = 0111, others 0.01); for 1of2 it is 0.4725 (hub 0) and 0.4496 (hub 1) with the other voter at 0.01. The jump matches the predicted one at all 32: 20 jumps are small and positive (at most +2e-6; the patterns x = 01, 10, 011, 0111) and 12 are negative (−0.0085 to −0.0230; the patterns x = 100 and 1000).
- **H8 SUPPORTED (descriptive).** PyPhi's `sia` equals the list-order scan that stops at the first non-positive partition at 1,796 of 1,796 points. It equals the true minimum at 93 of 1,796; `sia` − true minimum ranges over [−0.018832, +1.602672]. It is negative where `sia` returns a cut with lower raw φ than the one with the smallest normalized φ (18 of the 174 points kept in `results.json`; I did not tabulate the sign over all 1,796). Not studied here (FS-65 owns the early stop).
- **C1, C2 PASS.**
- **C3 (not in the tally).** At #1511's 14 miss points the two-branch rule equals PyPhi's true minimum at 14 of 14; all 14 are branch B.

## Post hoc observations (not pre-registered, from the first full run)

- **P1.** Sizes |M*| of the branch-B cut over the 1,024 derived B wins: 1: 719, 2: 145, 3: 102, 4: 58.
- **P2.** 2 of the 1,024 derived B wins have every disagreeing voter below ε_j = 0.25; both are one vector (2of4, hub 1, voters 0010, ε = (0.01, 0.01, 0.22, 0.005); η = 0.15 and 0.25), where M* = {3}. So H6's threshold is wrong by a little, and I do not claim a replacement threshold: the exact condition is the comparison of a_val and b_val.

## Disclosures

- Before writing the hypotheses I read #1511's results, derivation and code (mine, unmerged), including its post hoc finding that the union of the M = ∅ and J = ∅ cuts held the true minimum everywhere. That finding is **not counted as evidence**: the claims are tested only on new vectors, and the replay of #1511's 14 misses is control C3. I ran no code for this study before the hypotheses commit.
- **After the hypotheses commit and before the first full run** I ran three exploratory checks, not scored: H3(a) at N = 3, 4, 5; the two-branch rule at one state (1of3, hub 1, x = 010, ε = (0.45, 0.45, 0.02)); and one crossing (1of3, hub 1, x = 011, others 0.01, e* = 0.4723, which the full run reproduces).
- **Runs seen.** Quick runs: three (the third after P1 and P2 were added). **Full runs: two**: the first before P1 and P2 were added (H6 refuted there), the second after, which is the committed `results/run_output.txt`. Scores and `results.json` are byte-identical between the two; the output differs only in the P1 and P2 lines. The first log is not committed.
- Quick mode uses rules 1of2 and w211q2; it prints `QUICK PASS` when all of H1 to H8 hold. H6 passes in the quick subset (the smallest ε_j among the disagreeing voters at a B win is 0.49 there) and is refuted by the full run, so the CI check does not guard H6.
- `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.
