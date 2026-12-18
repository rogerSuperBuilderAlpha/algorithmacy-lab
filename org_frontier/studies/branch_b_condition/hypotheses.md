# branch_b_condition — hypotheses (committed before any code)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). Run with --jobs 2 at most.

## Disclosure of what I looked at before writing this

- #1518 (mine, unmerged; this study does not edit it and carries its own copies of the code it needs): the two-branch rule (Φ is the φ of the branch with the smaller normalized value; branch A = #1511's closed form, branch B = the cuts out(M) that sever only inputs from a set M of voters to the hub). It matched PyPhi's true minimum at 1,782 of 1,782 cut points and 24,580 of 24,580 derived combinations. Its H6 (B wins only if the smallest ε_j among the disagreeing voters is at least 0.25) was refuted by one vector, 2of4, hub 1, voters 0010, ε = (0.01, 0.01, 0.22, 0.005), at η = 0.15 and 0.25.
- I ran no code for this study before this commit and no probe computation. All formulas below were derived by hand from #1518's.
- Scope: n ≤ 4, the 8 monotone threshold rules with f > ½, every ε_j in (0, ½), the 168 disagreeing states. Not touched: rules with f ≤ ½ and f ≤ ½ slopes, dummy tables, six voters. sia is reported next to the true minimum and scored only as a rule (FS-65 owns the early stop).

## Model and notation (as #1511 and #1518)

Hub S and n voters. S' reads the voters through independent flips of probability η; voter j' is S flipped with probability ε_j. V_0 = Π(1 − ε_j); Θ = Π ε_j/(1 − ε_j); λ = 1 − log2(1 + Θ). Effect state (a*, s0^n), a* = 1 iff G_λ(P) > 0, P_a, f_a as in #1511. Cause state (c0*, y*): c0* = 1 iff W_1 > W_0 with w_j = ln((1 − ε_j)/ε_j), D = |W_1 − W_0|, π* = π_y/(1 + e^{−D}), where π_y = q0/(2^n f_{s0}) depends on the rule, s0 and η only. t_j = ℓ_j = log2(2ε_j) if x_j ≠ c0*, else h_j = log2(2(1 − ε_j)).

## Derivation

