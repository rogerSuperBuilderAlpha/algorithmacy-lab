# kappa_closed_form — hypotheses (committed before any code)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## Disclosure

- I wrote #1518 (two-branch rule), #1523 (B wins ⇔ A − K > τ, K = κ_a V_0 (1 + e^{−D}), κ_a = β*_a/π_y) and #1525 (both hold at n = 5; there B won with a lone dissenter at ε = 0.0485, 2of5, hub 1, x = 10000, others (0.002, 0.003, 0.004, 0.005), η = 0.25). All unmerged and not edited here. I ran no code for this study before this commit.
- Scope: lone-dissenter states (one voter d against the other n − 1), n = 2..5, monotone threshold rules with f > ½. Not touched: six voters, dummy tables, f ≤ ½ slopes, the sign change of Φ at agreeing states, predicting the hub's next output (the effect value a is taken from the formulas of #1511, or both values a = 0, 1 are evaluated, never predicted from the table), the sia early stop (reported, not studied).
- **New rules and states.** No non-dummy rule with f > ½ exists for n = 2 other than 1of2, and for n = 3 other than 1of3 and w211q2 up to relabeling; so for n = 2, 3 (and for the symmetric k-of-n rules) the new states are the old patterns at **new η ∈ {0.1, 0.2, 0.3, 0.4}** (earlier studies used η ∈ {0.05, 0.15, 0.25, 0.35, 0.45}). For n = 4, 5 there are **new rules**: w2211q2 (f = 13/16), w2211q3 (10/16), w3111q3 (9/16), w22111q2 (28/32), w22111q3 (23/32), w31111q3 (21/32), none with a dummy voter (checked in code), at the same new η.

## Derivation

Notation as #1511/#1523. State (s0, x), x with one dissenter d (x_d ≠ x_j for all j ≠ d); x^d = x with d flipped (all voters equal). P_a(·) = probability the hub's next value is a given the voters, through the η-flips; f_{s0} the share of input patterns the rule maps to s0; q0 = P_{s0}(s0^n); π_y = q0/(2^n f_{s0}).

