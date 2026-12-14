# weakest_cut_branches — hypotheses (committed before any code of this study)

Follow-up to #1511 (per-voter reliability, unmerged). #1511 found that the weakest cut is not always the one my closed form gave: at 14 of 956 cut points it was a cut that severs **voter-to-hub inputs only**. This study derives that second branch in closed form, pre-registers Φ as the minimum of the two branches, and tests the rule on ε vectors not used in #1511. Exact IIT 4.0, PyPhi pin `b78d0e342` (1.2.1.dev1470+gb78d0e342, **stub `graphillion`**, to be disclosed in FINDINGS). No code of this study exists when this file is committed.

## Disclosure of what I looked at before writing this

- #1511's results, derivation and code (mine, unmerged, so this study carries its own copies of what it needs), including its post hoc observations: that the union of the cuts with no voter-to-hub input severed (M = ∅) and the cuts with no hub-to-voter link severed (J = ∅) contained the true minimum at every point, and that all 14 misses had a disagreeing voter with ε_j ≥ 0.3 (smallest 0.3 over the 207 derived-grid misses). I knew these when choosing the claims below; they are therefore **not** counted as evidence for the claims, which are tested only on **new vectors** (listed in the code and printed in the output; the code asserts that none of them is in #1511's lists). The replay of the 14 #1511 miss points is reported separately as control C3 and is not part of the tally.
- All formulas below were derived by hand. I ran no code for this study before this commit, and no probe computation.
- Scope: n ≤ 4, monotone threshold rules with f > ½ (the 8 rules of #1506/#1511), every ε_j in (0, ½), disagreeing states only (168 states). Not touched: dummy tables, rules with f ≤ ½ (FS-68), f ≤ ½ slopes, six voters. `sia` is reported next to the true minimum and scored only as a rule (FS-65 owns the early stop).

## Model and notation (as #1511)

Hub S (node 0), n voters, N = n + 1. S' = 1 with probability P(x; η): the rule t applied to the voters x read through independent flips of probability η, so P(x; η) = Σ_z t(z) Π_j η^[z_j≠x_j] (1−η)^[z_j=x_j]. voter_j' = S flipped with probability ε_j, independently. State s = (s0, x). f = share of 1s of t (> ½ for all 8 rules). a = the specified effect hub value, P_1 = P, P_0 = 1 − P, f_1 = f, f_0 = 1 − f. V_0 = Π(1−ε_j), Θ = Π ε_j/(1−ε_j), λ = 1 − log2(1+Θ). π*, c0* (the reliability-weighted majority), y*, q0 = P_{s0}(y*), ℓ_j = log2(2ε_j), h_j = log2(2(1−ε_j)), t_j (= ℓ_j if x_j ≠ c0*, else h_j), M, J, nsev: all as in #1511's hypotheses.md.

## Derivation

**Which cuts there are.** A system partition is an ordered set partition (P_1, …, P_k) of the N nodes; it severs every edge from an earlier part to a later part (this is the list #1511's control C2 matched to PyPhi's as a sequence, N = 3, 4, 5; C2 is repeated here). For S in part P_s: M = voters in parts before P_s (their edge to S is severed), J = voters in parts after P_s (S's edge to them is severed), nsev = Σ_{i<j} |P_i||P_j|.

**Branch A (J ≠ ∅, M = ∅).** #1511's closed form: the cuts out(S ∪ R), J = the k smallest-t voters, k* minimizing π* T_k/((n−k+1)k); normalized value a_val = π* T_{k*}/((n−k*+1)k*), Φ_A = π* T_{k*}, with the tie set of #1511.

**Branch B (J = ∅, M ≠ ∅).** J = ∅ means no part after S's part, so every voter outside S's part is in an earlier part and in M. For fixed M with m = |M| the fewest severed edges is m(N−m) = m(n+1−m), reached by exactly one cut: the two-part partition (M | everything else), the cut out(M) (splitting M into several parts only adds severed pairs). For this cut:
- φ_c(M, ∅) = π* log2(q0/g_c(M)) **≥ 0**: g_c(M) is the probability of S's value s0 when the voters in M are averaged and the others are y*; y* = 1^n (s0 = 1) or 0^n (s0 = 0) maximizes the probability of s0 and the rule is monotone, so averaging cannot increase it.
- φ_e(M, ∅) = V_0 P_a log2(P_a / ḡ_a(M)), with the closed form ḡ_1(M) = Σ_z t(z) 2^{−m} Π_{j∉M} η^[z_j≠x_j] (1−η)^[z_j=x_j] (a severed voter-to-hub input is a fair coin to the hub), ḡ_0 = 1 − ḡ_1, and ḡ_a(∅) = P_a.
- Hence φ(M, ∅) = min(φ_c, φ_e) = φ_e(M, ∅) whenever φ_e(M, ∅) < 0, and the branch is relevant only through its negative values. **φ_e(M, ∅) < 0 for M = {j} whenever x_j ≠ a**: ḡ_a({j}) = ½[P_a(x) + P_a(x with x_j flipped)] and the flipped state agrees with a at voter j, so P_a rises strictly (every voter is pivotal, η < ½). At a disagreeing state some voter has x_j ≠ a, so **branch B always has a negative value**.
- Normalized: B(M) = V_0 · β(M) with β(M) = P_a log2(P_a/ḡ_a(M)) / (m(n+1−m)). **β does not contain any ε_j**: M*, its tie set and b_val = V_0 · min_M β(M) (over the M with β < 0) depend on ε⃗ only through the factor V_0 and through a (which depends on ε⃗ only via Θ).

**The two-branch rule.** Φ_true = the φ of the branch with the smaller **normalized** value (a_val vs b_val); if |a_val − b_val| ≤ 1e-12 both branches tie and Φ_true is the larger of the two φ (PyPhi's tie rule, as in #1511); the weakest-cut set is the winner's cuts (A: out(S ∪ R) with the J sets of the sorted rule; B: out(M) for the minimizing M), or both sets at a tie. Cuts with both M ≠ ∅ and J ≠ ∅ ("mixed") are never weakest. Note that comparing raw φ instead of normalized φ would choose differently at some points; the rule is on normalized values.

**Crossing.** For a family with one unreliable voter ε_1 = e and the others small, a_val(e) → 0 as e → ½ (ℓ_1 → 0) while b_val stays negative, so B wins near ½ and A wins at small e; where a_val(e) = b_val(e) the winner changes. The crossing e* is solved from the formulas alone (bisection to 1e-15, no PyPhi) and PyPhi is tested at e* ± 1e-4, ± 1e-6 and e*.

## Test points

New ε vectors (code: `derive.vectors`, seed 20261214 for the random ones; none in #1511's lists):
- n = 2: one voter 0.3–0.49 beside 0.0005–0.02 (10 vectors, both orders), 4 mid vectors (0.15–0.25 beside 0.005–0.01), 6 random.
- n = 3: **danger** vectors: one voter at 0.3, 0.4 or 0.49 at each of the 3 positions beside the pairs (0.001, 0.01), (0.01, 0.05), (0.02, 0.02) (27 vectors); 4 with two unreliable voters; 5 mid vectors (one voter at 0.15–0.28); 8 random.
- n = 4: danger vectors: one voter at 0.3 or 0.45 at each of the 4 positions beside (0.001, 0.01, 0.05) or (0.02, 0.02, 0.02) (16 vectors); 3 with two unreliable voters; 3 mid; 5 random.
- Crossing families (solved in code): one unreliable voter ε_1 = e beside small others, at x = lone dissenter (n = 2, 3, 4), both hub values, η = 0.25, rules 1of2, 1of3, w211q2, 1of4, w3211q3.
Three kinds of check, as #1511: *cheap* (PyPhi `system_intrinsic_information`: all 8 rules, all 168 disagreeing states, all new vectors of that n, η = 0.25, 0.45); *cut* (**every partition scored by PyPhi's `evaluate_partition`**, true minimum by (normalized φ, −φ), `sia` beside it): n = 2 (1of2, all states), n = 3 (1of3, w211q2, all 6 voter patterns), n = 4 (1of4, 2of4, w3211q3, three patterns per vector chosen around the unreliable voter), η = 0.25; *derived* (arithmetic over the derived partition list, no PyPhi): all 168 states, all new vectors, η = 0.05, 0.15, 0.25, 0.35, 0.45, both c0 at a tie. Tolerance 1e-9 (absolute) for ii and φ; ties in normalized φ within 1e-12.

## Hypotheses (SUPPORTED only if it holds at every point of its set; otherwise REFUTED and I report where)

- **H1 (effect and cause side, new vectors).** At every cheap point p(s | c) > 0 for all c, `Subsystem` is accepted with no patch, PyPhi's effect state is (a*, s0^n) with ii_e = V_0 P_a [log2(P_a/f_a) + λ], and its cause state is (c0*, y*) with c0* the reliability-weighted majority and ii_c = π* log2(2^N π*) (≤ 1e-9).
- **H2 (per-cut formulas).** At every cut point, for every partition, PyPhi's cause φ equals φ_c(M, J) and its effect φ equals φ_e(M, J) (≤ 1e-9).
- **H3 (structure of branch B, derived list, no PyPhi, all 168 states × all new vectors × the five η).** (a) For N = 3, 4, 5 and every non-empty M of voters the list has exactly one cut with voter-to-hub set M, J = ∅ and the minimum nsev, which is m(n+1−m) and is out(M). (b) φ_c(M, ∅) ≥ 0 for every M. (c) The closed form ḡ_a(M) equals the derived g_e(M) (≤ 1e-12) for every M. (d) b_val < 0 (some M has φ_e(M, ∅) < 0), for every state.
- **H4 (ε-independence of branch B).** For every (rule, s0, x, η, a) group, the minimizing M* (as a tie set) and b_val/V_0 are the same for all new vectors (≤ 1e-12), in the derived grid; and at the cut points PyPhi's φ of the cut out(M*) divided by V_0 is the same across the vectors of a group (≤ 1e-9).
- **H5 (the two-branch rule; main).** (a) In the derived grid the minimum of the derived partition list equals the two-branch rule (Φ_true and the tie set of cuts) at every (state, vector, η, c0). (b) At every cut point **PyPhi's true minimum equals the rule: same Φ_true, same tie set of cuts, hence the same winning branch**, with no mixed cut in the tie set. Reported alongside: how often each branch wins (the design check requires both branches to win at some cut points) and at how many points raw φ would have chosen the other branch.
- **H6 (where branch B wins).** In the derived grid, branch B wins (b_val < a_val − 1e-12) only if the smallest ε_j among the disagreeing voters (x_j ≠ c0*) is at least 0.25.
- **H7 (the crossing).** For every crossing family PyPhi's weakest cut is a branch-A cut at e* − 1e-4 and e* − 1e-6 and a branch-B cut at e* + 1e-6 and e* + 1e-4 (or the reverse if the formulas say the crossing runs the other way); at e* the tie set contains the cuts of both branches and Φ_true is the larger of the two φ; and Φ_true across the crossing (e* + 1e-6 vs e* − 1e-6) changes by φ_B − φ_A of the formulas, within 1e-4.
- **H8 (sia, descriptive).** I report PyPhi's `sia` Φ beside the true minimum. Predicted (from #1500/#1506/#1511, not a new question): `sia` equals the scan of the partitions in PyPhi's list order that keeps the smallest (normalized φ, −φ) and stops after the first partition whose φ is not positive by PyPhi's `is_positive`. Scored as a rule; no claim that the stop is right.

## Controls (a failed C1 or C2 stops the run)

- **C1.** The TPM builder at ε⃗ = 0 equals `input_tpm` (exact); for a heterogeneous vector the voter columns are ε_j or 1 − ε_j by the hub bit and the hub column equals the derived P(x; η).
- **C2.** The derived ordered partition list equals PyPhi's as a sequence for N = 3, 4, 5.
- **C3 (replay, not in the tally).** The rule is applied to the 14 #1511 cut points where the old closed form failed (same rules, states, vectors, η = 0.25) and compared with PyPhi's true minimum there. They are not independent evidence (I had seen them).

## What would change my mind

H5(b) can fail where a mixed cut (M ≠ ∅ and J ≠ ∅) competes: I argued only that its φ_c is at least that of the J-only cut and its φ_e at least that of the M-only cut, not that its normalized value is, since mixed cuts sever a different number of edges. H6's threshold 0.25 is a guess (below the 0.3 seen in #1511's data) and fails if B ever wins with a more reliable disagreeing voter, for instance when all the other voters are also unreliable and V_0, π* are small. The exact tie at e* depends on PyPhi's rounding. A failure of H2 would mean the per-cut formulas are wrong, and H5 with them.
