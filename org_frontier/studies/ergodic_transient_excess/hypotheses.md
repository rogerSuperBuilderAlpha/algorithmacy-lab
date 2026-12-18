# ergodic_transient_excess — pre-registered hypotheses

Registered 2026-12-17, before writing study code or running any computation for this study.
Open question addressed: **O14** ("Why does the ergodic-components gap stay unexplained by phase, path, observable, or panel mechanisms (`GAP_UNEXPLAINED`)?").

## Environment & disclosure

- Exact IIT 4.0 Φ via PyPhi pinned at `b78d0e342` (`1.2.1.dev1470+gb78d0e342`), run with `/workspace/obgs-venv/bin/python`, max `--jobs 2`.
- `graphillion` in `/workspace/obgs-venv` is a one-file import stub; exact system Φ (`pyphi.new_big_phi.sia` and `system_intrinsic_information`) does not call it. Disclosed in `FINDINGS.md` and post.
- Standing PyPhi upstream audit: every warning, tie-break quirk, edge case, or performance bottleneck encountered during the PyPhi runs will be logged and inspected in the installed PyPhi source.

## Background & structural angle

Prior studies on the frozen 42-form panel (`ergodic_eoa_basin`, `ergodic_settling_time`, `ergodic_gap_decomposition`, `ergodic_cycle_ordering`) established:
1. The basin-mode EoA gap at `T = 64` (`noise = 0`) separates whole-form triadic (`Φ_MIP > 0`) from dyadic (`Φ_MIP = 0`) forms (AUC 0.7294, 95% bootstrap CI [0.5600, 0.8624], permutation p 0.0075; Spearman ρ with Φ = 0.3304, p 0.025).
2. Its magnitude scales as `∼1/T` (mean log-log slope −0.9763, mean CV of `gap·T` = 0.0049).
3. Neither mean transient length (`SETTLING_NULL`), nor party oscillation fraction, pre-cycle path diversity, mediator gap, leave-one-group-out (`GAP_UNEXPLAINED`), nor on-cycle phase remainder / flip ordering (`ORDERING_NULL`, AUC 0.5412) absorbs the association.

### Exact algebraic decomposition of the basin-mode EoA gap

For any deterministic Boolean form, observable `f`, and start state `x` in basin `B` draining to attractor cycle `C` of period `p` with cycle mean `μ_C(f)` and transient length `τ(x)`, the length-`T` trajectory sum satisfies (for `T ≥ τ(x)`):

```
T · f̄_T(x) − T · μ_C(f) = D_trans(x) + D_cyc(x, T)
```

where:
- `D_trans(x) = Σ_{t=0}^{τ(x)-1} (f(x_t) − μ_C(f))` is the **signed off-attractor transient excess** (independent of `T`), and
- `D_cyc(x, T) = Σ_{t=0}^{(T - τ(x)) mod p - 1} (f(c_{e(x)+t}) − μ_C(f))` is the **on-cycle phase remainder** (identically 0 whenever `p | (T - τ(x))`).

Because `REFERENCE_BASIN` compares `f̄_T(x)` to the mean of `f̄_T(y)` over `y ∈ B`, the constant `μ_C(f)` cancels identically, giving:

```
T · gap_basin(f, T) = (1 / 2^n) Σ_B Σ_{x ∈ B} | (D_trans(x) + D_cyc(x, T)) − E_{y ∈ B}[D_trans(y) + D_cyc(y, T)] |
```

This splits `gap_basin` into a pure off-attractor transient-excess component:

```
gap_trans_only(f, T) = (1 / T) · MAD_within_basin(D_trans)
```

and a pure cycle-remainder component `gap_cyc_only(f, T) = (1 / T) · MAD_within_basin(D_cyc)`.

Transient *length* `τ(x)` (tested in `ergodic_settling_time`) ignores both the signed discrepancy `f(x_t) − μ_C(f)` and its within-basin dispersion. Cycle ordering (tested in `ergodic_cycle_ordering`) looked only at `D_cyc`, which vanishes on 84 of 89 cycles at `T = 64`. Here we test whether `gap_trans_only` and its structural driver — **party-bit transient deviation** `party_trans_dev_mean = mean_x |D_trans(x)|` — explain `GAP_UNEXPLAINED`, and we run fresh exact IIT-4.0 PyPhi across every state of all 42 forms plus 100 fresh out-of-sample `n = 3` forms to test where Φ lives (off-attractor vs. on-attractor), whether PyPhi state ties or MIP cut topology mediate the link, and whether the mechanism generalizes out of sample.

## Panels & frozen parameters

- **Panel A (frozen 42-form panel):** Exact 42 forms from `ergodic_eoa_basin` / `ergodic_gap_decomposition` (36 `n = 3`, 6 `n = 4`), horizon `T = 64`, `noise = 0.0`, party bits (`W, C` on `n = 3`; `W, C1, C2` on `n = 4`).
- **Panel B (fresh out-of-sample `n = 3` panel):** 100 unique random `n = 3` Boolean forms generated at seed `20261217` from the same 8-gate palette (`AND, OR, XOR, NAND, NOR, XNOR, COPY0, COPY1`) and 3 input pairs `{(0,1), (0,2), (1,2)}`, excluding every `n = 3` form signature in Panel A, classified fresh with exact IIT-4.0 PyPhi.
- Bootstrap and permutation draws: `N_BOOT = 2000`, `N_PERM = 2000`, `PERM_SEED = 20260930` (matching prior studies).
- Shrink rule (matching `ergodic_gap_decomposition` / `ergodic_cycle_ordering`): a covariate mediates `gap_party` iff `|β_partial| / |β_uni| ≤ 0.50` in standardized logistic regression on triadic status **AND** `|partial Spearman ρ(gap_party, Φ | cov)| < |univariate Spearman ρ(gap_party, Φ)|`.

