# ergodic_shifted_cycle_remainder — pre-registered hypotheses

**Study:** Wave 2 follow-up to O14 (`ergodic_transient_excess`, PR #1568)
**Committed before any study code or data runs.** Do not amend after running.
**Exact IIT 4.0 engine:** PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, one-file `graphillion` stub disclosed; exact system Φ does not invoke `graphillion`).

## Background & exact algebraic decomposition

In Wave 1 (`ergodic_transient_excess`), pure transient excess `gap_trans_only` failed to absorb the basin-mode EoA gap (`gap_party`) at `T = 64`. Post-hoc inspection revealed that even when every attractor period `p` divides `T`, an off-attractor initial state `x` with transient length `τ(x)` enters its cycle `C` of period `p` with shifted remaining on-cycle steps

```
r(x, T) = (T − τ(x)) mod p
```

which is nonzero whenever `p ∤ (T − τ(x))`. For each party bit `i ∈ P` and horizon `T ≥ max_x τ(x)`, the exact finite-horizon trajectory mean is

```
x̄_T^(i)(x) = μ_C^(i) + (1 / T) · [ D_trans^(i)(x) + D_cyc^(i)(x, T) ]
```

where:
- `D_trans^(i)(x) = Σ_{t=0}^{τ(x)-1} (x_{t,i} − μ_C^(i))` is the horizon-independent signed off-attractor transient excess;
- `D_cyc^(i)(x, T) = Σ_{k=0}^{r(x,T)-1} (c_{(e(x)+k) mod p, i} − μ_C^(i))` is the **transient-shifted** on-cycle remainder;
- `D_cyc_unshifted^(i)(x, T)` uses the unshifted remainder `r_0(x, T) = T mod p` instead of `r(x, T)`.

Let `MAD_basin(u)` be the uniform average over `x ∈ {0,1}^n` of `|u(x) − mean_{y ∈ B(x)} u(y)|`, averaged over party bits `i ∈ P`. Then for every deterministic Boolean form and horizon `T`:

1. **Exact L1 three-way decomposition:**
   ```
   gap_party(T) = gap_trans(T) + gap_cyc_shifted(T) + gap_interf(T)
   ```
   where `gap_trans(T) = MAD_basin(D_trans)/T`, `gap_cyc_shifted(T) = MAD_basin(D_cyc)/T`, and `gap_interf(T) = gap_party(T) − gap_trans(T) − gap_cyc_shifted(T) ≤ 0` (exact L1 triangle-inequality interference).
2. **Net shifted-cycle contribution (Wave 1 post-hoc signal):**
   ```
   Δ_shift(T) = gap_party(T) − gap_trans(T) = gap_cyc_shifted(T) + gap_interf(T)
   ```
3. **Unshifted phase-aligned counterfactual:**
   ```
   gap_unshifted(T) = MAD_basin(D_trans + D_cyc_unshifted(·, T)) / T
   ```
   which removes ONLY the `−τ(x) mod p` shift while retaining both `D_trans` and `T mod p`.
4. **Exact L2 variance-covariance decomposition:**
   ```
   Var_basin(D_trans + D_cyc) = Var_basin(D_trans) + Var_basin(D_cyc) + 2 · Cov_basin(D_trans, D_cyc)
   ```
   averaged over party bits.

## Frozen experimental design

- **Horizons:** `T ∈ {32, 60, 64, 120, 128}`.
  - `32, 64, 128` are powers of 2 (`64` is the Wave 1 primary horizon).
  - `60 = lcm(1..6)` divides every attractor period `p ∈ {1, 2, 3, 4, 5, 6}`.
  - `120 = lcm(1..6, 8, 10, 12)` divides every attractor period `p ≤ 12` except `7, 9, 11`.
