# near_half_limit — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## Disclosure

- I wrote #1518, #1523, #1525, #1528 and #1531 (all unmerged, not edited here). #1531 refuted my H5: the near-½ limit **ln2·G_n/(1 − 2η) ≈ P_d(n)** was within 15% of P_d at only 26 of 38 rule rows at η = 0.48; all 12 misses fell short of P_d (−8.5% to −30%), 11 of them at hub 0. The sign of G_5 − G_4 followed sign(P_d(5) − P_d(4)) at 28 of 28 rows. This study replaces the limit by its next term and tests it on rules and η that #1531 did not use.
- **Feasibility check before this file** (no hypothesis text was changed after it). I derived the expansion below by hand and ran it on 7 rules of #1531 (1of4, 2of4, 1of5, 2of5, w2211q2, w32111q3, w3111q3, both hubs, voter 1 as dissenter) at η = 0.47, 0.49, 0.495, 0.499: the leading limit was off by up to +72% (η = 0.47) and +20% (η = 0.49); the next-term form by up to −21% (η = 0.47), −1.9% (η = 0.49), −0.4% (η = 0.495), under 0.05% (η = 0.499). For the pair 2of4 → 2of5 (dissenting 0 among 1s) the crossover δ_c = 1 − 2η_c from the first-order formula (H7a) came out 0.091 (hub 0) and 0.213 (hub 1) against #1531's 0.1522 and 0.3262; the root of the order-6 series (H7b) gave 0.151 and 0.323. I also enumerated the fresh rules below. The tolerances were set knowing these numbers; the rules and the points of every test are not the ones of this check.

## Definitions (as #1528, #1531)

