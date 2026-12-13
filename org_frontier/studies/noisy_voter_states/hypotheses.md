# noisy_voter_states — hypotheses (committed before any code of this study)

Study of the network where **each voter's copy of the hub is flipped with probability ε**, so the states whose voters disagree (e.g. hub 0, voters 1 0 0), which have no possible cause at ε = 0 (#1502), become reachable.
Exact IIT 4.0, PyPhi pin `b78d0e342` (1.2.1.dev1470+gb78d0e342, **stub `graphillion`**, to be disclosed in FINDINGS). No code of this study exists when this file is committed.

## Disclosure of what I looked at before writing this

- #1502's own results and code (mine). I read (did not run) PyPhi's `new_big_phi/__init__.py`, `subsystem.py` (intrinsic_information, evaluate_partition), `repertoire.py` (forward repertoires) and `tpm.backward_tpm` / `validate.state_reachable`. Everything below was derived by hand; I ran no code and no numeric check for this study. The one number I computed in my head is a sanity value (for the rule 1of2, f = 3/4: the effect-state threshold is about P = 0.64 at ε = 0 and 0.75 at ε → ½); it is not used as a criterion.
- Scope: disagreeing states only, plus agreeing states A = (1,1^n), B = (1,0^n), C = (0,1^n) as a comparator. **Not touched:** the dummy-voter tables, the 0…0 state and the high-noise slope study, six voters. Early stopping of `sia` is **not** a research question here (another study audits it); I report PyPhi's `sia` value next to the true minimum over all cuts.

## Model

