# voter_reliability — hypotheses (committed before any code of this study)

Study of the noisy-voter hub network (#1506) when **each voter j has its own flip probability ε_j**. Exact IIT 4.0, PyPhi pin `b78d0e342` (1.2.1.dev1470+gb78d0e342, **stub `graphillion`**, to be disclosed in FINDINGS). No code of this study exists when this file is committed.

## Disclosure of what I looked at before writing this

- #1506's results, derivation and code (mine; #1506 is not merged, so this study carries its own copies of what it needs). I did not run any code for this study before this commit. All formulas below were derived by hand.
- **A correction to my own backlog note.** #1506's BACKLOG said "I expect the weakest cut to target the least reliable disagreeing voters". The derivation below says the opposite: **the most reliable disagreeing voters** (the voter the hub would most surely have copied, but did not, is the one a cut explains best). That is the pre-registered prediction.
- Scope: n ≤ 4, monotone threshold rules with f > ½ (the 8 rules of #1506); every ε_j in (0, ½). Not touched: dummy-voter tables, rules with f ≤ ½ (FS-68), the 0…0 slope work, six voters. `sia` is reported next to the true minimum, not studied (FS-65 owns the early stop).

## Model and notation

Hub S (node 0), n voters; S' = 1 with probability P(x; η) (the voters x read through independent flips of probability η; #1502/#1506); **voter_j' = S flipped with probability ε_j**, independently. State s = (s0, x). f = share of 1s of the rule (> ½ for all 8 rules), P = P(x; η), P_1 = P, P_0 = 1 − P, f_1 = f, f_0 = 1 − f; t(x) = the rule's value at x.
Per voter: θ_j = ε_j/(1 − ε_j), h_j = log2(2(1 − ε_j)) (> 0), ℓ_j = log2(2ε_j) (< 0), reliability weight w_j = ln((1 − ε_j)/ε_j) (> 0, larger = more reliable).
Totals: Θ = Π_j θ_j, V_0 = Π_j (1 − ε_j), **λ(ε⃗) = 1 − log2(1 + Θ)**; G_λ(p) = p[log2(p/f) + λ] − (1 − p)[log2((1 − p)/(1 − f)) + λ].
W_c = Σ_{j: x_j = c} w_j (c = 0, 1), D = |W_1 − W_0|.
For a cut: M = voters whose input to S is severed (cm[i][0] = 1), J = voters whose input from S is severed (cm[0][j] = 1), nsev = severed entries of the cut matrix.

## Derivation

**Effect side.** p(s' | s) = P_{a'}(x) · V(v' | s0), V(v' | c0) = Π_j B_j(v'_j | c0), B_j(v | c0) = 1 − ε_j if v = c0 else ε_j. The unconstrained forward effect repertoire is the joint mean over all 2^N current states, U(s') = f_{a'} · ½[V(v' | 0) + V(v' | 1)] (#1506). With ρ(v') = V(v' | 1 − s0)/V(v' | s0) = Π_j θ_j^{±1} (+1 where v'_j = s0, −1 where not):
ii_e(a', v') = P_{a'} V(v' | s0) [log2(P_{a'}/f_{a'}) + log2(2/(1 + ρ(v')))].
Each θ_j < 1 and each 1 − ε_j > ε_j, so V(v' | s0) ≤ V_0 and ρ(v') ≥ Θ, with equality at v' = s0^n, whatever the ε_j are; so the argument of #1506 (both factors fall together) goes through:
- **specified effect state (a*, s0^n)**, a* = 1 iff G_λ(P) > 0;
- **ii_e = V_0 · P_a [log2(P_a/f_a) + λ(ε⃗)]**, V_0 = Π_j (1 − ε_j), λ = 1 − log2(1 + Π_j θ_j).
- **Onset.** Exists iff t(x) = 0 (monotone rules, f > ½), at η*(x; ε⃗) solving G_λ(P(x; η*)) = 0. **ε⃗ enters only through the product Θ = Π_j θ_j**: two vectors (any order of the same values, or different values) with the same Θ have the same onset, equal to that of the homogeneous vector with every θ_j = Θ^{1/n}. ii_e does depend on V_0 separately.

**Cause side.** p(s | c) = P_{s0}(y) · β_{c0}(x), β_{c0}(x) = Π_j B_j(x_j | c0). The cause repertoire factorizes: π(c0, y) = [P_{s0}(y)/(2^n f_{s0})] · [β_{c0}/(β_0 + β_1)], and β_1/β_0 = exp(W_1 − W_0).
- **specified cause state (c0*, y*)**, y* = 1^n if s0 = 1 else 0^n; **c0* = the reliability-weighted majority: c0* = 1 iff W_1 > W_0** (a tie only if W_1 = W_0). A reliable minority can outvote an unreliable majority; for ε_j all equal it is the plain majority of #1506.
- π* = π_y / (1 + e^{−D}), π_y = P_{s0}(y*; η)/(2^n f_{s0}); **ii_c = π* log2(2^N π*)**.

**Cuts.** As in #1506, with the per-voter factors: for the cut (M, J) and the cause state (c0*, y*),
- φ_c(M, J) = π* [ log2(P_{s0}(y*)/g_c(M)) + Σ_{j ∈ J} t_j ], t_j = ℓ_j if x_j ≠ c0* ("disagrees with the specified cause"), t_j = h_j if x_j = c0*;
- φ_e(M, J) = V_0 P_a [ log2(P_a/g_e(M)) + Σ_{j ∈ J} h_j ] (always > 0 for M = ∅, J ≠ ∅);
- φ = min(φ_c, φ_e), normalized φ/nsev; weakest = smallest (normalized φ, −φ).
A disagreeing voter (x_j ≠ c0*) always exists at a disagreeing state, so Φ_true < 0 everywhere.

**Weakest cut, closed form.** The cuts with M = ∅ are out(S ∪ R): the part S ∪ R cut outward, R any set of voters, J = voters ∖ R, k = |J| ≥ 1, nsev = (n − k + 1) k. For a given k the value φ_c = π* Σ_{J} t_j is smallest when J is **the k voters with the smallest t_j**. Sorting: all disagreeing voters first, **most reliable first** (ℓ_j rises with ε_j), then agreeing voters, **least reliable first** (h_j falls as ε_j rises). With T_k = the sum of the k smallest t_j and k* = the k that minimizes π* T_k/((n − k + 1) k):
- **Φ_true = π* T_{k*}**; the weakest cut is out(S ∪ R*) with J* the k* smallest-t voters (ties between voters with equal t_j give several cuts: the tie set).
- Corollaries I score separately, on PyPhi's weakest cut(s), with D = the voters with x_j ≠ c0* (PyPhi's c0*): (T1) J contains a most reliable voter of D; (T2) if J contains a voter outside D, then D ⊆ J; (T3) J ∩ D consists of the |J ∩ D| most reliable voters of D, and J ∩ (voters ∖ D) of the least reliable of those (up to ties).
- Cuts with M ≠ ∅ add non-negative terms to φ_c and sever more; I expect them never to be weakest (a counterexample refutes).
For all ε_j equal this is #1506's closed form.

## Test points

ε⃗ sets (every ε_j in (0, ½)); n = 2, 3, 4; the full lists are in the code and printed in the output:
- **Homogeneous controls** (all ε_j equal: 0.05, 0.25).
- **Graded vectors**: spread of reliabilities (e.g. (0.02, 0.1, 0.4) in all 6 orders for n = 3; four orders of (0.02, 0.05, 0.2, 0.4) for n = 4; (1e-6, 0.2, 0.4); (0.01, 0.01, 0.3, 0.3) and its reverse).
- **Weighted-majority switch** (risky): n = 3 and 4, x = (1, 0, …, 0): voter 1 with ε_1 = b ± 1e-4 and b ± 1e-6, the others 0.3, where b is the ε_1 at which w_1 equals the sum of the others' weights (b = 9/58 ≈ 0.1552 for n = 3). Below b voter 1 outvotes the others (c0* = 1), above it the plain majority wins (c0* = 0), though the plain majority is 0 throughout.
- **Switch of the weakest cut** (risky; found while planning the tests, by hand): the value of the cut with k severed hub links is π* T_k/((n − k + 1) k). For n = 3 with voters 1, 2 disagreeing with a very reliable voter 3 (ε_3 = 0.01) and ε_2 = 0.4, k* = 1 (J = {1}) iff ℓ_1 < 3 ℓ_2, i.e. ε_1 < 4 ε_2³ = 0.256, and k* = 2 (J = {1, 2}) above it; at ε_1 = 0.256 the two cuts tie (computed in floating point, so a rounding-level tie). For n = 4 with voters 1, 2, 3 disagreeing with a very reliable voter 4 (ε_4 = 0.01) and ε_2 = ε_3 = 0.4, k* = 1 iff ℓ_1 < 4 ℓ_2, i.e. ε_1 < 8 ε_2⁴ = 0.2048, and k* = 3 above it. Vectors ε_1 = switch ± 1e-4, ± 1e-6 and the switch value itself, at x = (0, 0, 1) and (1, 1, 0) (n = 3), x = (0, 0, 0, 1) and (1, 1, 1, 0) (n = 4). Note that homogeneous vectors never give a tie set larger than 1 or a partial J (k* = |D| or n), so ties only appear at these switches.
- **Equal-Θ pairs** (risky, onset): each graded vector against the homogeneous vector with the same Θ.
- **Random vectors**: a fixed seed, ε_j log-uniform in [0.005, 0.45], n = 3 and 4.
Three kinds of check:
- *Cheap* (PyPhi `system_intrinsic_information`, every partition not scored): all 8 rules, all 168 disagreeing states (s0 = 0, 1), a set of vectors per n, η = 0.15, 0.25, 0.45, plus the onset probes η*(x; ε⃗) ± 5e-6.
- *Cut* (**every partition scored by PyPhi's `evaluate_partition`**, true minimum by (normalized φ, −φ), and PyPhi's `sia` beside it): n = 2 (1of2), n = 3 (1of3, w211q2), n = 4 (1of4, w3211q3, a subset of x), on the vectors above.
- *Derived* (pure arithmetic over the derived partition list, no PyPhi): all 168 states, all vectors, both c0 at a tie.
Tolerance 1e-9 (absolute) for ii and φ; ties in normalized φ within 1e-12.

## Hypotheses (SUPPORTED only if it holds at every point of its set; otherwise REFUTED and I report where)

- **H1.** At every cheap point p(s | c) > 0 for all previous states c (from PyPhi's TPM) and `pyphi.Subsystem` is accepted with no patch.
- **H2 (effect state and ii_e).** PyPhi's specified effect state is (a*, s0^n) and ii_e = Π(1 − ε_j) · P_a [log2(P_a/f_a) + 1 − log2(1 + Πθ_j)] (≤ 1e-9) at every cheap point.
- **H3 (onset iff t(x) = 0).** For every vector the derived scan of a*(η) over η ∈ (0, ½) changes sign exactly for the patterns with t(x) = 0.
- **H4 (onset depends on Θ only).** (a) For every vector and every pattern with an onset, η*(x; ε⃗) equals the onset of the homogeneous vector with the same Θ (|Δ| < 1e-11), and is the same for all orders of the same values; (b) at every onset probe PyPhi's effect state is (0, s0^n) at η* − 5e-6 and (1, s0^n) at η* + 5e-6, with η* the one from (a); (c) at points of patterns without an onset it is (1, s0^n).
- **H5 (cause state: reliability-weighted majority).** PyPhi's specified cause state is (c0*, y*) with c0* = 1 iff W_1 > W_0 (either value at an exact tie), and ii_c = π* log2(2^N π*) with π* = π_y/(1 + e^{−D}) (≤ 1e-9) at every cheap point; and among the cheap points there are some where the weighted and the plain majority differ (design check, must be > 0), at all of which PyPhi follows the weighted one.
- **H6 (per-cut derivation).** For every partition at every cut point, PyPhi's cause φ equals φ_c(M, J) and its effect φ equals φ_e(M, J) (≤ 1e-9), using PyPhi's own specified states.
- **H7 (sign).** The true minimum over all cuts is negative at every cut point.
- **H8 (weakest cut, closed form).** (a) At every derived-grid combination the derived list's minimum has Φ = π* T_{k*} and its tie set equals the cuts of the sorted rule; (b) at every cut point PyPhi's true minimum equals the same value and cut set.
- **H9 (who is targeted).** (T1), (T2), (T3) hold for PyPhi's weakest cut(s) at every cut point; and the design check that there are cut points where J is a proper subset of D (so the targeting is not trivial), at all of which J consists of the most reliable voters of D (the opposite of my backlog guess).
- **H10 (the switch).** At the weighted-majority switch vectors PyPhi's specified c0* is 1 for ε_1 = b − 1e-4 and b − 1e-6, 0 for b + 1e-6 and b + 1e-4, for both hub values and both rules; and the weakest cut's J changes accordingly (covered by H8 at those points).
- **H11 (the k* switch).** At the switch vectors of the previous section PyPhi's weakest cut is J = {1} below the switch and J = {1, 2} (n = 3) or {1, 2, 3} (n = 4) above it, at ±1e-4 and ±1e-6, for both hub values and both x; at the switch value itself PyPhi's tie set has 2 cuts (both) and Φ_true is the larger of the two φ (J = {1}); and Φ_true falls across the switch by π* ℓ_2 (n = 3) or π*(ℓ_2 + ℓ_3) (n = 4), within 1e-4, between ε_1 = switch − 1e-6 and switch + 1e-6. Everywhere else in the cut sets the tie set has 1 cut.
- **H12 (sia, descriptive).** I report PyPhi's `sia` Φ and cut beside the true minimum; predicted (from #1500/#1506, not a new question): `sia` equals the scan of the partitions in PyPhi's list order that keeps the smallest (normalized φ, −φ) and stops after the first partition whose φ is not positive by PyPhi's `is_positive`. Scored as a rule; no claim that the stop is right.
- **H13 (the homogeneous control inside the heterogeneous formulas).** For the homogeneous vectors the closed form equals #1506's (Φ = π*[μℓ + (n − r* − μ)h], the same tie set) at every derived-grid combination.

## Controls (a failed control stops the run)

- **C1.** The TPM builder at ε⃗ = 0 equals `input_tpm` (exact array equality); for a heterogeneous vector the voter columns are ε_j or 1 − ε_j by the hub bit and the hub column equals the derived P(x; η).
- **C2.** The derived ordered partition list equals PyPhi's as a sequence for N = 3, 4, 5.

## What would change my mind

If H6 fails the derived cut terms are wrong and H8/H9 fail with it. H8(b) may fail where an M ≠ ∅ cut competes (large ε_j near ½ mixed with tiny ones); I expect not but have not computed it. The exact-tie cases (W_1 = W_0, δ = 0) depend on how PyPhi breaks ties by rounding; I evaluate at the state it picks.
