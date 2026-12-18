# ergodic_transient_excess — findings

**Verdict: GAP_STILL_UNEXPLAINED** (pre-registered H0 and H3 SUPPORTED; H1, H2, H4, and H5 REFUTED).

**Disclosure:** Exact IIT 4.0 Φ runs used PyPhi pinned at `b78d0e342` (`1.2.1.dev1470+gb78d0e342`) in `/workspace/obgs-venv/bin/python` (`--jobs 2`), where `graphillion` is a one-file import stub; exact system Φ (`pyphi.new_big_phi.sia` and `system_intrinsic_information`) does not call it. Pre-registered hypotheses were committed first (`6253edc7f`), before any study code or computation; not amended.

## Headline summary

1. **The basin-mode EoA gap is real out of sample (not a 42-form panel quirk).** On 100 fresh random `n = 3` Boolean forms (Panel B, seed `20261217`, disjoint from Panel A, classified fresh with exact IIT-4.0 PyPhi), `gap_party` at `T = 64` separates triadic (29) from dyadic (71) forms with **AUC = 0.7710** (95% bootstrap CI **[0.6763, 0.8560]**, two-sided permutation **p = 0.0000** over 2,000 draws) and Spearman **ρ(gap_party, Φ) = 0.4160 (p = 0.0000)**.
2. **Exact algebraic identity verified to machine precision (`1.821e-17`).** For every form on both panels,
   `gap_party = (1/T) · MAD_within_basin(D_trans(x) + D_cyc(x, T))`,
   where `D_trans(x)` is the signed off-attractor transient excess and `D_cyc(x, T)` is the **transient-shifted** on-cycle remainder over `(T - τ(x)) mod p` steps.
3. **Why H1, H2, and H5 were refuted — and what the refutation pinpointed (post hoc).** We predicted that pure transient excess `gap_trans_only` (dropping `D_cyc`) would nearly equal `gap_party` and absorb the triadic link, especially when all attractor periods divide `T = 64`. That failed because even when `p | 64` (e.g., `p = 2` or `4`), an off-attractor start with transient length `τ(x)` not divisible by `p` leaves `(T - τ(x)) mod p ≠ 0` — so `D_cyc(x, T)` is **still nonzero** (on 23/42 forms in Panel A and 59/100 in Panel B, despite 37/42 and 80/100 having all periods divide 64). Dropping `D_cyc` drops Panel A AUC from **0.7294** to **0.6565** (`p = 0.0835`) and Panel B AUC from **0.7710** to **0.6117** (`p = 0.0755`), and controlling for `gap_trans_only` *increases* the logistic coefficient on `gap_party` (β ratio **3.245** on Panel A, **2.881** on Panel B). Post-hoc inspection shows the difference `gap_party − gap_trans_only` (the transient-shifted cycle remainder and its interference with `D_trans`) carries substantial triadic signal on both panels: Panel A AUC **0.6894** (`p = 0.0230`), Panel B AUC **0.6996** (`p = 0.0000`).
4. **Exact IIT-4.0 state-level Φ lives where transients live (H3 SUPPORTED).** Recomputed exact IIT-4.0 `whole_phi` matches the committed basin CSV on all **42/42** forms. On Panel A, `gap_trans_only` correlates strongly with **off-attractor reachable mean Φ** (**ρ = 0.5794, p = 0.0015, n = 28** forms with reachable transient states) and near zero with **on-attractor mean Φ** (**ρ = 0.0972, p = 0.5525, n = 42**).
5. **Immune to PyPhi arbitrary state tie-breaking (H4 clause 1); MIP cut-count separation caveat (H4 clause 2).** On Panel A, **0/42** forms have a tie-dependent triadic verdict; `AUC(gap_party, binds_every)` is unchanged at **0.7294 (p = 0.0075)**. H4 failed its second clause only because `mip_cut_diversity` (count of distinct MIP cuts across `Φ > 0` reachable states) is identically `0` on all dyadic forms and `≥ 1` on all triadic forms, producing quasi-complete separation in logistic regression (`mip_div_ratio = 0.0451`, `mip_iso_ratio = 55.38`).

## Hypothesis verdicts

