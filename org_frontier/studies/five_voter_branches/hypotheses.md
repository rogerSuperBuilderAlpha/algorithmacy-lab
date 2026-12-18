# five_voter_branches — hypotheses (committed before any code)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## Disclosure

- I wrote #1518 (two-branch rule) and #1523 (the condition A > κ_a V_0 (1 + e^{−D})), both unmerged and not edited here; this study carries its own copies of the code. Both were tested only for n ≤ 4 (N ≤ 5). I ran no code for this study before this commit.
- Scope: **n = 5 voters (N = 6)** only; monotone threshold rules with f > ½; ε_j in (0, ½); disagreeing states only. Not touched: six voters, dummy tables, f ≤ ½ slopes, the sign change of Φ at agreeing states, the sia early stop (sia is reported beside the true minimum and scored only as a rule).

## Model and the claims carried over (formulas as #1518/#1523, general n)

Hub S, voters 1..5; S' reads the voters through flips of probability η; voter j' is S flipped with probability ε_j. A cut is an ordered set partition (PyPhi's list for N = 6 has 4,683 partitions). M = voters before S's part, J = voters after it.
- Branch A (M = ∅): normalized value π* A, A = min_k T_k/((n − k + 1)k).
- Branch B (J = ∅): out(M) is the unique minimum-severance cut for each M, φ = φ_e(M, ∅) = V_0 P_a log2(P_a/ḡ_a(M)), normalized V_0 β*_a.
- Two-branch rule: Φ is the φ of the branch with the smaller normalized value (tie within 1e-12: both, larger φ); mixed cuts never weakest.
- Condition (#1523): B wins ⇔ A − K > τ with K = κ_a V_0 (1 + e^{−D}), κ_a = β*_a/π_y free of ε, τ = 1e-12/π*; sufficient ε_D > ½·2^{K+τ}; necessary ε_D > ½·2^{n(K+τ)}.
Nothing in the derivation used n ≤ 4; the claim is that all of it holds at n = 5 exactly.

## Test points (fixed here)

Rules (n = 5; the code asserts f > ½): **1of5** (f = 31/32), **2of5** (26/32), **w21111q2** (weights 2,1,1,1,1, quota 2; 27/32), **w32111q3** (weights 3,2,1,1,1, quota 3; 24/32).
Fresh ε vectors (n = 5; no earlier study used 5 voters): one voter at e ∈ {0.2, 0.3, 0.45} at position 1 or 3 beside (0.002, 0.003, 0.004, 0.005) (6 vectors, the "danger" set, in this order: e = 0.2, 0.3, 0.45 at position 1, then at position 3); e ∈ {0.2, 0.3, 0.45} at position 1 beside (0.01, 0.01, 0.02, 0.02) (3); (0.3, 0.35, 0.005, 0.01, 0.002) (1); 4 random (seed 20261216, log-uniform on [0.003, 0.49]). 14 vectors.
- **Cheap** (PyPhi system_intrinsic_information): 4 rules × all 30 disagreeing voter patterns × both hub values × 14 vectors, η = 0.25 (3,360 points).
- **Derived** (no PyPhi, over the derived list of 4,683 partitions): 4 rules × 30 patterns × 2 hub values × 14 vectors × η ∈ {0.15, 0.25, 0.45} × c0 (both at a cause tie).
- **Cut** (every one of the 4,683 partitions scored by PyPhi's evaluate_partition, true minimum by (normalized φ, −φ), PyPhi's tie rule, sia beside it), η = 0.25: 4 rules × the 6 danger vectors × the pattern "unreliable voter at 1, others at 0" × both hub values (48 points); plus **e-family roots**: ε_1 = e beside (0.002, 0.003, 0.004, 0.005), x = voter 1 against the rest (both ways), both hub values, rules 2of5 and w32111q3, roots of A − K in e ∈ [0.02, 0.499] from the formulas, each at e* − 1e-6, e*, e* + 1e-6.
- **Quick (CI) subset**, chosen by these rules so that every reported hypothesis is tested on a non-empty set: rule 2of5 only; cheap points for the 10 patterns with one voter against the rest, both hubs, the first 3 vectors; derived grid for the same 10 patterns, both hubs, all 14 vectors, η ∈ {0.15, 0.25}; cut points: from the full 2of5 cut list, the first point whose formula winner is A and the first whose formula winner is B (formula only, chosen before PyPhi runs), plus the first 2of5 root's 3 points. The quick verdict is QUICK PASS only if **every** hypothesis below holds on the quick subset **and** each one's set is non-empty (including at least one A win, one B win and one root among the PyPhi points, and at least one derived B win for H4).

## Hypotheses (SUPPORTED only if it holds at every point of its set)

- **H1 (formulas at N = 6).** Every cheap point: p(s | c) > 0, Subsystem accepted with no patch, effect state and ii_e and cause state and ii_c equal the formulas (≤ 1e-9). Every cut point: PyPhi's cause and effect φ equal the derived φ_c and φ_e for every partition (≤ 1e-9).
- **H2 (branch B structure and κ).** (a) Derived list, N = 6: for every non-empty M there is exactly one cut with voter-to-hub set M, J = ∅ and minimum nsev m(6 − m), and it is out(M). (b) κ_a is the same for all 14 vectors within every (rule, s0, x, η, a) group (≤ 1e-12).
- **H3 (main: the two-branch rule and the condition).** (a) Derived: the minimum of the derived list (Φ and tie set) equals the two-branch rule and the sign of A − K at every combination. (b) PyPhi: the true weakest-cut set and Φ_true equal the rule at every cut point (no mixed cut in the tie set).
- **H4 (bounds).** Derived: ε_D above the sufficient bound ⇒ B wins; every B win has ε_D above the necessary bound.
- **H5 (roots).** At every root, PyPhi's weakest cut is the branch the sign of A − K gives at e* ± 1e-6 (different on the two sides), contains both branches at e*, and Φ_true jumps by the predicted amount (≤ 1e-4).
- **H6 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition, at every cut point. I report sia − true minimum.

## Controls (a failure stops the run)

- **C1.** TPM builder equals input_tpm at ε = 0; voter and hub columns as derived (4 rules).
- **C2.** The derived ordered partition list equals PyPhi's as a sequence for N = 3, 4, 5, 6.

## What would change my mind

One derived combination or cut point where the minimum differs from the rule refutes H3: then something in the branch derivation depends on n ≤ 4 and I report where.