State: voter d at 0 against the other n − 1 voters at 1 (the only kind that exists near η = ½: for a lone 1 among 0s, x_d = a at η ≥ 0.46, see #1531), a = effect value from the formulas at the family's ε (others 1e-6, ε_d = 0.25, as #1531); rows with a ≠ 1 are skipped and counted. δ := 1 − 2η. P_a(·), f_{s0}, q0, R as #1528. **G_n := (2^n f_{s0}/q0)·P_a(x)·log2((1 + R)/2)**, computed from the closed form of #1528 (exact in η). With the other voters reliable, ε_∞ is the root in (0, ½) of log2(2e) = −G_n (1 − e) (#1531).

Rules are weighted threshold rules (w, q): output 1 iff Σ w_j x_j ≥ q, weights sorted non-increasing, voter index d is the index in the weight tuple. f is the fraction of the 2^n voter patterns with output 1.

## Derivation

Write the noisy rule in the Fourier basis of the voters, with P_1(x) = Σ_S δ^{|S|} f̂(S) χ_S(x), χ_S(x) = (−1)^{Σ_{j∈S} x_j}, f̂(S) = 2^{−n} Σ_y f(y) χ_S(y), and P_0 = 1 − P_1. Let P_j = number of patterns of the other voters in which voter j is pivotal, I = Σ_j P_j. Then f̂({j}) = −P_j/2^n, and:

- P_a(x) = f_a + δ A_1 + …; the flip of voter d changes P_a by D = P_a(x^d) − P_a(x) = 2(δ P_d/2^n + δ² F_2 + …), with F_2 = −Σ_{j≠d} σ f̂({d,j}) χ_{dj}(x) where σ = +1 for a = 1, −1 for a = 0;
- q0 = P_{s0}(s0^n) = f_{s0}(1 + δ I/(2^n f_{s0}) + …);
- G = (u/ln2)(D/2)(1 − D/(4P_a) + …), u = 2^n f_{s0}/q0.

So **G_n = (δ P_d/ln2)·(1 + c_1 δ + O(δ²))** with

**c_1 = c_pair + c_hub + c_log**, where
- c_pair = 2^n F_2/P_d (the pair terms of the rule: the second-order Fourier coefficients that contain d, with the signs of the state),
- **c_hub = −I/(2^n f_{s0})** (the f_{s0} correction: the hub's own reliability q0 against f_{s0}),
- c_log = −P_d/(2^{n+1} f_a) (the curvature of the logarithm).

Definitions of the forms tested:
- **L0 = δ P_d/ln2** (#1531's limit); **L1 = L0 (1 + c_1 δ)**; L1 without the f_{s0} term: L1^{−hub} = L0 (1 + (c_pair + c_log) δ).
- **Series:** the same expansion carried to order 6 in δ (g_1 … g_6 from the truth table, exact Fourier arithmetic, truncated power series), g(δ) = Σ g_k δ^k.
- **Crossover** of two rules A (n voters) and B (n + 1 voters) at a shared voter d: η_c = first sign change of G_B − G_A as η decreases from 0.495 to 0.30. **First-order closed form (H7a):** δ_c = (P_B − P_A)/(P_A c_{1,A} − P_B c_{1,B}), η_c^(1) = (1 − δ_c)/2. **Order-6 form (H7b):** η_c^(6) = (1 − δ_c)/2 with δ_c the smallest positive root in (0, 0.4] of the polynomial (g_B − g_A)(δ)/δ.

## Test points (fixed here)

- **η (fresh; none used by #1511, #1518, #1523, #1525, #1528, #1531):** 0.47, 0.49, 0.495, 0.499.
- **Fresh rules** (the function is not one of the 19 rules of #1531 up to relabelling the voters; weights ≤ 4, quota ≥ 2, f > ½, no dummy voter): n = 3: none exist; n = 4: w4332q6 (weights 4,3,3,2, quota 6); n = 5 (28): w44433q4, w44433q7, w44433q8, w44333q8, w44332q6, w44332q7, w44321q4, w44321q7, w44211q4, w44211q5, w43333q7, w43332q6, w43332q7, w43322q6, w43322q7, w43321q4, w43321q6, w43311q6, w43221q4, w43221q5, w43221q6, w43211q5, w43111q4, w43111q5, w42211q4, w42211q5, w42111q4, w41111q4 (name = weights then quota). **Old rules** = the 19 of #1531.
- **Rows:** every rule, every voter d (one per distinct weight value), both hubs s0 ∈ {0, 1}, x_d = 0 among 1s, a = 1 (others skipped and counted).
- **Pairs (A → B, 4 → 5 voters):** B in the 28 fresh n = 5 rules and the 8 old n = 5 rules; A = B with one voter removed (one removal per distinct weight value), kept only if f_A > ½ and A has no dummy voter; d among the shared voters (one per distinct weight value); both hubs; both members have a = 1 at the row. Several of these A are old rules: the *pair* (A, B, d) is new.
- **PyPhi roots** (dissenter = voter 1, others 1e-6): w4332q6 at η ∈ {0.47, 0.49}, both hubs (4 roots); w43111q5 at η = 0.49, both hubs (2 roots). Each root of A − K by the scan to ½ of #1531; at e* − 1e-6, e*, e* + 1e-6 every partition is scored by evaluate_partition, true minimum by (normalized φ, −φ), PyPhi's tie rule, sia beside it. A family without a unique root is reported and not scored; at least 4 roots must be found.
- **Quick (CI) subset:** all formula-level hypotheses on the full sets (they take seconds), and the PyPhi roots w4332q6 at η = 0.49, both hubs. **QUICK PASS requires every hypothesis below to hold on the quick subset and every set to be non-empty.**

## Hypotheses (SUPPORTED only if it holds at every point of its set)

- **H1 (the next term, fresh rules).** At every row of the fresh rules at η ∈ {0.49, 0.495, 0.499}: |L1/G − 1| ≤ 5%. Reported: the max error, the max at each hub, and the same for L0.
- **H2 (the next term, old rules, fresh η).** The same at every row of the 19 rules of #1531 (including the rules of the 12 misses), η ∈ {0.49, 0.495, 0.499}; and L1 is closer to G than L0 at every row of H1 and H2.
- **H3 (a size bound without a fitted constant).** At every row of H1 and H2 and η ∈ {0.47, 0.49, 0.495, 0.499}: |L1/G − 1| ≤ (c_1 δ)². At η = 0.47 the 5% of H1 is not claimed; the rows are reported.
- **H4 (the error is second order).** At every row of H1 and H2 with an error above 1e-7 at η = 0.495: err(0.49)/err(0.495) ∈ [3.0, 5.0] (err = |L1/G − 1|; the ratio is 4 for a pure δ² error).
- **H5 (sign at pairs, including ties).** At every pair row, η ∈ {0.49, 0.495}: sign(G_B − G_A) = sign(L1(B) − L1(A)). Rows with P_d(A) = P_d(B) (where #1531's sign rule is silent) are counted and scored the same way; for rows with P_d(A) ≠ P_d(B), sign(G_B − G_A) = sign(P_d(B) − P_d(A)) is reported (not scored: #1531 H5's sign part).
- **H6 (the threshold ε_∞).** At every row of H1 and H2 with η ∈ {0.49, 0.495, 0.499} and ε_∞(G) ≤ ½ − 1e-5: |ε_∞(L1) − ε_∞(G)| ≤ 0.002 and < |ε_∞(L0) − ε_∞(G)| (ε_∞(·) = root of log2(2e) = −(·)(1 − e)).
- **H7a (η_c, first-order closed form).** At every pair row with a crossover η_c ∈ [0.30, 0.495] and P_A ≠ P_B: δ_c exists with 0 < δ_c ≤ 1 and |η_c^(1) − η_c| ≤ 0.06. Rows with η_c < 0.30 are out of scope (counted).
- **H7b (η_c, order-6 form).** At the same rows: |η_c^(6) − η_c| ≤ 0.005.
- **H8 (PyPhi at the roots).** At every root found: the weakest cut is branch A at e* − 1e-6 and branch B (the cut out({1})) at e* + 1e-6, both at e*; per-partition φ as derived (≤ 1e-9); |e* − ε_∞(G)| ≤ 1e-4; and |e* − ε_∞(L1)| < |e* − ε_∞(L0)|, with |e* − ε_∞(L1)| ≤ 0.002 at η = 0.49.
- **H9 (the f_{s0} correction is needed).** Among the H1 rows at hub 0 (s0 = 0) there is at least one row where L1 is within 5% of G and L1^{−hub} is not.
- **H10 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; I report sia − true minimum. Not studied.

## Controls (a failure stops the run)

- **C1** TPM builder equals input_tpm at ε = 0, f > ½ and no dummy voter, for every rule used with PyPhi, and f > ½ with no dummy for every rule of the sets above.
- **C2** The derived ordered partition list equals PyPhi's as a sequence (N = 5, 6).
- **C3** The closed-form c_1 equals g_2/g_1 of the order-6 series (computed independently from the truth table) within 1e-9 at every row (an identity check of the algebra).

## What would change my mind

- If H1 or H2 fail at η = 0.499 (δ = 0.002), the expansion itself (the algebra) is wrong, not its range: C3 and H4 would say which term.
- If H3 fails while H1 holds, the error is not controlled by the size of the correction itself and the hub term needs a different scaling.
- If H5 fails at a tied row, the ordering of tied rules is decided by a term beyond c_1.
- If H7a fails and H7b holds, the first-order crossover is too crude at δ_c ≈ 0.1–0.4 and only the polynomial form is usable; if both fail, the series does not reach δ_c.
