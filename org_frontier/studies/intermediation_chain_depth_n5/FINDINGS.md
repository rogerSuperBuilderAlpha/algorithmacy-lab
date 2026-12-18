# Findings: Multi-Hop Intermediation Chains & Broker Dilution (`intermediation_chain_depth_n5`)

**Date:** 2026-12-18  
**Branch:** `study/dec18-intermediation-chain-n5`  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed; no approximate heuristics).  
**Scope:** **240** exact IIT-4.0 systems (**228** main + **12** Control C1) across `n ∈ {2, 3, 4, 5}`, 4 rule classes (`copy_maj`, `AND`, `XOR`, `noisy_or`), and 3 channel noise levels (`ε ∈ {0.0, 0.05, 0.15}`), evaluating all reachable states and all non-trivial subsets (`|S| >= 2`, 26 subsets at `n = 5`), plus a 60-system un-deduplicated PyPhi 4.0 upstream audit. Full runtime: **2,522.42s** (`--jobs 2`).

## Summary of Controls & Hypothesis Verdicts

| Check | Verdict | Exact Result |
|---|---|---|
| **C1** (Broken `M2` decoupled) | **PASS** | `whole_phi_max == 0.0` on **12 / 12** systems; 0% maximal complexes contain `M2` or span `{A, M1}` and `{M3, B}`. |
| **C2** (`A <-> B` reversal symmetry on `Φ_4 > 0`) | **PASS** | **0 / 153** mismatches across checked positive-`Φ` reversed pairs (`max_diff = 4.44e-16`). |
| **H1** (Chain-depth dilution & local sub-triad capture) | **SUPPORTED** | Full 5-node chain is unique maximal complex on **4 / 278 (1.44%)** positive states in `linear_sym` (bar `< 25%`); standalone `whole_phi_max` declines `L = 2 -> 5` at `ε = 0.05` for **4 / 4** rules (bar `≥ 3/4`). |
| **H2** (Feedback asymmetry threshold `β_back*`) | **SUPPORTED** | `β_back = 0`: **12 / 12** at `0.0`; `β_back = 0.10`: **0 / 12** unique 5-node MC cells; monotone increase (`ρ >= 0.80`) in **12 / 12** `(rule, ε)` series (bar `≥ 9/12`). |
| **H3** (End-to-end bypass beats skip-layer bypass) | **SUPPORTED** | `bypass_end` (`A <-> B`) beats `bypass_mid` (`M1 <-> M3`) on **19 / 24 (79.2%)** matched `γ ∈ {0.5, 1.0}` pairs (`mid` wins 4, 1 tie; bar `≥ 75%`); `γ*_end <= γ*_mid` on **12 / 12** cells. |
| **H4** (Skip-layer broker-triangle capture trap) | **REFUTED** | `bypass_mid(1.0)` excludes at least one endpoint on **293 / 293 (100.00%)** positive states (bar `≥ 50%`), but `bypass_end(1.0)` (`C_5`) still excludes an endpoint on **187 / 283 (66.08%)** positive states (bar `< 25%`) due to monotone/diffusion subchains. |
| **H5** (Rule-class hierarchy & noise sensitivity) | **REFUTED** | `AND`—not `XOR`—peaks highest at `ε = 0.0` (`2.0000` in `linear_sym`, `4.0000` in `C_5` vs `XOR` `0.5000` / `1.0000`), and `XOR` has the *lowest* fractional noise drop `ε: 0 -> 0.15` in `C_5` (**41.84%** vs `copy_maj` **46.01%**, `noisy_or` **64.10%**, `AND` **69.23%**). |
| **H6** (PyPhi 4.0 upstream audit) | **SUPPORTED** | `A <-> B` reversal symmetry breaks on **47 / 60 (78.33%)** symmetric `n = 5` systems (negative `sia.phi` and/or `maximal_complex()`); `min_dircut_tv_ce <= 1e-12` has **0** false negatives and Spearman `ρ = 0.9034` with `whole_phi_max`; ascending-TV pre-ordering cuts median partitions `4.0 -> 2.0`. |

**Tally:** `H1 S, H2 S, H3 S, H4 R, H5 R, H6 S` (4 Supported, 2 Refuted; 2/2 Controls Pass).

---

## 1. Chain-Depth Horizon & Local Sub-Triad Capture (H1)

Adding intermediary layers between endpoints `A` and `B` rapidly dilutes whole-chain integration and hands the global maximal complex to local 2- and 3-node subchains:

