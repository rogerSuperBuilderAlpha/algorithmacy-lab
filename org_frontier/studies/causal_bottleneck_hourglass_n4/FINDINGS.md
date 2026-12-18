# Findings: `causal_bottleneck_hourglass_n4`

**Date:** 2026-12-18  
**Branch:** `study/dec18-hourglass-bottleneck-n4`  
**Pre-registration:** `org_frontier/studies/causal_bottleneck_hourglass_n4/hypotheses.md` (Commit 1, pushed before any PyPhi code ran)  
**Engine:** Exact IIT 4.0 (`pyphi.new_big_phi.sia()`, pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`)  
**Scale:** **75 unique 4-node networks**, **13,631 exact `sia()` calls**, **101.51 s** wall-clock runtime.

---

## 1. Executive Summary

We tested whether funneling two human inputs (`H1, H2`) through a single algorithmic choke-point (`A`) to an institutional outcome (`O`) with feedback `O -> {H1, H2}` suppresses whole-system integration, and how adding direct human-to-outcome bypass channels (`b in {0.0, 0.25, 0.5, 0.75, 1.0}`) reshapes both whole-system `Phi_4` and complex membership across `{AND, XOR, MAJ}`.

- **Controls:** **C1 PASS**, **C2 (clamped) PASS** / **C2 (raw) FAIL** (509/1,104 raw relabeling asymmetries up to `0.691271` bits; clamped max `6.66e-16`), **C3 PASS** (`75/75` analytic CM exact matches, `0/77` PyPhi files modified).
- **Hypotheses:** **All 6 pre-registered hypotheses (H1–H6) SUPPORTED.**
- **Core structural result:** Bypassing the choke-point does not act uniformly across coordination rules:
  - Under **`XOR`**, full bypass (`b = 1.0`) **exactly doubles** whole-system `Phi_4` from `0.208351` to `0.416703` bits (`+100.0%`) while keeping the 4-node system as the 100% winning complex.
  - Under **`AND`**, bypass modestly increases `Phi_4` from `0.094279` to `0.102561` bits (`+8.8%`, peaking at `b = 0.50` with `0.124788` bits), while choke-point `A` inclusion drops from `100.0%` to `33.3%`.
  - Under **`MAJ`**, full bypass **collapses whole-system `Phi_4` to `0.000000` bits (`-100.0%`)**: 3-input majority makes `A` causally redundant whenever `H1 = H2`, driving `A` inclusion from `100.0%` to `0.0%` while a human–outcome dyad holds `WinPhi = 0.191630` bits.
  - Without institutional feedback (`f = 0.0`), every hourglass—pure or bypassed—has strictly `Phi = 0.000000` at all scales.
- **PyPhi 4.0 upstream audit:** **8/9** defects reproduced with exact `file:line` provenance in `results/pyphi_audit.json`.

---

## 2. Controls (C1–C3) & Environment Disclosure

| Control | Check | Measured Value | Verdict |
|---|---|---|---|
| **C1** | `eps = 0.50` max-entropy null (6 networks, all 11 subsets x 16 states) | `max_clamped_phi = 0.000000` | **PASS** |
| **C2 (clamped)** | Exhaustive `S_4` node-relabeling (24 perms x 3 rules x 16 states = 1,104 comparisons, 1,152 `sia()` calls) | `0/1,104` asymmetries > `1e-9`; `max_clamped_asym = 6.66e-16` | **PASS** |
| **C2 (raw)** | Same exhaustive `S_4` sweep on unclamped `sia.phi` | `509/1,104` asymmetries > `1e-9`; `max_raw_asym = 0.691271` (`AND`, perm `[1,0,2,3]`, state `[1,0,1,0]`: `-0.926050` vs `-0.234779`) | **FAIL (upstream bug)** |
| **C3** | Analytic CM vs TPM-derived causal CM + SHA-256 integrity of `site-packages/pyphi/**/*.py` | `75/75` exact CM matches; `0/77` PyPhi `.py` files modified (`RECORD` verified; tree SHA-256 `bf01c367f135c821b236469cf8b38c6c735f7b9868be579729b7a662509cf395`) | **PASS** |

**Environment disclosure:** The virtualenv contains an unused minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (401 bytes, raising `RuntimeError` if `setset` is ever called) because `graphillion` could not be compiled on this box. Whole-system `pyphi.new_big_phi.sia()` does not invoke `graphillion`, so this stub was never called during the study.

---

## 3. Hypothesis Verdicts (H1–H6)

| ID | Pre-Registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **H1** | At `f=1.0, eps=0.05`, `b=1.0 > b=0.0` for >=2/3 rules and `XOR` gain >=25% | Gains on 2/3 rules: `XOR` `0.208351 -> 0.416703` (`+100.0%`), `AND` `0.094279 -> 0.102561` (`+8.8%`), `MAJ` `0.087739 -> 0.000000` (`-100.0%`) | **SUPPORTED** |
| **H2** | At `f=0.0, eps=0.05`, all 15 `(rule, b)` have `mean_whole_phi = 0` and `max_subset_phi = 0` | `15/15` networks: `max_whole_phi = 0.000000`, `max_subset_phi = 0.000000` | **SUPPORTED** |
| **H3** | At `f=1.0, eps=0.05` (pooled), `b=0.0` has `A >= 90%` & `A - H >= 10 pp`; `b=1.0` narrows gap by >=50% | `b=0.0`: `A = 100.0%`, `H_avg = 61.1%` (`gap = +38.9 pp`); `b=1.0`: `A = 38.5%`, `H_avg = 65.4%` (`gap = -26.9 pp`, **169.2%** narrowing / sign flip) | **SUPPORTED** |
| **H4** | At `f=1.0, eps=0.05` averaged over 5 `b` levels: `XOR > AND > MAJ` and `XOR/MAJ >= 1.5` | `XOR = 0.254810` > `AND = 0.105162` > `MAJ = 0.033048`; ratio `XOR/MAJ = 7.71x` | **SUPPORTED** |
| **H5** | All 6 corner series monotone non-increasing on `eps in {0.01..0.50}`, `Phi_4(0.50)=0`, `eps=0` coverage < 100% | `6/6` monotone, `6/6` null-zero, `6/6` `eps=0` coverage `24.4%–38.6%` (108–133 unreachable subsets/network; 721 total) | **SUPPORTED** |
| **H6** | Reproduce >= 7 distinct upstream PyPhi 4.0 defects with `file:line` provenance | **8/9** defects reproduced and logged in `results/pyphi_audit.json` | **SUPPORTED** |

---

## 4. Main Grid Results (`eps = 0.05`)

### Full Feedback (`f = 1.0, eps = 0.05`)

| Rule | `b` | Mean `Phi_4` (clamped) | Mean `WinPhi` | Whole Win % | `A` Incl % | `H_avg` Incl % | Both `{H1,H2}` % | Pos States |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `AND` | 0.00 | 0.094279 | 0.642521 | 0.0% | 100.0% | 50.0% | 0.0% | 12/16 |
| `AND` | 0.25 | 0.094217 | 0.501048 | 0.0% | 100.0% | 50.0% | 0.0% | 12/16 |
| `AND` | 0.50 | 0.124788 | 0.222194 | 8.3% | 83.3% | 54.2% | 8.3% | 12/16 |
| `AND` | 0.75 | 0.109968 | 0.191739 | 0.0% | 55.6% | 50.0% | 0.0% | 9/16 |
| `AND` | 1.00 | 0.102561 | 0.220668 | 0.0% | 33.3% | 50.0% | 0.0% | 6/16 |
| `MAJ` | 0.00 | 0.087739 | 0.284394 | 0.0% | 100.0% | 50.0% | 0.0% | 16/16 |
| `MAJ` | 0.25 | 0.051417 | 0.196447 | 0.0% | 100.0% | 50.0% | 0.0% | 16/16 |
| `MAJ` | 0.50 | 0.018241 | 0.160977 | 0.0% | 50.0% | 50.0% | 0.0% | 16/16 |
| `MAJ` | 0.75 | 0.007845 | 0.162404 | 0.0% | 25.0% | 50.0% | 0.0% | 16/16 |
| `MAJ` | 1.00 | 0.000000 | 0.191630 | 0.0% | 0.0% | 50.0% | 0.0% | 12/16 |
| `XOR` | 0.00 | 0.208351 | 0.208351 | 100.0% | 100.0% | 100.0% | 100.0% | 8/16 |
| `XOR` | 0.25 | 0.186268 | 0.186268 | 100.0% | 100.0% | 100.0% | 100.0% | 8/16 |
| `XOR` | 0.50 | 0.208351 | 0.210154 | 50.0% | 50.0% | 100.0% | 100.0% | 8/16 |
| `XOR` | 0.75 | 0.254375 | 0.254375 | 100.0% | 100.0% | 100.0% | 100.0% | 8/16 |
| `XOR` | 1.00 | 0.416703 | 0.416703 | 100.0% | 100.0% | 100.0% | 100.0% | 8/16 |

### Partial Feedback (`f = 0.5, eps = 0.05`)

- **`AND`:** `Phi_4` stays flat at `0.063573` for `b in {0.0, 0.25, 0.5}` then declines to `0.045540` (`b=0.75`) and `0.039047` (`b=1.0`); `A` inclusion drops from `100.0%` to `16.7%`.
- **`MAJ`:** `Phi_4` falls monotonically from `0.076915` (`b=0.0`) to `0.000000` (`b=1.0`); `A` inclusion drops from `100.0%` to `0.0%`.
- **`XOR`:** `Phi_4` dips at intermediate bypass (`0.182650 -> 0.105734` at `b=0.5`) before rising to `0.211469` at `b=1.0`.

### Feedforward (`f = 0.0, eps = 0.05`)

All 15 `(rule, b)` networks produce `Phi_4 = 0.000000` and `max_subset_phi = 0.000000`.

---

## 5. Corner Noise Sweep (`f = 1.0`, `b in {0.0, 1.0}`)

| Series | `eps=0.00` (`cov %`) | `eps=0.01` | `eps=0.05` | `eps=0.15` | `eps=0.30` | `eps=0.50` |
|---|---:|---:|---:|---:|---:|---:|
| `AND b=0.0` | 0.250000 (28.4%) | 0.118333 | 0.094279 | 0.049952 | 0.014569 | 0.000000 |
| `AND b=1.0` | 0.365441 (24.4%) | 0.129456 | 0.102561 | 0.054202 | 0.015980 | 0.000000 |
| `XOR b=0.0` | 0.500000 (31.8%) | 0.241448 | 0.208351 | 0.134099 | 0.050237 | 0.000000 |
| `XOR b=1.0` | 1.000000 (38.6%) | 0.482895 | 0.416703 | 0.268197 | 0.100475 | 0.000000 |
| `MAJ b=0.0` | 0.207519 (31.8%) | 0.100496 | 0.087739 | 0.058257 | 0.023016 | 0.000000 |
| `MAJ b=1.0` | 0.000000 (35.2%) | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

---

## 6. PyPhi 4.0 Upstream Defect Audit (`8/9` Reproduced)

Full machine-readable audit is saved in `results/pyphi_audit.json`.

| Defect ID | Reproduced | Exact Location | Empirical Evidence |
|---|---|---|---|
| `negative_raw_sia_phi` | **YES** | `pyphi/new_big_phi/__init__.py:297-335` | **675** negative raw `sia.phi` calls across sweep; min `-2.260060` |
| `node_relabeling_asymmetry` | **YES** | `pyphi/new_big_phi/__init__.py:297-335` | **509/1,104** raw asymmetries (max `0.691271` on `AND`); `0/1,104` clamped |
| `infer_cm_1e9_ghost_edge` | **YES** | `pyphi/tpm.py:478-488` | `1e-9` perturbation on null TPM infers edge `(0,3)` (`cm.sum() = 4`) |
| `null_phi_structure_missing_node_indices` | **YES** | `pyphi/new_big_phi/__init__.py:519-526, 578-582` | `maximal_complex()` on null net returns `NullPhiStructure` -> `AttributeError` on `.node_indices` |
| `maximal_complex_singleton_winner` | NO | `pyphi/new_big_phi/__init__.py:578-582` | `0/16` singleton winners on `AND, f=1.0, b=0.0, eps=0.05` |
| `conditionally_independent_2d_tpm_crash` | **YES** | `pyphi/tpm.py:329-347` | `ExplicitTPM(tpm_16x4).conditionally_independent()` -> `ValueError` broadcast `(16,4)` vs `(2,2,2,2,4)` |
| `state_unreachable_error_pickle_doubling` | **YES** | `pyphi/exceptions.py:13-19` | **721** live sweep pickle doublings + direct round-trip verification |
| `cut_matrices_symmetric_asymmetry` | **YES** | `pyphi/partition.py:721-747` | **32/63** matrices from `_cut_matrices(4, symmetric=True)` fail `m == m.T` |
| `validate_state_reachable_subset_error` | **YES** | `pyphi/validate.py:121-132` (`subsystem.py:110-111`) | **721** unreachable subset states (50 whole states) across the 6 `eps=0.0` networks |

---

## 7. Reproduction

```bash
# Quick CI check (< 20 s)
PATH="/workspace/obgs-venv/bin:$PATH" PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.causal_bottleneck_hourglass_n4.study --quick --jobs 2

# Full study (75 networks, 13,631 exact sia() calls, ~102 s)
PATH="/workspace/obgs-venv/bin:$PATH" PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.causal_bottleneck_hourglass_n4.study --jobs 2
```