| hypothesis | result | key numbers |
|---|---|---|
| H0 baseline replication (Panel A, n=42) | **SUPPORTED** | `gap_match = 42/42`, AUC **0.7294** [0.5600, 0.8624], p **0.0075**, ρ **0.3304** (p **0.0250**) |
| H1 transient-excess dominance (Panel A) | **REFUTED** | `max_exact_diff = 1.821e-17` (pass), but `max_div_trans_diff = 0.002808`, `r = 0.9453`, AUC(`gap_trans_only`) **0.6565** (p 0.0835), β ratio **3.2454** |
| H2 party-bit transient deviation driver (Panel A) | **REFUTED** | AUC(`party_trans_dev_mean`) **0.6518** (p 0.0875), β ratio **0.9980**, partial ρ **0.2613**; AUC(`med_trans_dev_mean`) **0.5153** |
| H3 exact IIT-4.0 off-attractor vs on-attractor Φ (Panel A) | **SUPPORTED** | `phi_match = 42/42`, ρ(`gap_trans_only`, `phi_trans_mean`) **0.5794** (p **0.0015**, n=28) vs ρ(`gap_trans_only`, `phi_attr_mean`) **0.0972** (p **0.5525**) |
| H4 tie-robustness & MIP cut audit (Panel A) | **REFUTED** | `binds_every` AUC **0.7294** (p **0.0075**, 0 tie-dependent verdicts); `mip_cut_diversity` quasi-complete separation gave β ratio **0.0451** |
| H5 out-of-sample replication (Panel B, n=100) | **REFUTED** | Baseline replicates strongly: AUC(`gap_party`) **0.7710** [0.6763, 0.8560] (p **0.0000**), ρ **0.4160** (p **0.0000**); but `gap_trans_only` (`r = 0.8570`, β ratio **2.8813**) and `party_trans_dev_mean` (AUC **0.5610**, β ratio **2.3895**) do not absorb it |

## Post-hoc diagnostic: transient-shifted cycle remainder & interference

Not pre-registered; computed directly from `results/panel_a_forms.csv` and `results/panel_b_forms.csv`:

| component | Panel A AUC (p) | Panel A ρ with Φ (p) | Panel B AUC (p) | Panel B ρ with Φ (p) |
|---|---:|---:|---:|---:|
| `gap_party` = `MAD(D_trans + D_cyc)/T` | 0.7294 (0.0075) | 0.3304 (0.0250) | 0.7710 (0.0000) | 0.4160 (0.0000) |
| `gap_trans_only` = `MAD(D_trans)/T` | 0.6565 (0.0835) | 0.2277 (0.1385) | 0.6117 (0.0755) | 0.1590 (0.1105) |
| `gap_cyc_only` = `MAD(D_cyc)/T` | 0.5118 (0.9000) | −0.0007 (0.9980) | 0.6831 (0.0020) | 0.2939 (0.0030) |
| `gap_party − gap_trans_only` (interference + shift) | **0.6894 (0.0230)** | **0.3268 (0.0355)** | **0.6996 (0.0000)** | **0.3282 (0.0005)** |

This resolves why `ergodic_cycle_ordering` (`ORDERING_NULL`) saw almost no cycle signal: it evaluated `T mod p` (which is 0 for `p ∈ {1, 2, 4}`), whereas the actual trajectory remainder is `(T − τ(x)) mod p`, which couples transient length `τ(x)` to attractor period `p`. Testing the transient-parity / `(T − τ(x)) mod p` interference mechanism directly is the clean next pre-registered step for O14.

## PyPhi upstream audit (standing rule)

Across all 142 forms (`results/pyphi_audit.json`, 16.13s total PyPhi compute):
1. **Dead-code bug in `pyphi/new_big_phi/__init__.py:351–353`:** Inside `if partitions is None:`, PyPhi checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. That condition is always `False`, so `is_disconnecting_partition` never filters non-disconnecting general partitions (3/64 partitions on a 3-node triad).
2. **Silent state-tie Φ spread in `new_big_phi.sia()` (`pyphi/new_big_phi/__init__.py:369–370`):** 134/142 forms (321 reachable states) had tied maximal intrinsic-information states; on **15/142 forms (20 reachable states)**, tied `(cause, effect)` states gave different Φ values (max spread **1.0000 bit**), flipping the binary triadic verdict on multiple Panel B forms (e.g., `rand3_20261217_30`, `_35`: `phi_every = 0.0`, `phi_some = 1.0`) with no warning.
3. **Ergonomics:** `GeneralSetPartition.cut_matrix(self, n)` (`pyphi/models/cuts.py:301`) requires `n` even though `self.node_indices` is stored on the instance.

## Reproduce

```
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python org_frontier/studies/ergodic_transient_excess/study.py --jobs 2
```