**The two normalized values.** Branch A (#1511): a_val = π* · A with

  A(ε⃗; c0) = min over k = 1..n of T_k / ((n − k + 1) k),  T_k = the sum of the k smallest t_j.

(Every φ of a branch-A cut is min(φ_c, φ_e) with φ_e > 0, so where a_val < 0 it equals the cause value π* T_k.) Branch B (#1518): b_val = V_0 · β*_a with

  β*_a = min over the M with φ_e(M, ∅) < 0 of P_a log2(P_a/ḡ_a(M)) / (m(n + 1 − m)),

which contains no ε_j (ε⃗ enters only through a = a*(Θ)).

**The condition as one equation.** Put κ_a = β*_a / π_y. κ_a depends on (rule, s0, x, η, a) only, not on ε⃗. Then b_val = V_0 β*_a = π* · K with

  K(ε⃗) = κ_a · V_0 · (1 + e^{−D}),

so comparing b_val with a_val is comparing K with A, both multiplied by the same π* > 0:

  **branch B wins ⇔ A − K > τ;  branch A wins ⇔ A − K < −τ;  tie otherwise**,  τ = 10^{−12}/π*

(the #1518 tie tolerance 1e-12 on normalized values). The boundary is the single equation **A(ε⃗) = κ_a V_0 (1 + e^{−D})**: the branch-A sum on the left, V_0 and the cause-side weight 1 + e^{−D} times an ε-free constant on the right. Both sides are negative at every disagreeing state (T_1 = ℓ_min < 0; κ_a < 0 because β*_a < 0, #1518 H3d).

**Bounds in terms of the most reliable disagreeing voter.** Let ℓ_min = log2(2 ε_D) with ε_D the smallest ε_j among the voters with x_j ≠ c0*. Since T_1 = ℓ_min, A ≤ ℓ_min/n; since every t_j ≥ ℓ_min, T_k ≥ k ℓ_min and A ≥ ℓ_min. Hence

  - sufficient: ℓ_min − K > τ ⇒ B wins, i.e. **ε_D > ½ · 2^{K+τ} ⇒ B wins**;
  - necessary: B wins ⇒ ℓ_min > n(K + τ), i.e. **B wins ⇒ ε_D > ½ · 2^{n(K+τ)}**.

These are per-state thresholds on ε_D; K itself depends on ε⃗ through V_0 and D, so there is no single ε_D threshold for all states. This is why #1518's H6 (one fixed threshold 0.25) could fail.

## Test points

Fresh ε vectors, none in #1511's or #1518's lists (the code asserts this against copies of both lists; random ones with seed 20261215):
- n = 2: one voter at 0.18, 0.2, 0.23, 0.26 or 0.33 beside 0.0001 to 0.008 (both orders, 10 vectors); 6 random.
- n = 3: **near-0.22 vectors**: one voter at 0.18, 0.2, 0.21 or 0.23 at each of the 3 positions beside (0.001, 0.002) or (0.005, 0.03) (24 vectors); 2 with two unreliable voters; 8 random.
- n = 4: near-0.22 vectors: one voter at 0.18, 0.2, 0.21 or 0.23 at each of the 4 positions beside (0.01, 0.01, 0.005) (the neighbourhood of #1518's counterexample) or (0.001, 0.002, 0.003) (32 vectors); 5 random.
- **e-families**: one voter ε_1 = e beside fresh small others ((0.0002) for n = 2; (0.002, 0.004) for n = 3; (0.002, 0.003, 0.004) for n = 4), x = voter 1 against the rest, both hub values, η = 0.25, rules 1of2, 1of3, w211q2, 1of4, 2of4, w3211q3; the roots e* of A − K are solved from the formulas by bisection.
- **s-families** (new direction): the dissenting voter 1 fixed at ε_1 ∈ {0.18, 0.2, 0.22, 0.24}, every other voter at a common s, s scanned over [0.0005, 0.3]; same rules, patterns and hub values; roots s* of A − K solved from the formulas.
Checks: *cheap* (PyPhi system_intrinsic_information, all 8 rules, all 168 disagreeing states, all fresh vectors, η = 0.25, 0.45); *cut* (**every partition scored by PyPhi's evaluate_partition**, true minimum by (normalized φ, −φ) with PyPhi's tie rule, sia beside it): n = 2 (1of2, all states), n = 3 (1of3, w211q2, all 6 voter patterns), n = 4 (1of4, 2of4, w3211q3, three patterns per vector chosen around the unreliable voter), η = 0.25, plus every family root at δ = −1e-4, −1e-6, 0, +1e-6, +1e-4; *derived* (arithmetic over the derived partition list of #1518, no PyPhi): all 168 states, all fresh vectors, η = 0.05, 0.15, 0.25, 0.35, 0.45, both c0 at a cause tie. Tolerances: 1e-9 absolute for ii and φ; τ as above for the condition; 1e-12 for equality of ε-free constants.

## Hypotheses (SUPPORTED only if it holds at every point of its set; otherwise REFUTED and I report where)

- **H1 (formulas on fresh vectors).** At every cheap point p(s | c) > 0, Subsystem is accepted with no patch, PyPhi's effect state and ii_e and cause state and ii_c equal the formulas above (≤ 1e-9); and at every cut point PyPhi's cause and effect φ equal the derived φ_c and φ_e for every partition (≤ 1e-9).
- **H2 (κ is ε-free).** In the derived grid, β*_a / π_y is the same for all fresh vectors within every (rule, s0, x, η, a) group (≤ 1e-12); at the cut points, PyPhi's φ of out(M*) divided by V_0 π_y is the same across the vectors of a group (≤ 1e-9).
- **H3 (the condition; main).** (a) In the derived grid, the winner given by the sign of A − K (B, A or tie) equals the winner of the minimum of the derived partition list at every (state, vector, η, c0), and the Φ it implies (the φ of the winning branch, the larger at a tie) equals the minimum's Φ. (b) At every cut point PyPhi's true weakest-cut set consists of branch-B cuts exactly when A − K > τ, of branch-A cuts exactly when A − K < −τ, and of both at a tie, with Φ_true equal to the implied Φ (≤ 1e-9).
- **H4 (the bounds).** At every derived combination: if ε_D > ½ · 2^{K+τ} then B wins; and if B wins then ε_D > ½ · 2^{n(K+τ)}. Reported alongside: how many combinations fall between the two bounds (where only the full equation decides).
- **H5 (the boundary in two directions).** For every e-family and every s-family root found by the formulas, PyPhi's weakest cut is of the branch the sign of A − K gives at δ = ±1e-4 and ±1e-6, contains both branches at δ = 0, and Φ_true changes across the root (δ = −1e-6 → +1e-6) by the predicted amount within 1e-4.
- **H6 (no fixed ε_D threshold at 0.22).** On the fresh derived grid, branch B wins at some combination whose ε_D is at most 0.21.
- **H7 (sia, descriptive).** PyPhi's sia equals the scan of the partitions in PyPhi's list order that keeps the smallest (normalized φ, −φ) and stops after the first partition whose φ is not positive by PyPhi's is_positive, at every cut point. Scored as a rule; I report sia beside the true minimum and make no claim that the stop is right.

## Controls (a failed C1 or C2 stops the run; C3 is not in the tally)

- **C1.** The TPM builder equals input_tpm at ε = 0, and its voter and hub columns are the derived ones.
- **C2.** The derived ordered partition list equals PyPhi's as a sequence for N = 3, 4, 5.
- **C3 (replay).** The roots of A − K for #1518's 32 crossing families equal #1518's e* (≤ 1e-9), and at #1518's counterexample (2of4, hub 1, x = 0010, ε = (0.01, 0.01, 0.22, 0.005), η = 0.15 and 0.25) A − K > τ and ε_D = 0.22 exceeds the necessary bound ½ · 2^{n(K+τ)}. Not evidence (I knew these points).

## What would change my mind

A single derived combination or cut point where the sign of A − K gives the wrong winner refutes H3; then the reduction of b_val to π* K, or A as the branch-A value, is wrong somewhere, and I report where. If H6 fails, a fixed threshold on ε_D somewhere in (0.21, 0.22] is not ruled out by these vectors.
