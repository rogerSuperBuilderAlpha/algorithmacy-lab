# theta_two_voters — pre-registration

Two parts. **Part 1:** prove that the hub's threshold θ sits a smaller share of the way from F to ½ when p is smaller, so that #1543's η_sup = 0.2580725 for table X becomes a *proved* supremum (in #1543 the p-dependence was checked on a grid only). **Part 2:** the two-voter case from #1538's backlog: is there any two-voter table with a set-only point, and PyPhi on every non-dummy two-voter class with f < ½.

Model as in #1517–#1543: hub S (node 0) reads n voters through table t with input noise η; the voters copy S, each flipped with probability q (< ½); S's own output is flipped with probability p (< ½); state 0…0. Exact IIT 4.0 (PyPhi pin `b78d0e342`, `/workspace/obgs-venv/bin/python`, 2 workers; `graphillion` is a one-file stub there, which system Φ does not use).

## Disclosure

- **Formulas only so far.** Before committing this file I used only formula code (the same exact code that is in `study.py`) to check the identity of Part 1, to run its grid checks, to run the two-voter exact scan and to choose the 144 points. **No PyPhi evaluation of any point of this study has been run.**
- **Carried from #1543 / #1538 / #1540 (open PRs, not on contrib; `study.py` is a trimmed copy of their code, nothing is imported from them):** X = 01101000 and Y = 10010001; the quantities P1, F, c(q), h0, ρ_X(η) = 24η(1 − η)² − 3, ρ_Y(η) = 5 − 24η + 32η² − 8η³; the set-only definition (every single gain G_j ≤ 0 and some set of two or more G_K > 0, with G_K = s(1 − 2p) Σ over nonempty S ⊆ K of (½ − η)^|S| Δ_S, s = +1 if σ = 1 and −1 if σ = 0); the all-away definition (every sΔ_j < 0 and every sΔ_S ≤ 0, |S| ≥ 2) and #1540's result that only AND and its complement are all-away.
- **Scope of the two-voter scan.** The exact scan (H6) is an exhaustive count over all 16 two-voter tables and both signs; the six tables with a dummy voter (the two constants and the four single-voter tables) appear in it only as rows of that count and are not studied. The PyPhi points use only the four non-dummy tables with f < ½ (one 1 among four entries: AND = 0001, NOR = 1000 and the two "x and not y" tables 0100, 0010; the string is t(x) for x = 0…3 with voter i = bit i of x), because the model needs f < ½ for σ. XOR, XNOR and the f > ½ complements are formula-only. These classes may appear in earlier studies; the points are new.

## Part 1: ρθ rises with p

Notation. F = p + (1 − 2p) f, with f the share of ones in the table (f < ½); v = 1 − 2F = (1 − 2p)(1 − 2f) ∈ (0, 1); c = log2(2 / (1 + (q/(1 − q))^n)) ∈ (0, 1); h(x) = x log2(x/F) − (1 − x) log2((1 − x)/(1 − F)) + c(2x − 1). The hub's effect state is 1 iff h(P1) > 0 (exact, #1543). For x between F and ½ write x = ½ − r v/2, so that F = ½ − v/2 (r = 1) and r = (½ − x)/(½ − F) ∈ [0, 1]; the position of x between F and ½ is ρ = 1 − r.

**Step 1 — a series.** With u = r v: h = ½[(1 − u) log2((1 − u)/(1 − v)) − (1 + u) log2((1 + u)/(1 + v))] − c u. Using ln 2 · [(1 + u) log2(1 + u) − (1 − u) log2(1 − u)] = 2u − Σ_{k≥1} u^(2k+1)/(k(2k + 1)) (differentiate: the derivative is 2 + ln(1 − u²)), ln 2 · log2((1 + v)/(1 − v)) = 2 Σ_{k≥0} v^(2k+1)/(2k + 1) and ln 2 · log2(1 − v²) = −Σ_{k≥1} v^(2k)/k, all convergent for |u|, |v| < 1:

**h ln 2 = v N(r, v),  N(r, v) = 1 − r(1 + c ln 2) + Σ_{k≥1} v^(2k) w_k(r),  w_k(r) = 1/(2k + 1) + r^(2k+1)/(2k(2k + 1)) − r/(2k).**

**Step 2 — signs.** w_k(1) = 1/(2k + 1) + 1/(2k(2k + 1)) − 1/(2k) = 0, and w_k'(r) = (r^(2k) − 1)/(2k) < 0 for 0 ≤ r < 1. So w_k(r) > 0 on [0, 1). Hence, for 0 < v < 1 and c > 0:
- N(0, v) = 1 + Σ v^(2k)/(2k + 1) > 0 and N(1, v) = −c ln 2 < 0;
- ∂N/∂r = −(1 + c ln 2) + Σ v^(2k) w_k'(r) < 0 (N strictly falls in r);
- ∂N/∂v = Σ 2k v^(2k−1) w_k(r) > 0 for 0 ≤ r < 1;
- ∂N/∂c = −r ln 2 < 0.

**Step 3 — the theorem.** N has exactly one root r(v, c) in (0, 1) (N falls from positive to negative). Since x = ½ − r v/2 rises as r falls, h = vN/ln 2 is negative on [F, θ) and positive on (θ, ½], with θ = ½ − r(v, c) v/2: **for P1 in [F, ½), σ = 1 iff P1 > θ** (this removes the need to assume that h has a single sign change there). The implicit function theorem gives dr/dv = −N_v/N_r > 0 and dr/dc = −N_c/N_r < 0. So

**ρθ = (θ − F)/(½ − F) = 1 − r(v, c) is strictly decreasing in v, hence strictly increasing in p (v = (1 − 2p)(1 − 2f)), and strictly increasing in c, hence strictly decreasing in q.** This holds for every table with f < ½ and every n.

**Step 4 — limits.** As v → 0 (p → ½), N(r, 0) = 1 − r(1 + c ln 2), so r → 1/(1 + c ln 2) and ρθ → c ln 2 / (1 + c ln 2). By monotonicity in p, **ρθ(p, q) < c ln 2/(1 + c ln 2) < ln 2/(1 + ln 2) = 0.409384 for every p < ½ and every q > 0** (c < 1), and both bounds are approached as p → ½ and q → 0.

**Consequences.**
- **X (σ = 0 needed, set-only below η = 0.2713 needs F < P1 < θ, i.e. ρ_X(η) < ρθ):** ρ_X is strictly increasing on (0, ⅓] (derivative 24(1 − η)(1 − 3η) > 0). So the region needs ρ_X(η) < ρθ < ln2/(1 + ln2), i.e. η < η_sup, where 24η_sup(1 − η_sup)² − 3 = ln2/(1 + ln2): **η_sup = 0.2580725**. Conversely every η below it is reached for p close to ½ and q close to 0 (continuity of r in (v, c)). So η_sup is exactly the supremum; it is not attained. For each q the same argument gives the sup over p: η_lim(q) with ρ_X(η_lim) = c ln2/(1 + c ln2); the region end at any p < ½ is strictly below it.
- **Y (σ = 1 needed, ρ_Y(η) > ρθ):** q*(p, η) rises with p, so the p → ½ limit q_env(η) (the q whose c satisfies c ln2/(1 + c ln2) = ρ_Y(η), i.e. c = ρ_Y/((1 − ρ_Y) ln 2)) bounds it: **q > q_env(η) suffices for every p**. q_env is 0.3207224 at the start of the window and 0.4898567 at its end (formula predictions, checked in H5). The earlier grid statement "q* is at most 0.4898567" is now exact.

**Predictions of the limits (formula values):**

| q | c(q) (n = 3) | limit of ρθ as p → ½ | η_lim(q) for X |
|---|---|---|---|
| 0.001 | 0.99999999 | 0.409384 | 0.2580725 |
| 0.05 | 0.99978968 | 0.409333 | 0.2580598 |
| 0.2 | 0.97763219 | 0.403926 | 0.2567281 |
| 0.4 | 0.62560449 | 0.302473 | 0.2353337 |

| η (Y) | 0.32 | 0.36 | 0.38 | window end 0.381966 | window start 0.313859 |
|---|---|---|---|---|---|
| q_env(η) | 0.3725972 | 0.4718863 | 0.4886314 | 0.4898567 | 0.3207224 |

## Part 2: two voters

Two voters have the sets {0}, {1} and {0, 1}. Let u = ½ − η, and for a table with t00 = A, t01 = B (voter 1 on), t10 = C (voter 0 on), t11 = E: Δ_0 = (1 − η)(C − A) + η(E − B), Δ_1 = (1 − η)(B − A) + η(E − C), Δ_01 = A + E − B − C =: d.

**Theorem 2.** No two-voter table has a set-only point, for either sign s and any η in (0, ½]: whenever both single gains are ≤ 0, the pair gain is ≤ 0. So a pair never flips when neither single does.

*Proof.* Complementing a table (1 − t) turns every Δ_S into −Δ_S, so s = −1 on t is s = +1 on 1 − t; it is enough to take s = +1 and all 16 tables. With X0 = ½(C + E − A − B) and X1 = ½(B + E − A − C), Δ_0 = X0 − u d and Δ_1 = X1 − u d, and X0 + X1 = E − A. The single gains are ≤ 0 iff Δ_0 ≤ 0 and Δ_1 ≤ 0; adding them, E − A ≤ 2ud. The pair gain is (1 − 2p)(uΔ_0 + uΔ_1 + u²d) = (1 − 2p) u (E − A − ud), so it is > 0 iff E − A > ud. Together ud < E − A ≤ 2ud, so ud > 0, so d > 0 and E − A ≥ 1, forcing E = 1, A = 0, E − A = 1 and ud ≥ ½. But d = 1 − B − C ≤ 1 and u = ½ − η < ½, so ud < ½. Contradiction. ∎

(All-away on two voters is #1540's n = 1 … 4 formula result: only AND and its complement.)

## Predictions

1. **Part 1** as stated: the identity h ln2/v = N(r, v), the monotonicity facts, the equality of the series root and the bisection root, the limits and the two envelopes (H2–H5).
2. **Exact scan (H6).** Over all 16 two-voter tables, both signs and η = k/400, k = 1 … 200 (6,400 points): 0 set-only points; the largest pair gain among points whose two singles are both ≤ 0 is exactly 0; the all-away tables are exactly AND (0001, s = −1) and its complement (1110, s = +1).
3. **PyPhi, 144 points** (4 tables × 4 cells (p, q) = (0.05, 0.3), (0.2, 0.12), (0.33, 0.36), (0.02, 0.46) × 9 values η = 0.05, 0.10, …, 0.45): no point set-only; Φ < 0 iff a single class is negative; AND (σ = 0 at all 36 points) all-away with Φ > 0 and every class value > 1e-9; NOR (1000) σ = 1 at 33 points with Φ > 0 and no class negative although the pair's interaction points toward σ (so positive Φ without all-away, as in #1540), and σ = 0 at 3 points with every class negative; the two "x and not y" tables (0100, 0010) have σ = 0 and one single class negative at all 72 points. **75 negative and 69 positive points** by the Phi_sa column below.

## Hypotheses (scored; each can be refuted)

- **H1.** The study code reproduces the prediction table below at all 144 points (σ, singles, interaction, voter sets, set-only, all-away, sign, and Phi_sa to 2e-6 relative).
- **H2.** The identity h ln2/v = N(r, v) holds to 1e-30 at 150 lattice points (v ∈ {0.01, 0.05, 0.1, 0.25, 0.5}, c ∈ {0.01, 0.1, 0.3, 0.6, 0.9, 0.99}, r ∈ {0.05, 0.2, 0.5, 0.8, 0.95}), and at all of them N falls when r rises by 0.01 and rises when v rises by 0.01.
- **H3.** ρθ from the root of h (study code of #1543) equals 1 − r from the series root to 1e-30 at all 1,386 grid points (p = 0.005 … 0.495, 14 values of q from 0.0005 to 0.499, n = 3, f = 3/8); it rises with p along every q and falls with q along every p; and it rises with p for f = 1/8, 1/4, 3/8, 0.45 at q = 0.01 and 0.2 (p = 0.05 … 0.45).
- **H4.** Every grid ρθ is below ln2/(1 + ln2); at p = 0.499999 ρθ is within 1e-5 of c ln2/(1 + c ln2) for q = 0.001, 0.05, 0.2, 0.4; η_sup = 0.2580725 (to 1e-7); the X region contains η = 0.2, 0.25, 0.258, 0.25807, 0.258072 at p = 0.499999, q = 1e-9, and η = 0.258073, 0.2581, 0.26, 0.3 fail ρ_X(η) < ln2/(1 + ln2).
- **H5.** Y: q*(p, η) < q_env(η) at all 20,000 (p, η) grid points of #1543 (p = 0.0001 and 0.005 … 0.495, 200 η values through the window); q_env = 0.4898567 at the window end and 0.3207224 at its start (to 1e-6); at p = 0.499999, q* is within 1e-6 of q_env.
- **H6.** The exact two-voter scan of prediction 2.
- **H7.** At all 144 PyPhi points (a) the point is not set-only, and (b) Φ < −1e-9 exactly when some single class φ_e({j}, ∅) < −1e-9.
- **H8.** (a) At every point, for every class (3 per point), φ_e(K, ∅) < −1e-9 exactly when G_K > 1e-9; (b) at the 36 all-away (AND) points Φ > 1e-9 and every class > 1e-9; (c) the effect state is (σ, 0, 0) and no cause value is below −1e-12, at every point.

**Reported, not scored:** sia Φ against the true minimum over the SET_UNI/BI partitions (smallest Φ/E, ties to the larger Φ).

## Limits

- Part 1's proof is for the one-hub model with equal voter reliability and fixed state 0…0; ρθ depends on the table only through f, and the set-only region analysis uses the table-specific formulas of #1543 (X and Y, three voters).
- p = ½ and q = 0 are limits, not points; η_sup is not attained.
- Part 2: n = 2 only; four non-dummy f < ½ tables in PyPhi; XOR, XNOR and f > ½ tables formula-only; no reliability ε vectors, dummy tables, six voters, κ or the fifth-voter threshold.
- The identity and monotonicity are also proved in the text above; H2 and H3 check the transcription of the algebra, not the proof's logic.

## Prediction table (144 points)

Columns: "singles toward sigma" has one sign per voter (+ means that single moves the reading toward σ); "pair interaction toward sigma" means sΔ_01 > 0; "voter sets" lists the sets whose gain G_K is positive; Phi_sa is the predicted all-cuts minimum (`-` means negative).

| rule | p | q | eta | sigma | singles toward sigma | pair interaction toward sigma | voter sets that move the reading toward sigma | set-only | all-away | Phi_sa | sign |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0001 | 0.05 | 0.3 | 0.05 | 0 | -- | no | - | no | yes | 8.603024e-03 | + |
| 0001 | 0.05 | 0.3 | 0.1 | 0 | -- | no | - | no | yes | 1.542731e-02 | + |
| 0001 | 0.05 | 0.3 | 0.15 | 0 | -- | no | - | no | yes | 2.038088e-02 | + |
| 0001 | 0.05 | 0.3 | 0.2 | 0 | -- | no | - | no | yes | 2.339350e-02 | + |
| 0001 | 0.05 | 0.3 | 0.25 | 0 | -- | no | - | no | yes | 2.441779e-02 | + |
| 0001 | 0.05 | 0.3 | 0.3 | 0 | -- | no | - | no | yes | 2.343123e-02 | + |
| 0001 | 0.05 | 0.3 | 0.35 | 0 | -- | no | - | no | yes | 2.043907e-02 | + |
| 0001 | 0.05 | 0.3 | 0.4 | 0 | -- | no | - | no | yes | 1.547859e-02 | + |
| 0001 | 0.05 | 0.3 | 0.45 | 0 | -- | no | - | no | yes | 8.625038e-03 | + |
| 0001 | 0.2 | 0.12 | 0.05 | 0 | -- | no | - | no | yes | 7.417043e-03 | + |
| 0001 | 0.2 | 0.12 | 0.1 | 0 | -- | no | - | no | yes | 1.327574e-02 | + |
| 0001 | 0.2 | 0.12 | 0.15 | 0 | -- | no | - | no | yes | 1.751281e-02 | + |
| 0001 | 0.2 | 0.12 | 0.2 | 0 | -- | no | - | no | yes | 2.008058e-02 | + |
| 0001 | 0.2 | 0.12 | 0.25 | 0 | -- | no | - | no | yes | 2.094767e-02 | + |
| 0001 | 0.2 | 0.12 | 0.3 | 0 | -- | no | - | no | yes | 2.010009e-02 | + |
| 0001 | 0.2 | 0.12 | 0.35 | 0 | -- | no | - | no | yes | 1.754285e-02 | + |
| 0001 | 0.2 | 0.12 | 0.4 | 0 | -- | no | - | no | yes | 1.330212e-02 | + |
| 0001 | 0.2 | 0.12 | 0.45 | 0 | -- | no | - | no | yes | 7.428313e-03 | + |
| 0001 | 0.33 | 0.36 | 0.05 | 0 | -- | no | - | no | yes | 3.603501e-03 | + |
| 0001 | 0.33 | 0.36 | 0.1 | 0 | -- | no | - | no | yes | 6.435407e-03 | + |
| 0001 | 0.33 | 0.36 | 0.15 | 0 | -- | no | - | no | yes | 8.474728e-03 | + |
| 0001 | 0.33 | 0.36 | 0.2 | 0 | -- | no | - | no | yes | 9.705918e-03 | + |
| 0001 | 0.33 | 0.36 | 0.25 | 0 | -- | no | - | no | yes | 1.011904e-02 | + |
| 0001 | 0.33 | 0.36 | 0.3 | 0 | -- | no | - | no | yes | 9.710037e-03 | + |
| 0001 | 0.33 | 0.36 | 0.35 | 0 | -- | no | - | no | yes | 8.481056e-03 | + |
| 0001 | 0.33 | 0.36 | 0.4 | 0 | -- | no | - | no | yes | 6.440946e-03 | + |
| 0001 | 0.33 | 0.36 | 0.45 | 0 | -- | no | - | no | yes | 3.605855e-03 | + |
| 0001 | 0.02 | 0.46 | 0.05 | 0 | -- | no | - | no | yes | 6.169161e-03 | + |
| 0001 | 0.02 | 0.46 | 0.1 | 0 | -- | no | - | no | yes | 1.106621e-02 | + |
| 0001 | 0.02 | 0.46 | 0.15 | 0 | -- | no | - | no | yes | 1.462305e-02 | + |
| 0001 | 0.02 | 0.46 | 0.2 | 0 | -- | no | - | no | yes | 1.678755e-02 | + |
| 0001 | 0.02 | 0.46 | 0.25 | 0 | -- | no | - | no | yes | 1.752441e-02 | + |
| 0001 | 0.02 | 0.46 | 0.3 | 0 | -- | no | - | no | yes | 1.681668e-02 | + |
| 0001 | 0.02 | 0.46 | 0.35 | 0 | -- | no | - | no | yes | 1.466800e-02 | + |
| 0001 | 0.02 | 0.46 | 0.4 | 0 | -- | no | - | no | yes | 1.110586e-02 | + |
| 0001 | 0.02 | 0.46 | 0.45 | 0 | -- | no | - | no | yes | 6.186193e-03 | + |
| 1000 | 0.05 | 0.3 | 0.05 | 1 | -- | yes | - | no | no | 8.603024e-03 | + |
| 1000 | 0.05 | 0.3 | 0.1 | 1 | -- | yes | - | no | no | 1.542731e-02 | + |
| 1000 | 0.05 | 0.3 | 0.15 | 1 | -- | yes | - | no | no | 2.038088e-02 | + |
| 1000 | 0.05 | 0.3 | 0.2 | 1 | -- | yes | - | no | no | 2.339350e-02 | + |
| 1000 | 0.05 | 0.3 | 0.25 | 1 | -- | yes | - | no | no | 2.441779e-02 | + |
| 1000 | 0.05 | 0.3 | 0.3 | 1 | -- | yes | - | no | no | 2.343123e-02 | + |
| 1000 | 0.05 | 0.3 | 0.35 | 1 | -- | yes | - | no | no | 2.043907e-02 | + |
| 1000 | 0.05 | 0.3 | 0.4 | 1 | -- | yes | - | no | no | 1.547859e-02 | + |
| 1000 | 0.05 | 0.3 | 0.45 | 0 | ++ | no | 0 1 01 | no | no | -3.228911e-02 | - |
| 1000 | 0.2 | 0.12 | 0.05 | 1 | -- | yes | - | no | no | 7.417043e-03 | + |
| 1000 | 0.2 | 0.12 | 0.1 | 1 | -- | yes | - | no | no | 1.327574e-02 | + |
| 1000 | 0.2 | 0.12 | 0.15 | 1 | -- | yes | - | no | no | 1.751281e-02 | + |
| 1000 | 0.2 | 0.12 | 0.2 | 1 | -- | yes | - | no | no | 2.008058e-02 | + |
| 1000 | 0.2 | 0.12 | 0.25 | 1 | -- | yes | - | no | no | 2.094767e-02 | + |
| 1000 | 0.2 | 0.12 | 0.3 | 1 | -- | yes | - | no | no | 2.010009e-02 | + |
| 1000 | 0.2 | 0.12 | 0.35 | 1 | -- | yes | - | no | no | 1.754285e-02 | + |
| 1000 | 0.2 | 0.12 | 0.4 | 1 | -- | yes | - | no | no | 1.330212e-02 | + |
| 1000 | 0.2 | 0.12 | 0.45 | 0 | ++ | no | 0 1 01 | no | no | -3.432566e-02 | - |
| 1000 | 0.33 | 0.36 | 0.05 | 1 | -- | yes | - | no | no | 3.603501e-03 | + |
| 1000 | 0.33 | 0.36 | 0.1 | 1 | -- | yes | - | no | no | 6.435407e-03 | + |
| 1000 | 0.33 | 0.36 | 0.15 | 1 | -- | yes | - | no | no | 8.474728e-03 | + |
| 1000 | 0.33 | 0.36 | 0.2 | 1 | -- | yes | - | no | no | 9.705918e-03 | + |
| 1000 | 0.33 | 0.36 | 0.25 | 1 | -- | yes | - | no | no | 1.011904e-02 | + |
| 1000 | 0.33 | 0.36 | 0.3 | 1 | -- | yes | - | no | no | 9.710037e-03 | + |
| 1000 | 0.33 | 0.36 | 0.35 | 1 | -- | yes | - | no | no | 8.481056e-03 | + |
| 1000 | 0.33 | 0.36 | 0.4 | 1 | -- | yes | - | no | no | 6.440946e-03 | + |
| 1000 | 0.33 | 0.36 | 0.45 | 0 | ++ | no | 0 1 01 | no | no | -1.038548e-02 | - |
| 1000 | 0.02 | 0.46 | 0.05 | 1 | -- | yes | - | no | no | 6.169161e-03 | + |
| 1000 | 0.02 | 0.46 | 0.1 | 1 | -- | yes | - | no | no | 1.106621e-02 | + |
| 1000 | 0.02 | 0.46 | 0.15 | 1 | -- | yes | - | no | no | 1.462305e-02 | + |
| 1000 | 0.02 | 0.46 | 0.2 | 1 | -- | yes | - | no | no | 1.678755e-02 | + |
| 1000 | 0.02 | 0.46 | 0.25 | 1 | -- | yes | - | no | no | 1.752441e-02 | + |
| 1000 | 0.02 | 0.46 | 0.3 | 1 | -- | yes | - | no | no | 3.175510e-02 | + |
| 1000 | 0.02 | 0.46 | 0.35 | 1 | -- | yes | - | no | no | 2.755907e-02 | + |
| 1000 | 0.02 | 0.46 | 0.4 | 1 | -- | yes | - | no | no | 1.110586e-02 | + |
| 1000 | 0.02 | 0.46 | 0.45 | 1 | -- | yes | - | no | no | 6.186193e-03 | + |
| 0100 | 0.05 | 0.3 | 0.05 | 0 | -+ | yes | 1 | no | no | -1.415772e-02 | - |
| 0100 | 0.05 | 0.3 | 0.1 | 0 | -+ | yes | 1 | no | no | -2.493612e-02 | - |
| 0100 | 0.05 | 0.3 | 0.15 | 0 | -+ | yes | 1 | no | no | -3.249141e-02 | - |
| 0100 | 0.05 | 0.3 | 0.2 | 0 | -+ | yes | 1 | no | no | -3.694933e-02 | - |
| 0100 | 0.05 | 0.3 | 0.25 | 0 | -+ | yes | 1 | no | no | -3.839797e-02 | - |
| 0100 | 0.05 | 0.3 | 0.3 | 0 | -+ | yes | 1 | no | no | -3.688017e-02 | - |
| 0100 | 0.05 | 0.3 | 0.35 | 0 | -+ | yes | 1 | no | no | -3.238586e-02 | - |
| 0100 | 0.05 | 0.3 | 0.4 | 0 | -+ | yes | 1 | no | no | -2.484473e-02 | - |
| 0100 | 0.05 | 0.3 | 0.45 | 0 | -+ | yes | 1 | no | no | -1.411947e-02 | - |
| 0100 | 0.2 | 0.12 | 0.05 | 0 | -+ | yes | 1 | no | no | -1.495207e-02 | - |
| 0100 | 0.2 | 0.12 | 0.1 | 0 | -+ | yes | 1 | no | no | -2.639107e-02 | - |
| 0100 | 0.2 | 0.12 | 0.15 | 0 | -+ | yes | 1 | no | no | -3.444795e-02 | - |
| 0100 | 0.2 | 0.12 | 0.2 | 0 | -+ | yes | 1 | no | no | -3.922544e-02 | - |
| 0100 | 0.2 | 0.12 | 0.25 | 0 | -+ | yes | 1 | no | no | -4.079317e-02 | - |
| 0100 | 0.2 | 0.12 | 0.3 | 0 | -+ | yes | 1 | no | no | -3.918268e-02 | - |
| 0100 | 0.2 | 0.12 | 0.35 | 0 | -+ | yes | 1 | no | no | -3.438267e-02 | - |
| 0100 | 0.2 | 0.12 | 0.4 | 0 | -+ | yes | 1 | no | no | -2.633451e-02 | - |
| 0100 | 0.2 | 0.12 | 0.45 | 0 | -+ | yes | 1 | no | no | -1.492837e-02 | - |
| 0100 | 0.33 | 0.36 | 0.05 | 0 | -+ | yes | 1 | no | no | -4.494357e-03 | - |
| 0100 | 0.33 | 0.36 | 0.1 | 0 | -+ | yes | 1 | no | no | -7.952343e-03 | - |
| 0100 | 0.33 | 0.36 | 0.15 | 0 | -+ | yes | 1 | no | no | -1.040063e-02 | - |
| 0100 | 0.33 | 0.36 | 0.2 | 0 | -+ | yes | 1 | no | no | -1.185949e-02 | - |
| 0100 | 0.33 | 0.36 | 0.25 | 0 | -+ | yes | 1 | no | no | -1.234215e-02 | - |
| 0100 | 0.33 | 0.36 | 0.3 | 0 | -+ | yes | 1 | no | no | -1.185407e-02 | - |
| 0100 | 0.33 | 0.36 | 0.35 | 0 | -+ | yes | 1 | no | no | -1.039233e-02 | - |
| 0100 | 0.33 | 0.36 | 0.4 | 0 | -+ | yes | 1 | no | no | -7.945149e-03 | - |
| 0100 | 0.33 | 0.36 | 0.45 | 0 | -+ | yes | 1 | no | no | -4.491338e-03 | - |
| 0100 | 0.02 | 0.46 | 0.05 | 0 | -+ | yes | 1 | no | no | -8.983464e-03 | - |
| 0100 | 0.02 | 0.46 | 0.1 | 0 | -+ | yes | 1 | no | no | -1.581703e-02 | - |
| 0100 | 0.02 | 0.46 | 0.15 | 0 | -+ | yes | 1 | no | no | -2.060312e-02 | - |
| 0100 | 0.02 | 0.46 | 0.2 | 0 | -+ | yes | 1 | no | no | -2.342456e-02 | - |
| 0100 | 0.02 | 0.46 | 0.25 | 0 | -+ | yes | 1 | no | no | -2.433966e-02 | - |
| 0100 | 0.02 | 0.46 | 0.3 | 0 | -+ | yes | 1 | no | no | -2.337710e-02 | - |
| 0100 | 0.02 | 0.46 | 0.35 | 0 | -+ | yes | 1 | no | no | -2.053070e-02 | - |
| 0100 | 0.02 | 0.46 | 0.4 | 0 | -+ | yes | 1 | no | no | -1.575433e-02 | - |
| 0100 | 0.02 | 0.46 | 0.45 | 0 | -+ | yes | 1 | no | no | -8.957220e-03 | - |
| 0010 | 0.05 | 0.3 | 0.05 | 0 | +- | yes | 0 | no | no | -1.415772e-02 | - |
| 0010 | 0.05 | 0.3 | 0.1 | 0 | +- | yes | 0 | no | no | -2.493612e-02 | - |
| 0010 | 0.05 | 0.3 | 0.15 | 0 | +- | yes | 0 | no | no | -3.249141e-02 | - |
| 0010 | 0.05 | 0.3 | 0.2 | 0 | +- | yes | 0 | no | no | -3.694933e-02 | - |
| 0010 | 0.05 | 0.3 | 0.25 | 0 | +- | yes | 0 | no | no | -3.839797e-02 | - |
| 0010 | 0.05 | 0.3 | 0.3 | 0 | +- | yes | 0 | no | no | -3.688017e-02 | - |
| 0010 | 0.05 | 0.3 | 0.35 | 0 | +- | yes | 0 | no | no | -3.238586e-02 | - |
| 0010 | 0.05 | 0.3 | 0.4 | 0 | +- | yes | 0 | no | no | -2.484473e-02 | - |
| 0010 | 0.05 | 0.3 | 0.45 | 0 | +- | yes | 0 | no | no | -1.411947e-02 | - |
| 0010 | 0.2 | 0.12 | 0.05 | 0 | +- | yes | 0 | no | no | -1.495207e-02 | - |
| 0010 | 0.2 | 0.12 | 0.1 | 0 | +- | yes | 0 | no | no | -2.639107e-02 | - |
| 0010 | 0.2 | 0.12 | 0.15 | 0 | +- | yes | 0 | no | no | -3.444795e-02 | - |
| 0010 | 0.2 | 0.12 | 0.2 | 0 | +- | yes | 0 | no | no | -3.922544e-02 | - |
| 0010 | 0.2 | 0.12 | 0.25 | 0 | +- | yes | 0 | no | no | -4.079317e-02 | - |
| 0010 | 0.2 | 0.12 | 0.3 | 0 | +- | yes | 0 | no | no | -3.918268e-02 | - |
| 0010 | 0.2 | 0.12 | 0.35 | 0 | +- | yes | 0 | no | no | -3.438267e-02 | - |
| 0010 | 0.2 | 0.12 | 0.4 | 0 | +- | yes | 0 | no | no | -2.633451e-02 | - |
| 0010 | 0.2 | 0.12 | 0.45 | 0 | +- | yes | 0 | no | no | -1.492837e-02 | - |
| 0010 | 0.33 | 0.36 | 0.05 | 0 | +- | yes | 0 | no | no | -4.494357e-03 | - |
| 0010 | 0.33 | 0.36 | 0.1 | 0 | +- | yes | 0 | no | no | -7.952343e-03 | - |
| 0010 | 0.33 | 0.36 | 0.15 | 0 | +- | yes | 0 | no | no | -1.040063e-02 | - |
| 0010 | 0.33 | 0.36 | 0.2 | 0 | +- | yes | 0 | no | no | -1.185949e-02 | - |
| 0010 | 0.33 | 0.36 | 0.25 | 0 | +- | yes | 0 | no | no | -1.234215e-02 | - |
| 0010 | 0.33 | 0.36 | 0.3 | 0 | +- | yes | 0 | no | no | -1.185407e-02 | - |
| 0010 | 0.33 | 0.36 | 0.35 | 0 | +- | yes | 0 | no | no | -1.039233e-02 | - |
| 0010 | 0.33 | 0.36 | 0.4 | 0 | +- | yes | 0 | no | no | -7.945149e-03 | - |
| 0010 | 0.33 | 0.36 | 0.45 | 0 | +- | yes | 0 | no | no | -4.491338e-03 | - |
| 0010 | 0.02 | 0.46 | 0.05 | 0 | +- | yes | 0 | no | no | -8.983464e-03 | - |
| 0010 | 0.02 | 0.46 | 0.1 | 0 | +- | yes | 0 | no | no | -1.581703e-02 | - |
| 0010 | 0.02 | 0.46 | 0.15 | 0 | +- | yes | 0 | no | no | -2.060312e-02 | - |
| 0010 | 0.02 | 0.46 | 0.2 | 0 | +- | yes | 0 | no | no | -2.342456e-02 | - |
| 0010 | 0.02 | 0.46 | 0.25 | 0 | +- | yes | 0 | no | no | -2.433966e-02 | - |
| 0010 | 0.02 | 0.46 | 0.3 | 0 | +- | yes | 0 | no | no | -2.337710e-02 | - |
| 0010 | 0.02 | 0.46 | 0.35 | 0 | +- | yes | 0 | no | no | -2.053070e-02 | - |
| 0010 | 0.02 | 0.46 | 0.4 | 0 | +- | yes | 0 | no | no | -1.575433e-02 | - |
| 0010 | 0.02 | 0.46 | 0.45 | 0 | +- | yes | 0 | no | no | -8.957220e-03 | - |
