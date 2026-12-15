# voter_reliability — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`51b64fac`, before any code of this study). No amendment was made. Output of the full run: `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings.
Model: hub S and n voters; S' reads the voters through independent flips of probability η; **voter j' is S flipped with probability ε_j**, each voter with its own ε_j (all ε_j equal is #1506). No patch of PyPhi anywhere in this study.
Test points: the 8 rules with n ≤ 4 and **all 168 disagreeing states**, 14 (n = 2), 33 (n = 3) and 24 (n = 4) vectors of ε_j (homogeneous controls, graded, weighted-majority switch, k*-switch, random with a fixed seed), η = 0.15, 0.25, 0.45 and the onset probes η*(x; ε⃗) ± 5e-6: **14,136 cheap points**. Cut checks (**every partition scored by PyPhi's `evaluate_partition`**, 365,804 partitions in all; n = 2 rule 1of2, n = 3 rules 1of3 and w211q2, n = 4 rules 1of4 and w3211q3 with 3 voter patterns): **956 points**, all at η = 0.25.

**Short answer.** When each voter has its own reliability, the parts of the derivation that do not involve cuts hold everywhere: the effect side depends on the ε_j only through V_0 = Π(1 − ε_j) and the product Θ = Π ε_j/(1 − ε_j) (the onset depends on Θ only), and the cause the system specifies is the **reliability-weighted majority** (a reliable minority can outvote an unreliable majority). The true minimum over all cuts is negative at all 956 points. **The pre-registered closed form for the weakest cut is right at 942 of 956 cut points but wrong at 14, so H8 and H9 are REFUTED.** Where it holds, the weakest cut severs the hub's links to the **most reliable disagreeing voters** (the opposite of my backlog guess, as pre-registered), and the predicted k* switch (ε_1 = 0.256 for n = 3, 0.2048 for n = 4) happens exactly where predicted. Where it fails, the weakest cut is of another kind: it severs **inputs from voters to the hub** and no link from the hub to a voter (M ≠ ∅, J = ∅), and its negative value comes from the effect side. All 14 failures have a disagreeing voter with ε_j ≥ 0.3 next to much more reliable ones, and in the derived grid (no PyPhi) there is no miss when every disagreeing voter has ε_j < 0.3.

## Scores

**11 of 13 pre-registered hypotheses SUPPORTED, 2 REFUTED (H8, H9); controls C1 and C2 passed.** The hypotheses said "I expect them never to be weakest (a counterexample refutes)" about cuts with M ≠ ∅; such counterexamples occurred.

## What was derived (hypotheses.md has it in full)

- **Effect side**: specified state (a*, s0^n), a* = 1 iff G_λ(P) > 0; ii_e = V_0 · P_a [log2(P_a/f_a) + λ], λ = 1 − log2(1 + Θ). Onset exists iff t(x) = 0 and depends on ε⃗ only through Θ.
- **Cause side**: specified state (c0*, y*), c0* = 1 iff W_1 > W_0 with w_j = ln((1 − ε_j)/ε_j), y* = 1^n if s0 = 1 else 0^n; ii_c = π* log2(2^N π*), π* = π_y/(1 + e^{−D}).
- **Cuts**: φ_c(M, J) = π*[log2(q0/g_c(M)) + Σ_{j∈J} t_j], t_j = ℓ_j = log2(2ε_j) if voter j disagrees with c0*, h_j = log2(2(1 − ε_j)) otherwise; φ_e(M, J) = V_0 P_a [log2(P_a/g_e(M)) + Σ_{j∈J} h_j].
- **Weakest cut (closed form)**: out(S ∪ R), J = the k smallest-t voters (disagreeing voters most reliable first, then agreeing voters least reliable first), k* minimizing π* T_k/((n − k + 1) k); Φ_true = π* T_{k*}.

## Results

- **H1 SUPPORTED.** p(s | c) > 0 for every previous state and `Subsystem` accepted, with no patch, at 14,136 of 14,136 points.
- **H2 SUPPORTED.** Effect state (a*, s0^n) and ii_e = V_0 P_a [log2(P_a/f_a) + λ] at 14,136 of 14,136 points.
- **H3 SUPPORTED.** The derived scan of a*(η) changes sign exactly for the patterns with t(x) = 0, at 2,104 of 2,104 (rule, pattern, vector) combinations.
- **H4 SUPPORTED.** (a) η*(x; ε⃗) equals the onset of the homogeneous vector with the same Θ at 378 of 378 (pattern, vector) pairs, and the full-definition effect argmax (all 2^N next states, no shortcut) switches from (0, s0^n) to (1, s0^n) across η* at 756 of 756 triples. Examples: w211q2, x = 001: 0.435383113 at (0.05, 0.05, 0.05), 0.437322539 at (0.25, 0.25, 0.25), 0.435454579 at the graded (0.02, 0.1, 0.4). (b) PyPhi's effect state is (0, s0^n) at η* − 5e-6 and (1, s0^n) at η* + 5e-6 at 1,512 onset probes. (c) (1, s0^n) at 10,356 points of patterns without an onset.
- **H5 SUPPORTED.** PyPhi's cause state is (c0*, y*) with c0* the reliability-weighted majority, and ii_c = π* log2(2^N π*), at 14,136 of 14,136 points (632 with an exact tie W_1 = W_0). At 1,104 points the weighted and the plain majority differ, and PyPhi follows the weighted one at all 1,104.
- **H6 SUPPORTED.** PyPhi's cause φ and effect φ equal the derived φ_c and φ_e for every partition at 956 of 956 points (max abs error 3.9e-14). So the per-cut formulas are right; what fails is only which cut is weakest.
- **H7 SUPPORTED.** The true minimum is negative at 956 of 956 points.
- **H8 REFUTED.** (a) Derived list (no PyPhi): the minimum equals the closed form at 8,748 of 8,832 (state, vector, η, c0) combinations (84 misses). (b) PyPhi's true minimum equals the closed form (Φ and tie set) at **942 of 956** cut points. The 14 misses (true Φ, closed form):
  - 1of2, hub 1, voters 01 and 10, ε = (0.01, 0.45): −0.047300 vs −0.046922;
  - 1of3, hub 1, voters 010 and 100, ε = (0.45, 0.45, 0.02): −0.031980 vs −0.020948;
  - w211q2, voters 011, ε = (0.4, 0.02, 0.1) and (0.4, 0.1, 0.02): hub 0 −0.077366 vs −0.075196, hub 1 −0.077366 vs −0.057149;
  - w211q2, voters 011, ε = (0.45, 0.45, 0.02): hub 0 −0.043339 vs −0.034913, hub 1 −0.043339 vs −0.026534;
  - 1of4, hub 1, voters 1000, ε = (0.4, 0.2, 0.05, 0.02): −0.045968 vs −0.021369;
  - w3211q3, hub 1, voters 1000, same ε: −0.041082 vs −0.027083; w3211q3, voters 0111, same ε: hub 0 −0.045701 vs −0.042990, hub 1 −0.045701 vs −0.027083.
  At all 14 the weakest cut has M ≠ ∅ and J = ∅, with φ_e < 0 < φ_c (P2, post hoc). At every miss the true minimum lies below the closed-form value.
- **H9 REFUTED.** (T1)–(T3) hold and no cut with M ≠ ∅ is weakest at 942 of 956 points; the 14 misses are the same points as H8b. J is a proper subset of the disagreeing voters at 158 points, and all 158 satisfy (T1)–(T3): where the weakest cut is of the predicted kind, it takes the most reliable disagreeing voters.
- **H10 SUPPORTED.** Weighted-majority switch (b = 9/58 ≈ 0.155172 for n = 3; b ≈ 0.072973 for n = 4): c0* is voter 1's value below b and the opposite above, at 352 of 352 points (δ = ±1e-4, ±1e-6). For w211q2 the weakest cut is J = {2, 3} below b and J = {1} above (4 points each); for 1of4 it is J = {2, 3, 4} below and J = {1} above.
- **H11 SUPPORTED.** k* switch: J = {1} below, J = {1, 2} (n = 3) or {1, 2, 3} (n = 4) above, a 2-cut tie at the switch value, at all 80 switch points; no tie set larger than 1 elsewhere. Φ_true across the switch (δ = −1e-6 → +1e-6), measured vs predicted: 1of3 hub 0 −0.390258 → −0.520339 (jump −0.130081 vs −0.130085); 1of3 hub 1 −0.130086 → −0.173446 (−0.043360 vs −0.043362); w211q2 hub 0 −0.216810 → −0.289077 (−0.072267 vs −0.072270); 1of4 hub 0 −0.374403 → −0.561600 (−0.187197 vs −0.187201); w3211q3 hub 1 −0.099589 → −0.149382 (−0.049793 vs −0.049794).
- **H12 SUPPORTED (descriptive).** PyPhi's `sia` equals the list-order scan that stops at the first non-positive partition at 956 of 956 points. It equals the true minimum at 10 of 956; `sia` − true minimum ranges over [+0.000000, +1.625754]. Not studied here (FS-65 owns the early stop).
- **H13 SUPPORTED.** For the homogeneous vectors the closed form equals #1506's at 928 of 928 combinations.
- **C1, C2 PASS.**

## Post hoc observations (not pre-registered, found after seeing the quick runs)

- **P1.** On the derived list at η = 0.05, 0.15, 0.25, 0.35, 0.45 the closed form of H8 misses at 207 of 22,080 combinations; the minimum over the **union of the cuts with M = ∅ and the cuts with J = ∅** equals the true minimum at 22,080 of 22,080.
- **P2.** At the 14 cut-point misses the weakest cut has M ≠ ∅, J = ∅ and φ_e < 0 < φ_c; the same union equals the true minimum at 956 of 956 cut points.
- **P3.** The smallest ε of the most reliable disagreeing voter over the 207 derived-grid misses is 0.3: 207 of the 6,700 combinations with that ε ≥ 0.3 miss, and 0 of the 15,380 with a smaller one miss.

These suggest a corrected rule, Φ = the smaller of the best M = ∅ cut (the closed form above) and the best J = ∅ cut (effect side), but it is **not tested as a prediction** here; it is the next backlog item.

## Disclosures

- Before writing the hypotheses I read #1506's results, derivation and code; I did not run code for this study before the hypotheses commit. The hypotheses correct my own backlog guess (least reliable → most reliable disagreeing voters) before any run.
- **Runs seen.** Quick runs: three (quick1 and quick2 on rules 1of2 and 1of3, quick3 on 1of2 and w211q2 after I noticed that 1of3 has no pattern with an onset, so H4a/H4b were checked at 0 points in quick1/quick2). The H8/H9 failure was first seen in quick1. I then added the post hoc checks P1 and P2 to the code, and P3 before the second full run. **Full runs: two**, the first (full.log) before P3 was added, the second (full2.log, saved as `results/run_output.txt`) after; the hypothesis scores are identical in both. Neither full run was changed in its scoring.
- The CI check `--quick` prints `QUICK PASS` when every hypothesis except H8, H9 and H12 holds; H8 and H9 are refuted by the full run and are reported as refuted, not hidden. The quick tally line shows `H8 R, H9 R`.
- Quick mode's rule subset was changed from 1of2, 1of3 to 1of2, w211q2 as described above.
- This session was interrupted after the second full run; the results were complete and were reused, nothing was recomputed.
- `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.

## Caveats

- n ≤ 4, monotone threshold rules with f > ½. The cut checks use η = 0.25 only and, for n = 4, 3 of the voter patterns.
- The exact ties W_1 = W_0 (632 cheap points) are evaluated at the state PyPhi picks.
- The failure region (a disagreeing voter with ε_j ≥ 0.3 beside much more reliable voters) is described from the tested vectors only.
