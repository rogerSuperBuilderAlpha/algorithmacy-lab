# Findings: Directional-Cut TV Dominates Rosas Ψ and Exact CCS-ΦID Across the n = 3, 4 Construct Boundary

**Verdict: 4 supported, 2 informative refutations (`H1 S, H2 S, H3 S, H4 R, H5 R, H6 S`) across 234 exact IIT-4.0 `n = 3, 4` Boolean systems.**

## TL;DR

1. **Directional-cut TV dominates both information-theoretic emergence families (`H1`, `H2` supported).** Across all 234 `n = 3, 4` systems (`185` irreducible, `85` full-core, `39` strongly-connected dyads), the zero-PyPhi feature `max_state_min_dircut_tv` achieves **AUC `0.9580`** and **Spearman `ρ = +0.7539`** for predicting exact IIT-4.0 irreducibility (`Φ > 0`), with **0 / 185 (0.0%) false negatives**. It outperforms every Rosas `Ψ`, Kearney MaxCal `ψ`, Hoel `EI`, and exact CCS-`ΦID` measure on **both** system sizes separately by more than `+0.11` AUC:
   - `n = 3` (`N = 114`): `max_state_min_dircut_tv` **AUC `0.9925`** vs. best competitor `phiid_phi_r_min` **`0.8747`** (`Δ = +0.1178`).
   - `n = 4` (`N = 120`): `max_state_min_dircut_tv` **AUC `0.9344`** vs. best competitor `phiid_phi_r_min` **`0.8222`** (`Δ = +0.1122`).
2. **Information-theoretic proxies misfire severely on strongly-connected dyads (`H3` supported).** Among the **39** strongly-connected reducible systems (`is_strong(cm) == True` and exact `Φ = 0`), exact CCS-`ΦID` `Φ_R > 0` produces **39 / 39 (100.0%)** false positives (e.g., `n4:SC-Rand:20` scores `Φ_R = 1.2562` at `Φ = 0`; `n4:D3:MAJ3` scores `Φ_R = 0.5000` at `Φ = 0`), and Rosas `Ψ_whole > 0` produces **34 / 39 (87.2%)** false positives (`Ψ_max_bin`: **26 / 39 = 66.7%**). By contrast, `max_state_min_dircut_tv > 0` flags only **7 / 39 (17.9%)**, screening **32 / 39 (82.1%)** of strongly-connected dyads cleanly at exact zero.
3. **Why `H4` and `H5` refuted — two sharp structural mechanisms:**
   - **`H4` refuted (spurious binary-macro emergence on non-interacting bits):** `phiid_sts_min > 0` missed **185 / 185 (100.0%)** irreducible systems and `psi_rosas_whole > 0` missed **45 / 185 (24.3%)** (including **29 / 29 = 100%** of pure and joint routed cycles `ND-Cycle` / `A-ND-Cycle`). However, `psi_rosas_max_bin > 0` missed only **16 / 185 (8.6%)** (below the pre-registered `20%` bar) for the exact pathological reason exposed by Control **C1**: on **completely independent non-interacting identity bits (`C1_n3`, `C1_n4`)**, the parity macro `V = XOR_i X_i` yields `Ψ(V) = +1.0000` bit despite zero coupling!
   - **`H5` refuted (bipartition hub-isolation zeroes cross-partition ΦID synergy):** On directive hubs (`D2` and `D3`), Rosas `Ψ_whole`, `Δ_downward`, and `ΦID` `Φ_R` **did** invert exact IIT-4.0 `Φ` (`D2` monotone `AND/OR`: `Φ = 2.0`, `Ψ = 0.1887`, `Φ_R = 0.50` vs. parity `XOR/XNOR`: `Φ = 0.5`, `Ψ = 1.0`, `Φ_R = 1.0`; `D3` monotone `AND3/OR3`: `Φ = 3.0`, `Ψ = 0.1298`, `Φ_R = 0.25` vs. parity `XOR3/XNOR3`: `Φ = 0.25`, `Ψ = 1.0`, `Φ_R = 1.0`). `H5` refuted solely because `phiid_sts_min` and `phiid_syn_total_min` were **exact `0.0000`** on both monotone and parity hubs: the hub-isolating bipartition `({S}, {P1, ..., P_{n-1}})` puts all inputs to `S'` on one side and all inputs to `P_i'` on the other, leaving zero cross-partition past synergy even for XOR hubs.