## Pre-registered hypotheses

### H0 — Baseline replication on Panel A
Recomputed `gap_party` matches committed `ergodic_eoa_basin` CSV within `1e-6` on all 42 forms, reproducing AUC = 0.7294 (bootstrap 95% CI lower bound > 0.50, two-sided permutation p < 0.05) and Spearman ρ(gap, Φ) > 0.30 (p < 0.05).
- **Falsification:** Any form mismatch > `1e-6` or failure to reproduce the baseline AUC/p/ρ.

### H1 — Exact algebraic decomposition & transient-excess dominance (Panel A)
1. `gap_exact = (1/T) · MAD_within_basin(D_trans + D_cyc)` matches `gap_party` to `< 1e-12` on all 42 forms.
2. Pure transient-excess `gap_trans_only` has Pearson `r ≥ 0.98` and mean absolute difference `≤ 0.001` against `gap_party`, and matches `gap_party` to `< 1e-12` on every form whose attractor periods all divide `T = 64`.
3. `gap_trans_only` alone achieves AUC `≥ 0.70` (two-sided permutation `p < 0.05`) against triadic status, AND controlling for `gap_trans_only` passes the shrink rule (`|β_partial| / |β_uni| ≤ 0.50` and drop in `|Spearman ρ|`).
- **Falsification:** Any of clauses (1)–(3) fails.

### H2 — Party-bit transient deviation as structural driver (Panel A)
`party_trans_dev_mean` (mean over all `2^n` starts of `|D_trans(x)|`, averaged across party bits) separates triadic from dyadic forms with AUC `≥ 0.65` (two-sided permutation `p < 0.05`) AND passes the shrink rule on `gap_party` (`|β_partial| / |β_uni| ≤ 0.50` and drop in `|Spearman ρ|`). Its mediator counterpart `med_trans_dev_mean` fails to separate (AUC `< 0.60`).
- **Falsification:** `party_trans_dev_mean` fails AUC/p or fails the shrink rule, or `med_trans_dev_mean` achieves AUC `≥ 0.60`.

### H3 — Exact IIT-4.0 state-level location of Φ: off-attractor vs. on-attractor (Panel A)
Computing exact IIT-4.0 `Φ(s)` via PyPhi on every state of all 42 forms:
1. `whole_phi` (max over reachable states) matches the committed basin CSV within `1e-6` on all 42 forms.
2. `gap_trans_only` correlates more strongly with off-attractor reachable mean Φ (`phi_trans_mean`, over forms with ≥1 reachable transient state) than with on-attractor mean Φ (`phi_attr_mean`), with `|ρ(gap_trans_only, phi_trans_mean)| > |ρ(gap_trans_only, phi_attr_mean)|` and `ρ(gap_trans_only, phi_trans_mean) ≥ 0.30` (`p < 0.05`).
- **Falsification:** Exact Φ disagrees with the committed CSV (> `1e-6`), or off-attractor Φ does not exceed on-attractor Φ in correlation with `gap_trans_only`, or fails `ρ ≥ 0.30, p < 0.05`.

### H4 — Exact IIT-4.0 tie-robustness and MIP cut-structure audit (Panel A)
1. Reclassifying all 42 forms with tie-aware exact IIT-4.0 Φ (`phi_every` = min over PyPhi state ties, `binds_every = phi_every > PHI_EPS`): `gap_party` retains AUC `≥ 0.65` (two-sided permutation `p < 0.05`) against `binds_every`.
2. Neither `mip_party_isolation_frac` (fraction of `Φ > 0` reachable states whose MIP isolates a party bit) nor `mip_cut_diversity` (count of distinct MIP cuts across `Φ > 0` reachable states) passes the `≤ 0.50` shrink rule on `gap_party`.
- **Falsification:** `binds_every` AUC < 0.65 or `p ≥ 0.05`, or either MIP cut covariate passes the shrink rule.

### H5 — Out-of-sample replication on Panel B (100 fresh `n = 3` Boolean forms, exact IIT-4.0 PyPhi)
On 100 fresh random `n = 3` Boolean forms (seed `20261217`, disjoint from Panel A):
1. `gap_party` at `T = 64` separates triadic from dyadic forms (AUC `≥ 0.65`, two-sided permutation `p < 0.05`; Spearman `ρ(gap_party, Φ) > 0`, `p < 0.05`).
2. `gap_trans_only` matches `gap_party` (Pearson `r ≥ 0.98`, MAD `≤ 0.001`) and passes the shrink rule on `gap_party`.
3. `party_trans_dev_mean` separates triadic from dyadic forms (AUC `≥ 0.65`, `p < 0.05`) and passes the shrink rule on `gap_party`.
- **Falsification:** Any of clauses (1)–(3) fails on Panel B.

## Overall verdict rule

- `TRANSIENT_EXCESS_EXPLAINS_GAP`: H0, H1, H2, and H5 all SUPPORTED.
- `TRANSIENT_EXCESS_PANEL_ONLY`: H0, H1, and H2 SUPPORTED, H5 REFUTED.
- `ALGEBRAIC_ONLY_NO_STRUCTURAL_DRIVER`: H0 and H1 SUPPORTED, H2 REFUTED.
- `GAP_STILL_UNEXPLAINED`: H0 SUPPORTED, H1 REFUTED.