| Rule | `L=2` (`ε=0.05`) | `L=3` (`ε=0.05`) | `L=4` (`ε=0.05`) | `L=5` (`ε=0.05`) | `L=5` Unique Full MC (`ε=0.05`) | Dominant MC (`L=5, ε=0.05`) |
|---|---:|---:|---:|---:|---:|---|
| `copy_maj` | 1.6714 | 0.1847 | 0.3218 | 0.2773 | 0 / 32 | `M3B` (tied `AM1`) |
| `AND` | 1.6714 | 1.5334 | 1.5085 | 1.3839 | 0 / 23 | `M3B` (tied `AM1`) |
| `XOR` | 1.6714 | 0.4386 | 0.7542 | 0.4144 | 0 / 16 | `M2M3B` (tied `AM1M2`) |
| `noisy_or` | 1.6714 | 0.9885 | 1.0173 | 0.9477 | 0 / 32 | `M3B` (tied `AM1`) |

- At `L = 2`, the direct `AB` dyad is the unique maximal complex on **100%** of states across all rules and noise levels.
- By `L = 5` (`linear_sym`), across all 12 `(rule, ε)` systems, the full 5-node chain is the unique maximal complex on only **4 / 278 (1.44%)** positive states—all 4 occurring in deterministic `XOR` at `ε = 0.0`. Under any positive channel noise (`ε ∈ {0.05, 0.15}`), **0 / 206 (0.00%)** states make the full 5-node linear chain the unique maximal complex; **260 / 278 (93.5%)** positive states are won or tied by local 2- or 3-node subchains.

## 2. Backward Feedback Asymmetry `β_back` (H2)

At `ε = 0.05`, sweeping backward feedback `β_back: 0.0 -> 1.0` produces strict monotonic growth of `whole_phi_max` in **12 / 12** `(rule, ε)` series:
- `β_back = 0.0` (pure feedforward): `0.0000` on **12 / 12** systems.
- `β_back = 0.10`: `whole_phi_max` stays tiny (`0.0132` `copy_maj`, `0.0304` `AND`, `0.0288` `XOR`, `0.0247` `noisy_or` at `ε = 0.05`), with **0 / 12** cells achieving a unique 5-node maximal complex and the upstream `{A, M1}` dyad dominating.
- Most of the gain arrives only between `β_back = 0.75` and `1.0` (e.g., `AND` jumps `0.4319 -> 1.3839`, `noisy_or` `0.2858 -> 0.9477`).

## 3. End-to-End Bypass (`A <-> B`) vs. Skip-Layer Broker Bypass (`M1 <-> M3`) (H3, H4)

Comparing matched bypass weights `γ ∈ {0.5, 1.0}` across all 12 `(rule, ε)` cells (24 pairs):

| Topology (`γ = 1.0`) | Pooled Pos States | Unique Full 5-Node MC | Endpoint-Excluded States | Local 2/3-Node Capture | Interior Triad `M1M2M3` Wins |
|---|---:|---:|---:|---:|---:|
| `linear_sym` (`γ = 0`) | 278 | **4 (1.44%)** | 274 (98.56%) | 260 (93.53%) | 3 |
| `bypass_mid` (`M1 <-> M3`) | 293 | **0 (0.00%)** | **293 (100.00%)** | **293 (100.00%)** | 20 |
| `bypass_end` (`A <-> B`, `C_5`) | 283 | **60 (21.20%)** | **187 (66.08%)** | 223 (78.80%) | 1 |

- **End-to-end bypass (`A <-> B`) beats skip-layer bypass (`M1 <-> M3`) on 19 / 24 (79.2%) pairs.** The only 4 `bypass_mid` wins occur in `copy_maj` (`ε ∈ {0, 0.05}`), where replacing 2-input average `0.5(u+v)` with crisp 3-input majority `f3(u,v,w)` sharpens transitions; even there, `bypass_mid` yields **0** unique 5-node maximal complexes.
- **Skip-layer `M1 <-> M3` is a 100% endpoint-exclusion trap:** across all 12 `bypass_mid(1.0)` systems, **0 / 293 (0.00%)** states achieve a unique 5-node maximal complex and **293 / 293 (100.00%)** exclude at least one endpoint (`A` or `B`). In `XOR`, adding `M1 <-> M3` leaves `whole_phi_max` completely flat (`0.4144 -> 0.4144` at `ε = 0.05`) and hands **100%** of states to the `{M1, M3}` broker dyad.
- **Why H4 was refuted:** Although `bypass_mid(1.0)` reached **100%** endpoint exclusion, closing the 5-cycle `C_5` (`bypass_end(1.0)`) eliminated endpoint exclusion **only in `XOR` (0 / 48 excluded; 48 / 48 = 100% unique 5-node MC across all noise levels)**. In `copy_maj`, `AND`, and `noisy_or`, local 2-node arcs still outscored `C_5` on **187 / 283 (66.08%)** of pooled positive states.