4. **Full-core boundary attenuation (`H6` supported).** Sharpening the target from `Φ > 0` to full-core algorithmacy (`Φ > 0` and full `n`-node system in `maximal_complex` ties) reduces AUC across all three proxy families, with `max_state_min_dircut_tv` remaining the strongest single predictor (**AUC `0.8276`** vs. `phiid_phi_r_min` `0.6458` and `psi_rosas_whole` `0.4392`).

## Compute Environment & Provenance

- **Python**: `/workspace/obgs-venv/bin/python` (Python `3.13.5`).
- **PyPhi**: exact IIT-4.0 pinned at commit `b78d0e342`. *Disclosure*: Python 3.13 uses a one-file stub `graphillion` because `pyphi/combinatorics.py:9` and `pyphi/relations.py:9` eagerly import `setset` at module import time despite never calling it during `new_big_phi.sia` or `maximal_complex`.
- **Runtime**: 234 live systems computed with `--jobs 2` in **192.30 s** wall-clock (**366.05 s** cumulative PyPhi CPU time).
- **Information-theoretic exactness**: All Rosas `Ψ`, `Δ`, Hoel `EI`, and 16-atom CCS-`ΦID` values are computed **exactly** from the uniform-intervention joint distribution `P(X_t, X_{t+1}) = 2^{-n} P(X_{t+1} | X_t)` (zero trajectory-sampling noise). Maximum `ΦID` atom-bookkeeping error across all 234 systems and all bipartitions: **`1.33 × 10^{-15}`** bits.

## Explicit Controls (`C1`, `C2`)

| Control | Expected | Observed | Status |
|---|---|---|---|
| **C1 (`indep_n3`, `indep_n4`)** | `Φ = 0`, `dircut = 0`, `Ψ_whole = 0`, `Δ = 0`, `Φ_R = 0`, `STS = 0` | All exact `0.000000` (bookkeeping err `0.0`). *Note*: `psi_rosas_max_bin = psi_rosas_parity = +1.000000` on independent identity chains (documented mathematical artifact of nonlinear macro `Ψ`). | **PASS** (artifact documented) |
| **C2a (`D2:AND`)** | `Φ = 2.000000`, `dircut > 0` | `Φ = 2.000000`, `dircut = 0.500000`, bookkeeping err `4.44e-16` | **PASS** |
| **C2b (`D2:XOR`)** | `Φ = 0.500000`, `full_core_strict = 1`, `Δ = 1.000000` | `Φ = 0.500000`, `full_core_strict = 1`, `dircut = 0.500000`, `Δ = 1.000000` | **PASS** |
| **C2c (Stationary redundant copies)** | `Φ_WMS = -1.0`, `rtr_CCS = +1.0`, `Φ_R = 0.0` | `Φ_WMS = -1.000000`, `rtr_CCS = +1.000000`, `Φ_R = 0.000000` | **PASS** |

## Main Results Table (All `N = 234` Systems)