Nodes: hub S (node 0) and n voters. Next state: S' = 1 with probability P(x; η) = P(rule(y) = 1), where y is the voters x read through independent flips of probability η (as in #1502); **voter_j' = S flipped with probability ε**, independently for each voter (ε = 0 is the #1502 network exactly). 0 < ε < ½.
Rules: the same 8 as #1502 (1of2, 1of3, 1of4, 2of4, w211q2, w2111q2, w3211q2, w3211q3); n ≤ 4 (N = n + 1 ≤ 5).

Notation. State s = (s0, x), x ∈ {0,1}^n, k = number of 1s in x, μ = min(k, n − k) (voters in the minority of x), f = share of 1s in the rule's table (f > ½ for all 8 rules: to be checked, a precondition), P = P(x; η), P_1 = P, P_0 = 1 − P, f_1 = f, f_0 = 1 − f.
θ = ε/(1 − ε), V_0 = (1 − ε)^n, **λ(ε, n) = 1 − log2(1 + θ^n)** (λ → 1 as ε → 0, λ → 0 as ε → ½),
G_λ(p) = p [log2(p/f) + λ] − (1 − p) [log2((1 − p)/(1 − f)) + λ], ℓ = log2(2ε) (< 0), h = log2(2(1 − ε)) (> 0).
t(x) = rule value at x. For a cut: mask M = voters whose input to S is severed (cm[i][0] = 1), J = voters whose input from S is severed (cm[0][j] = 1); nsev = number of severed entries of the cut matrix.

## Derivation (all of it from the definitions; PyPhi's generalized intrinsic difference: ii = selectivity × log2(forward / unconstrained forward))

**Reachability.** p(s | c) = P_{s0}(y_c) · Π_j B(x_j | c0), B(v | c0) = 1 − ε if v = c0 else ε. For ε > 0 every state has p(s | c) > 0 for every previous state c. All 2^N states are reachable; PyPhi's only guard is "total probability exactly 0" (`normalization == 0.0`), so it does not fire. For the small values (ε = 1e-6) the state is merely improbable.

**Effect side (depends on x only through P).** Effect repertoire p(s' | s) = P_{a'} · V(v' | s0), V(v' | c0) = Π_j B(v'_j | c0). Unconstrained forward effect repertoire (the mean over all 2^N current states, a joint, not a product): U(s') = f_{a'} · ½ [V(v' | 0) + V(v' | 1)]. So
ii_e(a', v') = P_{a'} V(v' | s0) [ log2(P_{a'}/f_{a'}) + log2( 2V(v'|s0) / (V(v'|0) + V(v'|1)) ) ]; with m voters of v' differing from s0 the last log is log2(2/(1 + θ^{n−2m})), at most λ (m = 0). Both V and the bracket decrease in m, and at least one hub value has a positive bracket, so the maximum is at m = 0:
- **specified effect state (a*, s0^n)**, a* = 1 iff G_λ(P(x; η)) > 0; ii_e = V_0 · P_a [log2(P_a/f_a) + λ(ε, n)].
- At ε = 0 this is #1502's effect side (λ = 1). The effect state does not see the disagreement: its voters copy the hub s0, not x.
- **Onset.** For η → 0, P → t(x). For f > ½, G_λ(f) = λ(2f − 1) > 0 (at η = ½, P = f), so a* = 1 at η = ½. Hence for monotone rules a switch a*: 0 → 1 exists iff t(x) = 0, at η*(x; ε) solving G_λ(P(x; η)) = 0, i.e. P(x; η*) = P*(f, λ). ε enters **only through λ(ε, n)**, not through x, s0, or the disagreement. P* grows from P*(f, 1) (ε = 0) to f (λ = 0, ε → ½) as λ falls, and for t(x) = 0 P(x; η) rises with η, so η*(x; ε) rises with ε (to ½ as ε → ½). The size of the shift is O(θ^n): tiny for small ε.

**Cause side.** Z = Σ_c p(s | c) = 2^n f_{s0} (β_0 + β_1), β_{c0} = Π_j B(x_j | c0), β_1 = (1 − ε)^k ε^{n−k}, β_0 = ε^k (1 − ε)^{n−k}. The cause repertoire π(c | s) = p(s | c)/Z factorizes: π(c0, y) = [P_{s0}(y)/(2^n f_{s0})] · [β_{c0}/(β_0 + β_1)].
- **specified cause state (c0*, y*)**: y* = 1^n if s0 = 1 else 0^n (monotone rule, every voter pivotal: true for all 8), c0* = the majority value of x (1 if k > n/2, 0 if k < n/2); **if 2k = n the two c0 tie** and PyPhi picks one of them (I do not predict which; later quantities are evaluated at the state PyPhi picked).
- π* = π_y · 1/(1 + θ^{n−2μ}), π_y = P_{s0}(y*; η)/(2^n f_{s0}) (for a tie n − 2μ = 0: factor ½); **ii_c = π* log2(2^N π*)**.
- **As ε → 0 the cause does not vanish**: π* → π_y (or π_y/2 on a tie), ii_c → a finite positive number, while the state's probability falls like ε^μ. (At ε = 0 exactly the state is unreachable and PyPhi raises: #1502.)

**Cuts.** For a cut (M, J): p^cut(s | c) = P^M_{s0}(y) · Π_{j ∈ J} ½ · Π_{j ∉ J} B(x_j | c0), P^M = P_{s0} with the voters of M averaged over {0,1}; p_e^cut similarly with v' = s0^n. Hence
- φ_c(M, J) = π* [ log2(P_{s0}(y*)/g_c(M)) + Σ_{j ∈ J} log2(2 B(x_j | c0*)) ], g_c(M) = mean over y_M of P_{s0}(y_M, y* elsewhere); the first term is ≥ 0, a majority voter in J adds h > 0, **a minority voter in J adds ℓ < 0**;
- φ_e(M, J) = V_0 P_a [ log2(P_a/g_e(M)) + |J| h ], g_e(M) = mean over x_M of P_a(x_M, x elsewhere) (the g_e of #1502);
- φ(cut) = min(φ_c, φ_e), normalized φ / nsev; the weakest cut minimizes (normalized φ, −φ).
So: **negative φ_e needs J = ∅ and g_e(M) > P_a (the #1502 condition, unchanged except through a*)**, while **any disagreeing state has a negative φ_c: μ ≥ 1 minority voters, J ⊇ {a minority voter} with M = ∅**. Φ_true < 0 for every disagreeing state at every ε ∈ (0, ½) and every η, and the effect-side condition no longer decides the sign. For agreeing states (μ = 0) φ_c ≥ 0 for every cut, so Φ_true < 0 iff some M has g_e(M) > P_a(x) (as in #1495).
- **Weakest cut (closed form).** The cuts with M = ∅ are exactly out(S ∪ R): the part S ∪ R cut outward, R ⊆ voters, r = |R|, J = voters ∖ R, nsev = (r + 1)(n − r). Taking R inside the majority (r ≤ n − μ): φ_c = π* [μ ℓ + (n − r − μ) h] and φ_e > 0. Let g(r) = min(φ_c, φ_e)/nsev and r* = argmin over r ∈ {0, …, n − μ} (r = n − μ is the cut in(minority), μ(N − μ) severed).
  **Prediction: the weakest cut is out(S ∪ R*), R* any r*-subset of the majority voters; the tie set has C(n − μ, r*) cuts (plus the cuts of any other r with the same normalized value); Φ_true = π* [μ ℓ + (n − r* − μ) h].** Cuts with M ≠ ∅ add non-negative terms to φ_c and sever more, so are not weakest (expected; a counterexample would refute).
- **ε → 0 limit of Φ.** Φ_true = π* μ log2(2ε) + O(1) → −∞ (the O(1) is π* (n − r* − μ) h; r* depends on (n, μ): the leading-order normalized value is μℓ/((r + 1)(n − r)), which favours the fewest severed entries, e.g. r* = 0 for n = 4, μ = 2, and r* = n − 1 for μ = 1), not the #1502 counterfactual values (which lie in [−0.1713, −0.0017]). The effect-side quantities connect continuously to #1502; the cause side and Φ do not.

## Test points

- Cheap checks (PyPhi system_intrinsic_information, no cut loop): the 168 disagreeing states of the 8 rules, ε ∈ {1e-6, 0.01, 0.1, 0.25, 0.4}, η ∈ {0.15, 0.25, 0.45}, plus, for every (rule, x) with t(x) = 0 and every ε, η*(x; ε) ± 5e-6 (η* from the derived G_λ by scan from 1e-6 in 1e-4 steps and bisection to 1e-13).
- Cut checks, **every partition evaluated by PyPhi's `evaluate_partition`** (SET_UNI/BI, `config.SYSTEM_PARTITION_TYPE`), true minimum by (normalized φ, −φ); and PyPhi's `sia` (default config) beside it:
  - n ≤ 3 rules (1of2, 1of3, w211q2), all disagreeing states (28), ε ∈ {1e-6, 0.05, 0.25, 0.4}, η ∈ {0.15, 0.45};
  - n = 4 rules 1of4 and w3211q3, x ∈ {1000, 1100, 0111}, s0 ∈ {0, 1}, ε ∈ {0.05, 0.25}, η = 0.25 (24 points);
  - comparator: A, B, C of 1of2, 1of3, w211q2, ε ∈ {0.05, 0.25}, η ∈ {0.15, 0.25, 0.45}.
- Derived-list checks without PyPhi (pure arithmetic over the derived partition list): all 168 states × all (ε, η) of the cheap grid.
- Tolerance 1e-9 (absolute) for ii and φ; ties in normalized φ within 1e-12.

## Hypotheses (SUPPORTED only if it holds at every point of its set; otherwise REFUTED, and I report where)

- **H1 (reachable, built without a patch).** At every cheap-grid point (ε > 0) every previous state c has p(s | c) > 0 computed from PyPhi's TPM, and `pyphi.Subsystem(net, s)` is accepted with no patch and no config change.
- **H2 (effect state and ii_e).** PyPhi's specified effect state is (a*, s0^n) and ii_e = V_0 P_a [log2(P_a/f_a) + λ(ε, n)] (abs error ≤ 1e-9) at every cheap-grid point.
- **H3 (onset exists iff t(x) = 0).** For each ε of the grid the derived scan of a*(η) over η ∈ (0, ½) changes sign exactly for the (rule, x) with t(x) = 0 (15 of 84 patterns); f > ½ holds for all 8 rules.
- **H4 (onset location and sides).** At every onset probe PyPhi's effect state is (0, s0^n) at η*(x; ε) − 5e-6 and (1, s0^n) at η*(x; ε) + 5e-6, for both hub values and every ε; at every cheap-grid point of a pattern without an onset it is (1, s0^n).
- **H5 (the onset moves with ε only through λ; continuity).** For each of the 15 patterns η*(x; ε) is non-decreasing over ε ∈ (0, 1e-6, 0.01, 0.05, 0.1, 0.25, 0.4) and strictly increasing from 0.01 on; and |η*(x; 1e-6) − η*(x; 0)| < 1e-9 (η*(x; 0) from the #1502 G). The root equation uses only (f, λ(ε, n), P(x; η)), the same for both hub values.
- **H6 (cause state and ii_c).** PyPhi's specified cause state is (c0*, y*) with c0* = the majority of x when 2k ≠ n, c0* ∈ {0, 1} when 2k = n, and ii_c = π* log2(2^N π*) (abs error ≤ 1e-9) at every cheap-grid point.
- **H7 (ε → 0: the cause stays, the effect connects).** At ε = 1e-6: (a) ii_c is within 1e-5 of its ε → 0 limit π*_0 log2(2^N π*_0) (π*_0 = π_y, or π_y/2 on a tie), and positive; (b) max_c p(s | c) = P_{s0}(y*) ε^μ (1 − ε)^{n − μ} (abs error 1e-9 relative to itself); (c) relative difference between ii_e and #1502's effect-side formula P_a[log2(P_a/f_a) + 1] (with #1502's a) is ≤ 2 n ε at every point where the two a agree.
- **H8 (Φ is negative at every disagreeing state).** True minimum over all cuts (PyPhi's evaluate_partition) < 0 at every cut-check point of the disagreeing states, for all ε in the cut grid and all η; the cause side is the reason: the cut set J ∋ a minority voter has φ_c < 0 and φ_e > 0.
- **H9 (per-cut derivation).** At every cut-check point and for every partition, PyPhi's cause φ equals φ_c(M, J) and its effect φ equals φ_e(M, J) of the formulas above (abs error ≤ 1e-9), where the specified states are PyPhi's own (for a tie c0* is the one PyPhi chose).
- **H10 (weakest cut, closed form).** (a) At every point of the derived-list grid the derived list's minimum has Φ = π* [μ ℓ + (n − r* − μ) h] and its tie set is the C(n − μ, r*) cuts out(S ∪ R*) (for a tie 2k = n both c0 are checked); (b) at every PyPhi cut-check point (ε, η of the cut grid) PyPhi's true minimum equals the same value and cut set.
- **H11 (agreeing comparator).** At A, B, C: every PyPhi per-cut φ_c ≥ −1e-9, and Φ_true < 0 iff some M has g_e(M) > P_a(x) (with PyPhi's a); Φ_true is that of the derived list (abs 1e-9).
- **H12 (sia vs true minimum, descriptive).** I report PyPhi's `sia` Φ and cut and the gap to the true minimum at each cut-check point. Prediction (from #1500, not a new question): `sia` equals the partition scan in PyPhi's list order keeping the smallest (normalized φ, −φ) and **stopping after the first partition with φ ≤ 0**. Scored as a rule; no claim that the stop is "right".
- **H13 (the singular limit).** At every cut-check point with ε = 1e-6, Φ_true is below −0.1713 (the most negative #1502 counterfactual value); and at each cut-check (state, η) with all four ε values, Φ_true rises (becomes less negative) strictly as ε grows through 1e-6 < 0.05 < 0.25 < 0.4 (n = 4 points: 0.05 < 0.25 only).

## Controls (a failed control stops the run)

- **C1.** The study's TPM builder at ε = 0 equals #1502's `input_tpm` (exact array equality) for the 8 rules, and its hub column equals the derived P(x; η) (1e-15); at ε > 0 the voter columns equal ε or 1 − ε by the hub bit.
- **C2.** At ε = 0 exactly: `Subsystem` raises `StateUnreachableError` at all 168 disagreeing states (η = 0.25) and accepts O, A, B, C (replicates #1502; no new claim).
- **C3.** The derived ordered partition list equals PyPhi's list as a sequence for N = 3, 4, 5.

## What would change my mind

If H9 fails the derived cut formulas are wrong and H8/H10 fail for the same reason; if H6 fails on ties only, my tie handling is wrong. H10(b) may fail at ε = 0.4 if an effect-side cut with M ≠ ∅ competes; I expect not, but I have not computed it.

## Amendment 1 (written after reading PyPhi's `utils.is_positive` and before the first run of any code)

H12's stop test. `sia` stops on `utils.is_falsy(sia_result)`, and a result is truthy iff `is_positive(phi)`, i.e. phi is **positive beyond PyPhi's numerical precision** (|phi| below its PRECISION counts as 0). So "φ ≤ 0" in H12 means "not is_positive(φ)", and the predicted `sia` partition is the first one in the scan, in PyPhi's list order, with the smallest (normalized φ, −φ) among the partitions scanned up to and including the first non-positive one. The scoring tolerates ties: `sia`'s partition must be one of the scanned partitions whose key equals the minimum within 1e-12 (normalized) and 1e-9 (φ). Nothing else changes.
