# fifth_voter_sign — hypotheses (committed before any code of this study)

PyPhi pin b78d0e342 (1.2.1.dev1470+gb78d0e342), exact IIT 4.0, built with a **stub graphillion** module (the SET_UNI/BI partitions and every quantity used here do not call it). --jobs 2 at most, no other run of this study at the same time.

## Disclosure

- I wrote #1518, #1523, #1525 and #1528 (all unmerged, not edited here). #1528 refuted three of my predictions: H3 (a scoring slip at n = 2), H4 (a scan range that stopped at 0.499) and H5 ("a fifth voter always lowers ε_∞"; it held at 8 of 22 rows: always for a dissenting 1 among 0s, and for a dissenting 0 among 1s only at η = 0.4 hub 1 in the data). I have seen those numbers; below, the predictions about η that come from them are derived by hand (the two limits) and tested on **fresh η values** that #1528 did not use.
- **Before this commit** I ran one feasibility check (no study code): for the candidate rules, f, the dummy voters and the number of patterns of the other voters in which voter 1 is pivotal. Result used below; no ε_∞ or κ was computed. I ran nothing else.
- Scope: lone-dissenter states, n = 2..5. Not touched: six voters, dummy tables (the check found none in the rules below), f ≤ ½ slopes, the sign change of Φ at agreeing states, predicting the hub's next output, the sia early stop (sia is reported beside the true minimum and scored only as a rule).

## Definitions (as #1528)