| Measure | Family | AUC(`Φ > 0`) All | Spearman `ρ(Φ)` | AUC `n = 3` (114) | AUC `n = 4` (120) | AUC(`full_core`) |
|---|---|---:|---:|---:|---:|---:|
| **`max_state_min_dircut_tv`** | Directional cut | **0.9580** | **+0.7539** | **0.9925** | **0.9344** | **0.8276** |
| `phiid_phi_r_min` | Exact CCS-`ΦID` | 0.8493 | +0.4129 | 0.8747 | 0.8222 | 0.6458 |
| `phiid_phi_wms_min` | Exact `ΦID` WMS | 0.8462 | +0.4063 | 0.8726 | 0.8184 | 0.6430 |
| `delta_downward` | Rosas `Δ` | 0.7047 | +0.1867 | 0.7674 | 0.6968 | 0.4976 |
| `psi_rosas_max_bin` | Rosas `Ψ` (bin) | 0.6863 | +0.2702 | 0.7054 | 0.5462 | 0.7059 |
| `ei_micro` | Hoel `EI` | 0.6541 | +0.2057 | 0.7136 | 0.5880 | 0.5383 |
| `psi_rosas_whole` | Rosas `Ψ` (whole) | 0.6178 | +0.0732 | 0.6516 | 0.6046 | 0.4392 |
| `phiid_syn_total_min` | Exact CCS-`ΦID` | 0.6083 | +0.2274 | 0.6212 | 0.5852 | 0.5034 |
| `kearney_phi_psi` | MaxCal `ϕ_ψ` | 0.5894 | +0.0582 | 0.6309 | 0.5568 | 0.6947 |
| `phiid_sts_min` | Exact CCS-`ΦID` | 0.4153 | -0.0443 | 0.3464 | 0.3889 | 0.5640 |
| `kearney_psi` | MaxCal `ψ` | 0.3494 | -0.2726 | 0.3499 | 0.3547 | 0.2451 |

## Error-Mode Breakdown: SC-Dyad False Positives & Irreducible False Negatives

| Measure (`> 1e-9`) | SC-Dyad FP (`n = 39`) | Irreducible FN (`n = 185`) | Key Failure Mechanism |
|---|---:|---:|---|
| **`max_state_min_dircut_tv`** | **7 / 39 (17.9%)** | **0 / 185 (0.0%)** | Exact necessary condition; only 7 SC-Dyads have non-zero directional cut yet zero MIP `Φ` |
| `phiid_phi_r_min` | 39 / 39 (100.0%) | 0 / 185 (0.0%) | Any strongly-connected causal flow gives `TDMI - I_A - I_B + rtr > 0` even when MIP collapses to `Φ = 0` |
| `psi_rosas_whole` | 34 / 39 (87.2%) | 45 / 185 (24.3%) | Misses 100% of pure & joint cycles (`Ψ_whole = 0`) while firing on synergistic SC-Dyads like `n4:D3:MAJ3` |
| `psi_rosas_max_bin` | 26 / 39 (66.7%) | 16 / 185 (8.6%) | Fires spuriously (`+1.0` bit) even on independent identity bits (`C1`) |
| `phiid_sts_min` | 0 / 39 (0.0%) | 185 / 185 (100.0%) | CCS inclusion-exclusion yields `sts <= 0` on at least one bipartition of every deterministic network |

## Family Breakdown (`N = 234`)

| Family | `n` | Count | Triadic (`Φ > 0`) | Full Core | SC-Dyads | Mean `Φ` | Mean `dircut` | Mean `Ψ_whole` | Mean `Φ_R` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `D2` | 3 | 16 | 6 | 6 | 4 | 0.5625 | 0.1875 | 0.2194 | 0.3750 |
| `ND-Auto` | 3 | 20 | 14 | 8 | 6 | 0.9500 | 0.3500 | 0.6500 | 0.9086 |
| `ND-Peer` | 3 | 20 | 19 | 7 | 1 | 1.5735 | 0.3875 | 0.6500 | 1.2922 |
| `ND-Cycle` | 3 | 18 | 18 | 18 | 0 | 1.6478 | 0.5000 | 0.0000 | 1.6394 |
| `SC-Rand-n3` | 3 | 40 | 39 | 13 | 1 | 0.9565 | 0.3937 | 0.3175 | 1.1552 |
| `D3` | 4 | 12 | 5 | 5 | 3 | 0.7917 | 0.2083 | 0.3708 | 0.3125 |
| `A-ND-Auto` | 4 | 24 | 14 | 6 | 10 | 1.0833 | 0.2917 | 0.5447 | 0.8623 |
| `A-ND-Peer` | 4 | 24 | 23 | 7 | 1 | 1.4507 | 0.3854 | 0.5447 | 1.2996 |
| `A-ND-Cycle` | 4 | 12 | 11 | 7 | 1 | 1.4513 | 0.5000 | 0.0000 | 1.5967 |
| `SC-Rand-n4` | 4 | 48 | 36 | 8 | 12 | 0.6564 | 0.3021 | 0.3816 | 0.9786 |

