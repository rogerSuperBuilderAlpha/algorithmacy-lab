# Hypotheses — Proxy & Cascade Failure Modes (O06)

Pre-committed before running any failure-mode anatomy, cut-feature evaluation, or fresh held-out exact IIT-4.0 runs.

## Research question

On unconstrained Boolean coordination forms ($n=4$ and $n=5$), cheap Probe-131 random forests leave a 7.5%–9.0% holistic residual, local fragility/table features (`fn_tail_feature_redesign`) failed to close it, and the lab-default $B=10\%$ margin cascade still leaves a 3.2% miss rate on $n=4$ unc and 10.6% FN|tri on $n=5$ unc.

1. **What exact structural failure modes** produce the false positives (dyadic predicted triadic) and false negatives (triadic predicted dyadic) under the cheap RF and the $B=10\%$ margin cascade?
2. **Do zero-PyPhi, bipartition/directional-cut structural features** (`CUT_FEATURES`, 8 features computed directly from the TPM and connectivity matrix in $O(2^n \cdot 2^{n-1})$) rescue both the always-cheap RF and the $B=10\%$ margin cascade — in-distribution, on fresh held-out $k=2$ samples, on an out-of-family mixed-indegree ($k \in \{1,2,3\}$) family, and under $n=4 \to n=5$ size transfer?

## Panels

| Panel | Description | Size | Seed | Exact Φ source |
| --- | --- | ---: | ---: | --- |
| P1 (`n4_unc_bench`) | Unconstrained $n=4$, $k=2$ | 1000 | 40 | `holistic_residual_n4_unconstrained` (reconstructed & verified) |
| P2 (`n5_unc_bench`) | Unconstrained $n=5$, $k=2$ | 500 | 50 | `holistic_residual_n5_unconstrained` (reconstructed & verified) |
| P3 (`n4_k2_holdout`) | Fresh held-out $n=4$, $k=2$ | 300 | 401 | Live exact IIT-4.0 PyPhi (`b78d0e342`) |
| P4 (`n4_k123_oof`) | Fresh out-of-family $n=4$, $k \in \{1,2,3\}$ | 250 | 402 | Live exact IIT-4.0 PyPhi (`b78d0e342`) |
| P5 (`n5_k2_holdout`) | Fresh held-out $n=5$, $k=2$ | 150 | 501 | Live exact IIT-4.0 PyPhi (`b78d0e342`) |

## Zero-PyPhi Cut-Aware Feature Block (`CUT_FEATURES`, 8 features)

1. `dir_min_cut`: $\min_{\emptyset \subsetneq A \subsetneq V} \min(|E(A\to B)|, |E(B\to A)|)$ on `cm`.
2. `n_min_cuts`: number of unordered bipartitions attaining `dir_min_cut`.
3. `n_active_reach`: number of nodes taking both 0 and 1 across reachable states $R$.
4. `eff_sc_reach`: 1 iff the reachable-state effective connectivity graph (`eff_cm_reach[i,j]=1` iff flipping node $i$ from at least one reachable state $s \in R$ changes $f_j$) is strongly connected.
5. `frac_jac_sc_reach`: fraction of reachable states $s \in R$ whose local 1-bit flip Jacobian $J(s)$ is strongly connected.
6. `min_dircut_tv_mean`: minimum over all $2^n - 2$ directional cuts $A \not\to B$ (marginalizing $A$ uniformly in $B$'s TPM) of the mean total-variation distance between uncut and cut next-state distributions over $s \in R$.
7. `max_state_min_dircut_tv`: $\max_{s \in R} \min_{A \not\to B} \text{TV}(p(\cdot|s), p_{\text{cut}(A\not\to B)}(\cdot|s))$, mirroring the $\max_{s \in R} \min_{\text{cut}}$ quantifier order of `classify_rules`.
8. `min_bipart_ei`: minimum over all bipartitions $(A, B)$ of exact TPM whole-minus-sum mutual information $I(S_t; S_{t+1}) - I(A_t; A_{t+1}) - I(B_t; B_{t+1})$.

## Pre-committed hypotheses and falsification criteria

Protocol: RF(400 trees, `random_state=0`), 5-fold `cross_val_predict` for in-panel evaluations, lab-default `margin_cascade` at $B=10\%$ (top-$B\%$ smallest $|p - 0.5|$).

- **H1 (FP failure-mode anatomy — bottleneck & reachable-state disconnection):** On P1 (`n4_unc_bench`), among Probe-131 always-cheap false positives (dyadic predicted triadic), at least **70%** have `dir_min_cut == 1` OR `eff_sc_reach == 0`, significantly exceeding the rate among true positives (one-sided Fisher exact $p < 0.01$).
  - *Falsified if:* FP rate of (`dir_min_cut == 1` or `eff_sc_reach == 0`) is $< 70\%$ or Fisher $p \ge 0.01$.
- **H2 (Cut-aware features rescue always-cheap RF on $n=4$ unc):** On P1, `BASE + CUT` (18 features) reduces always-cheap miss rate by $\ge 2.0$ pp (from 7.5% to $\le 5.5\%$) AND reduces FN|tri by $\ge 2.5$ pp (from 10.1% to $\le 7.6\%$).
  - *Falsified if:* miss rate $> 5.5\%$ or FN|tri $> 7.6\%$.
- **H3 (Cut-aware features rescue always-cheap RF on $n=5$ unc):** On P2, `BASE + CUT` reduces always-cheap miss rate by $\ge 2.0$ pp (from 9.0% to $\le 7.0\%$) AND reduces FN|tri by $\ge 5.0$ pp (from 24.7% to $\le 19.7\%$).
  - *Falsified if:* miss rate $> 7.0\%$ or FN|tri $> 19.7\%$.
- **H4 (Cut-aware features improve the $B=10\%$ margin cascade):** Inside the lab-default $B=10\%$ margin cascade, `BASE + CUT` reduces post-cascade miss rate on P1 from 3.2% to $\le 2.0\%$ AND reduces post-cascade FN|tri on P2 from 10.6% to $\le 7.5\%$.
  - *Falsified if:* P1 cascade@10% miss $> 2.0\%$ or P2 cascade@10% FN|tri $> 7.5\%$.
- **H5 (Single cut proxy is strong yet beaten by combination):** On P1, the single zero-PyPhi feature `max_state_min_dircut_tv` achieves detection AUC $\ge 0.85$, while still trailing the combined `BASE + CUT` RF by $\ge 0.03$ AUC.
  - *Falsified if:* single-feature AUC $< 0.85$ or AUC gap $< 0.03$.
- **H6 (Fresh held-out, out-of-family, and cross-size transfer):** Trained on P1 ($n=4, k=2$) and evaluated without retraining:
  - **H6a** on fresh P3 ($n=4, k=2$, N=300): `BASE + CUT` beats `BASE` on always-cheap miss rate by $\ge 1.5$ pp.
  - **H6b** on fresh out-of-family P4 ($n=4, k \in \{1,2,3\}$, N=250): `BASE + CUT` beats `BASE` on always-cheap miss rate by $\ge 2.0$ pp AND achieves $B=10\%$ cascade miss rate $\le 4.0\%$.
  - **H6c** on fresh cross-size P5 ($n=5, k=2$, N=150): `BASE + CUT` beats `BASE` on detection AUC by $\ge 0.03$ AND achieves $B=10\%$ cascade miss rate $\le 6.0\%$.
  - *H6 supported if all three sub-claims (H6a, H6b, H6c) hold; otherwise falsified (with per-sub-claim breakdown reported).*