State: voter d against the other n − 1 voters, x_d ≠ a (a = effect value from the formulas at the family's ε). x^d = x with voter d flipped. P_a(·) = P(hub next = a | voters) through the η-flips; f_{s0}, q0, π_y as #1518. R = P_a(x^d)/P_a(x).
**G_n := (2^n f_{s0}/q0) · P_a(x) · log2((1 + R)/2)** (so n κ_a = −G_n, with κ_a as in #1528). With the other voters reliable, B wins iff log2(2ε_D) > n κ_a (1 − ε_D); ε_∞ = the root in (0, ½) of log2(2e) = −G_n (1 − e).

## Derivation

**(a) Binomial form with the flipped state from the dissenter's value.** For a symmetric k-of-n rule, u = number of 1s among the voters; the flipped state x^d has u^d = u − 1 if x_d = 1 and u^d = u + 1 if x_d = 0. (#1528 used u^d = 0 whenever u = 1, which is wrong at n = 2 for x_d = 0, where u = 1 and u^d = 2.) With P_1(u) the double binomial sum of #1528, f_1 = Σ_{i ≥ k} C(n, i)/2^n, q0 = P_1(n) (s0 = 1) or P_0(0) (s0 = 0), G_n is a function of (n, k, η, s0, x_d, a) only.

**(b) Scan to ½.** ε_∞ → ½ when G_n → 0 (G_n ~ η^{n−k}). The scan in #1528 stopped at 0.499. Here the scan is over t = −ln(½ − e), uniform in t from e = 0.001 to e = ½ − 1e-7, 300 steps, with bisection inside the bracket; a family counts only if ε_∞ ≤ ½ − 1e-5 (a root nearer ½ than 1e-5 is of the order of the perturbation from the others' 1e-6 and is excluded and counted).

**(c) The sign condition.** Because the root of log2(2e) = −G (1 − e) decreases when G increases:
- **(c1) exact:** ε_∞(n + 1) < ε_∞(n) ⇔ G_{n+1} > G_n (a fifth voter lowers ε_∞ exactly when it makes n κ_a more negative), for any pair of rules, any state.
- **(c2) small-η limit, symmetric k-of-n.** As η → 0, keeping the leading term of the double binomial sums:
  - dissenter 0 among 1s (x_d = 0, u = n − 1 ≥ k, a = 1): P_0(u) ≈ C(u, u−k+1) η^{u−k+1}, so R − 1 ≈ C(n−1, k−1) η^{n−k} and **G_n ≈ N_{s0}(n) C(n−1, k−1) η^{n−k}/(2 ln 2)**, with N_1(n) = Σ_{i≥k} C(n, i), N_0(n) = Σ_{i<k} C(n, i). Adding a voter multiplies the order of η by one more power: **at small η a fifth (or any further) voter RAISES ε_∞** (G_{n+1}/G_n = O(η)).
  - dissenter 1 among 0s (x_d = 1, u = 1 < k, so k = 2 for the rules here, a = 0): P_1(1) ≈ C(n−1, k−1) η^{k−1}, **G_n ≈ N_{s0}(n) C(n−1, k−1) η^{k−1}/(2 ln 2)**, the same order of η for every n, so **G_{n+1}/G_n → N_{s0}(n+1)·n/(N_{s0}(n)·(n−1)) for k = 2** (n = 4 → 5: 3.1515 for s0 = 1, 1.6 for s0 = 0), > 1: a further voter LOWERS ε_∞.
- **(c3) η → ½ limit, any monotone rule.** P(x) − f ≈ (1 − 2η) Σ_j s_j P_j/2^n (s_j = ±1, P_j = number of patterns of the other voters in which voter j is pivotal), so **G_n ≈ (1 − 2η) P_d(n)/ln 2**, independent of s0, a and kind. Adding a voter LOWERS ε_∞ near η = ½ iff P_d(n + 1) > P_d(n) (voter d = voter 1); equal P_d: undecided at this order. The feasibility check gave P_d(4 → 5): 1of: 1 → 1 (tie); 2of: 3 → 4; w2211q2 → w22111q2: 3 → 4; w2211q3 → w22111q3: 4 → 7; w3111q3 → w31111q3: 7 → 11; w3211q2 → w32111q2: 3 → 4; w3211q3 → w32111q3: 5 → 8; w2111q2 → w21111q2: 4 → 5.
- **(c4) one switch.** For each pair and hub value s0 and kind, sign(G_{n+1} − G_n) over the η grid has at most one change.

## Test points (fixed here)

- **Fresh η grid** (20 values; none used by #1511, #1518, #1523, #1525 or #1528): 0.02, 0.04, 0.06, 0.08, 0.12, 0.14, 0.16, 0.18, 0.22, 0.24 (not 0.25), 0.26, 0.28, 0.32, 0.34, 0.36, 0.38, 0.42, 0.44, 0.46, 0.48. (none is in {0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45}.)
- **Rules:** symmetric 1of2, 1of3, 1of4, 2of4, 1of5, 2of5; weighted w2111q2, w3211q2, w3211q3 (n = 4) and w21111q2, w32111q2, w32111q3 (n = 5), plus w2211q2, w2211q3, w3111q3, w22111q2, w22111q3, w31111q3 (n = 4, 5; used in #1528 at other η) and w211q2. f > ½ and no dummy voter (control C1).
- **Pairs (n = 4 → 5):** 1of4→1of5, 2of4→2of5, w2211q2→w22111q2, w2211q3→w22111q3, w3111q3→w31111q3, w3211q2→w32111q2, w3211q3→w32111q3, w2111q2→w21111q2. Voter d = voter 1; both kinds (x_d = 0 among 1s, x_d = 1 among 0s), both hub values; a from the formulas at the family's ε (others 1e-6, ε_d = 0.25); rows where x_d = a are skipped; rows where a differs between the two members are skipped and counted.
- **Symmetric chains** (small-η check): 1of2→1of3→1of4→1of5 and 2of4→2of5.
- **PyPhi cut points** (every partition scored by evaluate_partition, true minimum by (normalized φ, −φ), PyPhi's tie rule, sia beside it), d = voter 1, others 1e-6: for the pair 2of4→2of5, kind x_d = 0 among 1s, both hub values: the fresh-grid η immediately below and immediately above the formula crossover η_c of G_5 = G_4 (or the grid extreme if η_c is outside the grid); and for kind x_d = 1 among 0s, η = 0.14; each root of A − K (scan as in (b)) at e* − 1e-6, e*, e* + 1e-6.
- **Quick (CI) subset:** rules 1of2, 1of4, 2of4, 2of5; η ∈ {0.04, 0.12, 0.34, 0.44, 0.48}; the PyPhi roots for hub 1 of the pair 2of4→2of5 (kind 0 among 1s) at the η just below and just above η_c on this quick grid. **QUICK PASS requires every hypothesis below to hold on the quick subset and every set to be non-empty**, including at least one family with ε_∞ > 0.499 for H2.

## Hypotheses (SUPPORTED only if it holds at every point of its set)

- **H1 (a, the corrected n = 2 form, fresh points).** For every symmetric rule (n = 2..5), every fresh η, every state (all d, both x_d, both s0, a with x_d ≠ a): the binomial G_n with u^d from the dissenter's value equals the closed form of #1528 and −n·β*_a/π_y of #1518 (n κ_a) within 1e-12 absolute or 1e-10 relative, and equals the value at every other d with the same (s0, x_d, a). The set includes 1of2 at every η.
- **H2 (b, scan to ½, fresh points).** For every rule above, every η of the grid {0.02, 0.06, 0.12, 0.18, 0.28, 0.34, 0.42, 0.48}, both x_d, both s0 (d = voter 1), with ε_∞ ≤ ½ − 1e-5: the root of A − K of the family (others 1e-6) exists, is unique in the scan range of (b), and equals ε_∞ within 1e-4 (and a at the root equals a at 0.25). Reported: number of families excluded for ε_∞ > ½ − 1e-5, and how many included families have ε_∞ > 0.499.
- **H3 (c1).** At every pair row: sign(ε_∞(n + 1) − ε_∞(n)) computed from the bisection roots equals −sign(G_{n+1} − G_n).
- **H4 (c2, small η).** For symmetric rules at η ∈ {0.02, 0.04}: dissenter 0 among 1s: G_{n+1}/G_n < ½ for the chains 1of2→1of3, 1of3→1of4, 1of4→1of5 and 2of4→2of5, and ε_∞ is higher with n + 1 voters; dissenter 1 among 0s (2of4 → 2of5, a = 0 at both): G_5/G_4 within 25% of 3.1515 (s0 = 1) and of 1.6 (s0 = 0).
- **H5 (c3, η near ½).** At η = 0.48: for every rule above and kind, ln2·G_n/(1 − 2η) is within 15% of P_d(n); and for the pairs with P_d(5) ≠ P_d(4), sign(G_5 − G_4) = sign(P_d(5) − P_d(4)) at η ∈ {0.46, 0.48} for both kinds and hub values (rows with equal a). The tied pair 1of4→1of5 is reported, not scored.
- **H6 (c4).** For every pair, hub value and kind, sign(G_5 − G_4) over the 20 fresh η values has at most one change, and it changes from "raises" (small η) to "lowers" (large η) for kind x_d = 0; for kind x_d = 1 (2of4→2of5, w2211q2→w22111q2 etc., where u = 1 < quota) the sign is "lowers" at every η. (Rows with a different a between members, or x_d = a, are skipped and counted.)
- **H7 (PyPhi at the roots).** At every PyPhi root: the weakest cut is branch A at e* − 1e-6 and branch B (the cut out({1}), voter 1's input only) at e* + 1e-6, both at e*; PyPhi's cause and effect φ equal the derived ones for every partition (≤ 1e-9); and for the two members of each pair at the same (η, hub, kind): e*(2of5) < e*(2of4) iff G_5 > G_4 (e*'s from the formulas, confirmed by the PyPhi switch).
- **H8 (sia, descriptive).** sia equals the list-order scan that stops at the first non-positive partition at every cut point; I report sia − true minimum.

## Controls (a failure stops the run)

- **C1.** TPM builder equals input_tpm at ε = 0 for every rule; f > ½; no dummy voter.
- **C2.** The derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5, 6).

## What would change my mind

H5 or H4 failing means the leading-order terms are not the leading behaviour at these η (higher-order terms matter) and I report the η at which each ratio stops following its limit. H6 failing means the crossover is not single and I report the sign sequence.