## Directive Hub Parity vs. Monotone Split (`H5`)

| Group | Exact `Φ` | `dircut_tv` | `Ψ_whole` | `Δ_downward` | `ΦID Φ_R` | `ΦID STS_min` |
|---|---:|---:|---:|---:|---:|---:|
| `D2` Monotone (`AND`, `OR`) | **2.0000** | 0.5000 | 0.1887 | 0.1887 | 0.5000 | 0.0000 |
| `D2` Parity (`XOR`, `XNOR`) | **0.5000** | 0.5000 | **1.0000** | **1.0000** | **1.0000** | 0.0000 |
| `D3` Monotone (`AND3`, `OR3`) | **3.0000** | 0.5000 | 0.1298 | 0.1298 | 0.2500 | 0.0000 |
| `D3` Parity (`XOR3`, `XNOR3`) | **0.2500** | 0.5000 | **1.0000** | **1.0000** | **1.0000** | 0.0000 |

## PyPhi 4.0 Upstream Audit (Standing Rule)

Full structured telemetry is recorded in `results/pyphi_audit.json` (PyPhi `b78d0e342`, Python `3.13.5`, 234 live systems, `366.05 s` PyPhi CPU):

1. **`PYPHI-BUG-01` (Critical — `pyphi/new_big_phi/__init__.py:352`)**: Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. Verified live on 4 irreducible systems in this panel: `n3:D2:AND` (`Φ = 2.0 → 0.0`), `n3:D2:XOR` (`Φ = 0.5 → 0.0`), `n4:D3:AND3` (`Φ = 3.0 → 0.0`), and `n4:A-ND-Cycle:Pure:0000` (`Φ = 2.0 → 0.0`) — **4/4 false zeros**.
2. **`PYPHI-BUG-02` (High — `pyphi/new_big_phi/__init__.py:578-582`)**: `maximal_complex()` passes `default=NullPhiStructure()` instead of `NullSystemIrreducibilityAnalysis()`, raising `AttributeError` on `.node_indices` on **162 / 234 (69.2%)** systems (every system with at least one reducible reachable state). In addition, **131 / 234 (56.0%)** systems have tied maximal complexes in at least one reachable state that `maximal_complex()` silently drops without exposing `.ties`.
3. **`PYPHI-ERG-01` (Ergonomics — `pyphi/models/subsystem.py`)**: `sia.system_state` (`SystemStateSpecification`) exposes `.ties` only separately on `.cause.ties` and `.effect.ties`, with no combined `.ties` iterator on `SystemStateSpecification` itself (on `D2:AND` state `(1,1,1)`, both `.cause.ties` and `.effect.ties` have 4 tied states = 16 tied pairs with no helper to enumerate them).
4. **`PYPHI-PERF-01` (Performance — `pyphi/new_big_phi/__init__.py:372-392`)**: Across the 39 strongly-connected dyads, **32 / 39 (82.1%)** have exact `max_state_min_dircut_tv == 0.0` and consumed **16.25 s / 21.67 s (75.0%)** of SC-Dyad PyPhi runtime (with 0 / 185 false negatives across the entire panel). Ordering or short-circuiting zero-TV directional cuts first eliminates this waste with zero approximation.
5. **`PYPHI-PKG-01` (Packaging — `pyphi/combinatorics.py:9`, `pyphi/relations.py:9`)**: Eager top-level `from graphillion import setset` breaks Python 3.13 imports despite zero runtime calls across all 234 `sia()` and `maximal_complex()` evaluations.