- **Instrument controls (4 deterministic anchor forms):**
  1. `ctrl_conjunctive_triad` (`n=3`, AND-hub triad): exact IIT-4.0 `whole_phi = 2.000000`.
  2. `ctrl_xor_triad` (`n=3`, XOR-hub triad): exact IIT-4.0 `whole_phi = 0.500000`.
  3. `ctrl_pure_cycle_3` (`n=3`, directed 3-cycle `W<-C, S<-W, C<-S`): exact IIT-4.0 `whole_phi = 2.000000`, `τ(x) ≡ 0`, `gap_trans(T) = 0` for all `T`, `gap_party(60) = gap_party(120) = 0`, and `gap_party(64) > 0`.
  4. `ctrl_dyadic_chain_3` (`n=3`, open chain `W<-0, S<-W, C<-S`): exact IIT-4.0 `whole_phi = 0.000000`.
- **Panel A (42 forms):** Frozen panel from `org_frontier.studies.ergodic_gap_decomposition.analyze_decomposition.build_panel(ci=False)`.
- **Panel B_new (100 fresh `n = 3` forms, seed `20261218`):** Drawn via `build_random_n3(20261218, 100, ban)` where `ban` excludes all `n = 3` forms in Panel A AND all 100 forms in Wave 1's Panel B (`seed = 20261217`). Classified fresh with exact IIT-4.0 PyPhi.
- **Panel C_n4 (80 fresh `n = 4` forms, seed `20261219`):** `LABELS4 = ("W", "S", "C1", "C2")`, parties `("W", "C1", "C2")`, mediator `"S"`. Disjoint from Panel A's `n = 4` forms. Each node independently draws with probability 0.5 a 2-input gate from `GATE_PALETTE` on a uniformly chosen pair of distinct nodes, and with probability 0.5 a 3-input gate from `("AND3", "OR3", "XOR3", "MAJ3", "NAND3", "NOR3")` on a uniformly chosen triple of distinct nodes. Classified fresh with exact IIT-4.0 PyPhi.
- **Inference:** Rank AUC with 2,000-draw two-sided permutation p-values (fixed seed) and 2,000-draw bootstrap 95% CIs; Spearman `ρ` with two-sided permutation p-values; L2-regularized/standard logistic regression mediation battery (`SHRINK_PASS: |β_adj / β_raw| ≤ 0.50`).
- **Tolerances:** `IDENTITY_TOL = 1e-12`, `PHI_MATCH_TOL = 1e-6`, `PHI_EPS = 1e-6`.

## Pre-registered hypotheses & pass/refute criteria

### H0 — Instrument controls & Panel A baseline replication
- All 4 anchor controls match their exact IIT-4.0 `whole_phi` within `1e-6`, and `ctrl_pure_cycle_3` satisfies `gap_trans(T) < 1e-12` for all `T`, `gap_party(60) < 1e-12`, `gap_party(120) < 1e-12`, and `gap_party(64) > 0`.
- Panel A reproduces committed `gap_party(64)` on `42/42` forms within `1e-12`, committed `whole_phi` on `42/42` forms within `1e-6`, `AUC = 0.7294` (±`1e-4`, perm `p < 0.05`), and `ρ = 0.3304` (±`1e-4`, `p < 0.05`).

### H1 — Exact three-way algebraic identity & survival of shifted remainders under `p | T`
Across all 222 panel forms (Panel A + Panel B_new + Panel C_n4) and all 5 horizons `T ∈ {32, 60, 64, 120, 128}`:
1. `max |gap_party(T) − (gap_trans(T) + gap_cyc_shifted(T) + gap_interf(T))| < 1e-12`.
2. `max gap_interf(T) ≤ 1e-12`.
3. `max |Var_basin(D_tot) − (Var_basin(D_trans) + Var_basin(D_cyc) + 2·Cov_basin(D_trans, D_cyc))| < 1e-12`.
4. Among forms where every attractor period divides `T`, `max |gap_unshifted(T) − gap_trans(T)| < 1e-12`, AND a strictly positive fraction (`> 0`) of those period-divisible forms on EVERY panel have `gap_cyc_shifted(T) > 1e-12` at `T = 60` and `T = 120`.