**Branch B at a lone dissenter.** For M = {d}: ḡ_a({d}) = ½[P_a(x) + P_a(x^d)] (a severed input is a fair coin to the hub). If x_d ≠ a, flipping d moves the voters toward a, so R := P_a(x^d)/P_a(x) > 1 and φ_e({d}, ∅) < 0. **Claim: M* = {d}** (the dissenter's input alone is the best set to sever). Then, with m(n + 1 − m) = n,

  β*_a = −P_a(x) log2((1 + R)/2) / n,  **κ_a = − (2^n f_{s0} / q0) · P_a(x) · log2((1 + R)/2) / n**.

**Symmetric k-of-n rules.** With u = number of 1s among the voters, P_1(u) = Σ_{i,j: i + j ≥ k} C(u, i)(1 − η)^i η^{u−i} C(n − u, j) η^j (1 − η)^{n−u−j}, P_0 = 1 − P_1, f_1 = Σ_{i ≥ k} C(n, i)/2^n, q0 = P_1(n) (s0 = 1) or P_0(0) (s0 = 0). A lone dissenter is u = 1 or u = n − 1, x^d is u = 0 or n. So κ_a is a function of (n, k, η, s0, u, a) only.

**The threshold it explains (reliable-others limit).** Let the other n − 1 voters' ε → 0. Then Θ → 0 (a is fixed), V_0 → 1 − ε_D, e^{−D} → 0, π* → π_y, and every agreeing voter has t_j = h_j → 1 while the dissenter has t_d = ℓ_D = log2(2ε_D) < 0. For every k ≥ 2, T_k/((n − k + 1)k) = (ℓ_D + k − 1)/((n − k + 1)k) > ℓ_D/n, so A = ℓ_D/n. The condition A > K becomes

  **log2(2 ε_D) > n κ_a (1 − ε_D)**,

and the threshold ε_∞ is the root of log2(2e) = n κ_a (1 − e) in (0, ½) (it exists: the left side goes to −∞ at 0 and exceeds the right side at ½). So what sets how unreliable a lone dissenter must be for B to win is the product **n κ_a**: the more negative n κ_a, the smaller ε_∞. B wins at lower ε_D at five voters exactly when 5 κ_a(5) is more negative than 4 κ_a(4) for the corresponding state.

## Test points (fixed here)

- **Closed-form checks (no PyPhi).** All lone-dissenter states (every d, both values of x_d, both s0) of the rules 1of2, 1of3, w211q2, 1of4, 2of4, w2211q2, w2211q3, w3111q3, 1of5, 2of5, w22111q2, w22111q3, w31111q3, at η ∈ {0.1, 0.2, 0.3, 0.4}, for **both** a = 0 and a = 1, taking the states with x_d ≠ a. Branch B's minimum is computed as in #1518 (all non-empty M, closed form ḡ, validated by #1518/#1525).
- **Limit families (formulas).** For the same states (x_d ≠ a, a from the formulas at the family's ε), ε_d = e, others all 1e-6; the root e* of A − K in [0.001, 0.499] is solved by bisection.
- **PyPhi cut points** (every partition scored by evaluate_partition, true minimum with PyPhi's tie rule, sia beside it), η = 0.2: the roots of the limit families with d = voter 1 for every rule with n ≤ 4 listed above, and for the three new n = 5 rules; each root at e* − 1e-6, e*, e* + 1e-6.
- **Quick (CI) subset**: rules 1of3, 2of4, w2211q2 at η ∈ {0.2, 0.4} for the closed-form checks and limit families; PyPhi at the first two roots of w2211q2 (6 points). QUICK PASS requires every hypothesis below to hold on the quick subset **and** each one's set to be non-empty (H5's pair set must contain at least one pair).

## Hypotheses (SUPPORTED only if it holds at every point of its set)

- **H1 (M* is the dissenter).** At every closed-form check state with x_d ≠ a, branch B's minimizing set is exactly {d} (unique, ties within 1e-12 counted as failure).
- **H2 (κ closed form).** At the same states, κ_a = −(2^n f_{s0}/q0) P_a(x) log2((1 + R)/2)/n equals #1518's κ (β*_a/π_y) within 1e-12 (relative 1e-10).
- **H3 (k-of-n binomial form).** For the symmetric rules, the binomial expressions for P_1(u), f_1 and q0 give the same κ_a within 1e-12 (relative 1e-10), and κ_a depends only on (n, k, η, s0, u, a).
- **H4 (limit threshold).** For every limit family, the root e* of A − K exists and equals ε_∞ (root of log2(2e) = n κ_a (1 − e)) within 1e-4.
- **H5 (n explains the five-voter drop).** For quota k = 2, the pairs (2of4, 2of5) and (w2211q2, w22111q2), dissenter value 1 among 0s (u = 1) and dissenter value 0 among 1s (u = n − 1), both s0, every η ∈ {0.1, 0.2, 0.3, 0.4}, wherever a is the same for both members: n κ_a is more negative at n = 5 than at n = 4, and correspondingly ε_∞(n = 5) < ε_∞(n = 4).
- **H6 (PyPhi at the roots).** At every PyPhi root, the true weakest cut is branch A at e* − 1e-6 and branch B at e* + 1e-6 (or the reverse if the formulas say so), contains both at e*, B's cut is out({d}), and PyPhi's cause and effect φ equal the derived ones for every partition (≤ 1e-9).
- **H7 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; I report sia − true minimum.

## Controls (a failure stops the run)

- **C1.** TPM builder equals input_tpm at ε = 0 for every rule used; no rule has a dummy voter; f > ½ for every rule.
- **C2.** The derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5, 6).

## What would change my mind

If M* ≠ {d} somewhere (H1), the κ formula is only a bound there and I report where and which set wins. If H5 fails, n κ_a does not order the thresholds monotonically in n, and the #1525 drop is state-specific.