## 4. Peak Single-State `Φ` vs. State-Space-Wide Core Breadth (H5 Refuted)

H5 predicted `XOR` would peak highest at `ε = 0` and decay fastest under noise. Exact IIT 4.0 refuted both halves and revealed a clean functional split:
- **Peak single-state `Φ_4` at `ε = 0.0` (`linear_sym` / `C_5`):** `AND` (**2.0000 / 4.0000**) > `noisy_or` (**1.1808 / 2.8572**) > `XOR` (**0.5000 / 1.0000**) > `copy_maj` (**0.3320 / 0.6479**). Conjunctive `AND` concentrates high `Φ_4` on the single all-ones state where cause and effect are both unambiguous.
- **Noise resilience (`ε: 0.0 -> 0.15` fractional drop in `C_5`):** `XOR` (**-41.84%**) is the *most* noise-resilient rule, ahead of `copy_maj` (**-46.01%**), `noisy_or` (**-64.10%**), and `AND` (**-69.23%**).
- **Unique 5-node core breadth in `C_5`:** `XOR` achieves **100% (48/48)** unique 5-node maximal-complex survival across all three noise levels, vs **3/43 (7.0%)** for `AND`, **6/96 (6.3%)** for `copy_maj`, and **3/96 (3.1%)** for `noisy_or`.

---

## 5. Mandatory PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`)

Auditing PyPhi 4.0 (`b78d0e342`) across 60 un-deduplicated symmetric `n = 5` systems and the 240-system sweep surfaced **5 concrete upstream issues**:

1. **`PYPHI-CHAIN-01` (High — `pyphi/new_big_phi/__init__.py:368–395`):** Early-stop on negative `sia.phi` breaks `A <-> B` node-reversal invariance on **45 / 60 (75.0%)** symmetric `n = 5` systems (**222** state breaks; worst diff **`2.591159` bits** on `bypass_mid__gamma=1.0__noisy_or__eps=0.0`, state `(1,1,0,0,0)` vs `(0,0,0,1,1)`: `-2.655235` vs `-0.064076`), while `Φ_4 > 0` had **0 / 153** mismatches (`≤ 4.44e-16`). Across the 240-system sweep, PyPhi returned **18,691** negative `sia.phi` values (worst **`-3.710415` bits**).
2. **`PYPHI-CHAIN-02` (Medium — `pyphi/new_big_phi/__init__.py:570–586`):** `maximal_complex()` silently drops tied complexes in `reachable_subsystems` order, breaking `A <-> B` reversal symmetry on **24 / 60 (40.0%)** symmetric systems (**49** breaks; e.g., `chain_depth__L=5__copy_maj__eps=0.0` state `(0,0,0,0,0)` returns `[2,3,4]` on *both* original and reversed networks instead of `[0,1,2]`), and returns `NullPhiStructure` (missing `.node_indices`) on **73** empty-complex calls. Across the sweep, **884** states had silent complex ties.
3. **`PYPHI-CHAIN-03` (Medium — `pyphi/new_big_phi/__init__.py:345–395`):** Default `SET_UNI/BI` partition search at `n = 5` evaluates up to **1,061** partitions without TV pre-ordering. Ascending-TV pre-ordering halved median evaluations on `Φ <= 0` states (**`4.0 -> 2.0`**), though bipartition fallback raised mean evaluations slightly (`8.625 -> 9.6`, speedup `0.990×`) and changed returned negative `sia.phi` on **21 / 40 (52.5%)** states (up to `0.194988` bits). Joint cause-effect `min_dircut_tv_ce <= 1e-12` had **0** false negatives (vs **7** false negatives for effect-only TV) and Spearman `ρ = 0.9034` with `whole_phi_max`.
4. **`PYPHI-CHAIN-04` (High — `pyphi/tpm.py:470–476`):** `ExplicitTPM.infer_cm()` uses exact float `!=` rather than tolerance `atol=1e-12` (0 spurious edges on our clean analytical TPMs, but documented for upstream hardening).
5. **`PYPHI-CHAIN-05` (High — `pyphi/network.py:93–105`):** `Network(tpm, cm=None)` defaults to an all-ones CM, bypassing `connectivity.is_strong()` on decoupled/feedforward `n = 5` chains for a **28.7× slowdown** on `control_c1_decoupled_m2` (`37.27 ms` vs `1.30 ms`) and **41.2× slowdown** on `asym_dir(β=0)` (`33.02 ms` vs `0.80 ms`).

## Reproduction

```bash
python -m org_frontier.studies.intermediation_chain_depth_n5.study --quick --jobs 2
python -m org_frontier.studies.intermediation_chain_depth_n5.study --jobs 2
```