### H2 — Horizon invariance across powers of 2 and highly divisible horizons
On BOTH Panel A (`n = 42`) and Panel B_new (`n = 100`):
- `gap_party(T)` achieves `AUC ≥ 0.65` and two-sided permutation `p < 0.05` at **all five** horizons `T ∈ {32, 60, 64, 120, 128}`.

### H3 — Out-of-sample replication of the shifted-cycle contribution `Δ_shift(T)` on fresh `n = 3` (Panel B_new)
On Panel B_new (`n = 100`, seed `20261218`), at BOTH `T = 64` and `T = 120`:
1. `Δ_shift(T) = gap_party(T) − gap_trans(T)` achieves `AUC ≥ 0.65` with permutation `p < 0.05`.
2. `AUC(gap_party(T)) > AUC(gap_trans(T))` AND `AUC(gap_party(T)) > AUC(gap_unshifted(T))`.
3. In a bivariate logistic regression `triadic ~ z(gap_trans(T)) + z(Δ_shift(T))`, the standardized coefficient on `Δ_shift(T)` is strictly positive and statistically significant (`p < 0.05`).

### H4 — Phase-alignment control (`τ(x) mod p` mediation test)
Define two pure phase-alignment covariates for each form and horizon `T`:
- `frac_phase_misaligned`: fraction of states `x ∈ {0,1}^n` with `p(x) > 1` and `τ(x) mod p(x) ≠ 0`;
- `phase_disp_within_basin(T)`: mean within-basin standard deviation of `r(x, T) = (T − τ(x)) mod p(x)` normalized by `p(x)` (i.e. `r(x, T) / p(x)`), averaged across states weighted by basin size.

**Pass criterion (PHASE_EXPLAINS):** On Panel B_new (`n = 100`), at BOTH `T = 64` and `T = 120`, controlling for `[gap_trans(T), frac_phase_misaligned, phase_disp_within_basin(T)]` shrinks the logistic regression coefficient on `gap_party(T)` by at least 50% (`|β_adj / β_raw| ≤ 0.50`) AND reduces partial Spearman `ρ(gap_party(T), Φ | controls)` below `0.15`.
**Refutation interpretation:** Refutation means the residual `gap_party(T)` signal survives pure `τ(x) mod p` phase-alignment controls, pointing to state-bit polarity / constructive interference between `D_trans` and `D_cyc` rather than phase dispersion alone.

### H5 — Cross-size generalization to fresh `n = 4` (Panel C_n4, 80 forms, exact IIT-4.0 PyPhi)
On Panel C_n4 (`n = 80`, seed `20261219`):
1. `gap_party(T)` achieves `AUC ≥ 0.65` and permutation `p < 0.05` at BOTH `T = 64` and `T = 120`.
2. `Δ_shift(T)` achieves `AUC ≥ 0.60` and permutation `p < 0.05` at `T = 64` or `T = 120`.
3. State-level Φ localization replicates on `n = 4`: among forms with reachable transient states, `ρ(gap_trans(64), phi_trans_mean) > ρ(gap_trans(64), phi_attr_mean)` AND `ρ(gap_trans(64), phi_trans_mean) > 0.25` (`p < 0.05`).

### H6 — Tie-robustness & mandatory PyPhi upstream audit
1. Across Panel A (`n = 42`) and Panel B_new (`n = 100`), using the strict tie-invariant triadic verdict `binds_every` (all tied maximal intrinsic-information `(cause, effect)` states yield `Φ > PHI_EPS`), `AUC(gap_party(64), binds_every) ≥ 0.65` with permutation `p < 0.05` on both panels.
2. Every PyPhi bug, warning, tie-spread event, negative-Φ permutation asymmetry, unreachable-state exception, and performance bottleneck observed across all 226 evaluated systems (4 controls + 222 panel forms) is logged to `results/pyphi_audit.json` with exact file/line references and minimal reproducers.
