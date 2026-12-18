# Findings — Competing Platforms and Multi-Homing at n = 5

**Study:** `org_frontier/studies/competing_platforms_multihoming_n5/`  
**Oracle:** Exact IIT-4.0 PyPhi (`b78d0e342`, `pyphi.new_big_phi.irreducible_complexes` / `sia`, deterministic TPMs with exact flip-test connectivity matrix `cm`, Python 3.13.5 with one-file stub `graphillion`).  
**Reproduce:**
- Full (180 systems + controls, ~10.2 min with `--jobs 2`): `PYPHI_WELCOME_OFF=true python -m org_frontier.studies.competing_platforms_multihoming_n5.study --jobs 2`
- Quick CI check (13 stratified systems + controls, ~50 s): `PYPHI_WELCOME_OFF=true python -m org_frontier.studies.competing_platforms_multihoming_n5.study --quick --jobs 2`

## 1. Executive Verdict

**Tally: `H1 S, H2 S, H3 R, H4 R, H5 S, H6 S, H7 S` (5 supported, 2 informative refutations; Controls `C1 PASS, C2 PASS`).**

Across **180** exact IIT-4.0 `n = 5` competing-platform ecosystems (`P1, P2, P3` parties; `S1, S2` platforms; 1,606 total reachable states; wall time `613.26 s` at `--jobs 2`):

1. **Direct cross-platform algorithmic coupling (`S1 <-> S2`) hijacks the maximal complex.** Without `S1 <-> S2` coupling, the platform dyad `{S1, S2}` *never* appears in the global maximal complex (**0/45 = 0.0%**). Adding direct `S1 <-> S2` coupling drives `{S1, S2}` into the global maximal complex in **104/135 (77.04%)** of coupled ecosystems — and makes `{S1, S2}` the *unique* global maximal complex in **44/72 (61.1%)** of fully multi-homed coupled ecosystems (`FM_coupled`) and **16/54 (29.6%)** of partially multi-homed coupled ecosystems (`PM_coupled`).
2. **Multi-homing alone integrates the 5-node ecosystem without letting platforms hijack the core.** Even with zero `S1 <-> S2` coupling, adding a single bridge party `P2` (`PM_indep`) unlocks 5-node irreducibility in **10/18 (55.6%)** systems, and full multi-homing (`FM_indep`) pushes it to **17/24 (70.8%)** — including **9/13** of all systems where the full 5-node ecosystem `{P1, P2, P3, S1, S2}` is the *unique* global maximal complex.
3. **Parity (`XOR`) rules more than double 5-node integration rates.** Across all 168 multi-homed systems, systems with at least one `XOR` platform or coupling rule reach 5-node irreducibility in **86/105 (81.90%)** cases versus **23/63 (36.51%)** for purely monotone (`AND/OR/MAJ`) systems.
4. **Two informative refutations (`H3`, `H4`):**
   - **`H3` refuted:** Full multi-homing beat partial multi-homing as predicted (`70.83%` vs `55.56%`), but *homogeneous* party rules (`hom_AND`, `hom_OR`, `hom_XOR`: **14/18 = 77.78%**) beat *heterogeneous* party rules (`het_AOX`: **3/6 = 50.00%**, mean `Φ_whole = 0.1186` vs `1.6154` for `hom_AND`). Synchronized parties reinforce collective 5-node constraint, whereas heterogeneous party responses fragment the cause-effect structure into smaller sub-coalitions.
   - **`H4` refuted:** In uncoupled multi-homed systems (`PM_indep ∪ FM_indep`), differentiated platform pairs (`S1 ≠ S2`) achieved a higher 5-node irreducibility *rate* (**15/21 = 71.43%** vs **12/21 = 57.14%**), but identical platform pairs achieved a higher *mean* `whole_phi_max` (**0.7311** vs **0.6018**; conditional on `Φ > 0`, **1.2795** vs **0.8425**), driven by the `6.0000`-bit peak of `FM_indep__S1=AND_S2=AND__hom_AND`.

## 2. Controls

| Control | Result | Evidence |
| --- | --- | --- |
| **C1** (Disconnected & inert null) | **PASS** | All 3/3 `SH_indep` systems had `whole_phi_max = 0.0` and zero complexes spanning `{P1, P2, S1}` and `{P3, S2}`. The inert baseline (`S1'=0, S2'=0`) had `whole_phi_max = 0.0` and 0 irreducible complexes. |
| **C2** (Node-relabeling symmetry) | **PASS** | Both symmetric `n = 5` tests (`FM_indep (MAJ,MAJ) het_AOX` under `S1 ↔ S2`; `PM_coupled (AND,AND) P2=XOR op=OR` under `P1 ↔ P3, S1 ↔ S2`) matched identically on `whole_phi_max`, `global_mc_phi`, and relabeled `global_top_ties` (within `1e-9`). PyPhi's single-return `maximal_complex()` mismatched on 1 tied state (see Section 5). |

## 3. Regime-Level Results (180 Systems)

| Regime | `n` | 5-node `Φ > 0` | `{S1,S2}` in top (unique) | Single-platform in top | Full 5-node in top (unique) | Mean `whole_phi_max` | Max `whole_phi_max` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SH_indep` | 3 | 0/3 (0.0%) | 0/3 (0) | 3/3 (100.0%) | 0/3 (0) | 0.0000 | 0.0000 |
| `SH_coupled` | 9 | 6/9 (66.7%) | 6/9 (0) | 7/9 (77.8%) | 0/9 (0) | 0.7778 | 2.0000 |
| `PM_indep` | 18 | 10/18 (55.6%) | 0/18 (0) | 18/18 (100.0%) | 5/18 (0) | 0.5833 | 2.0000 |
| `PM_coupled` | 54 | 29/54 (53.7%) | 41/54 (16) | 32/54 (59.3%) | 2/54 (1) | 0.5746 | 3.0000 |
| `FM_indep` | 24 | 17/24 (70.8%) | 0/24 (0) | 11/24 (45.8%) | 11/24 (9) | 0.7288 | 6.0000 |
| `FM_coupled` | 72 | 53/72 (73.6%) | 57/72 (44) | 21/72 (29.2%) | 11/72 (3) | 0.7927 | 6.0000 |
| **Total** | **180** | **115/180 (63.9%)** | **104/180 (60)** | **92/180 (51.1%)** | **29/180 (13)** | **0.6929** | **6.0000** |

### Breakdown by Cross-Platform Coupling Operator (135 Coupled Systems)

| Coupling `op` | `n` | 5-node `Φ > 0` | `{S1,S2}` in top (unique) | Single-platform in top | Full 5-node in top (unique) | Mean `whole_phi_max` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `AND` | 45 | 24/45 (53.3%) | 25/45 (17) | 22/45 (48.9%) | 3/45 (1) | 0.6280 |
| `OR` | 45 | 27/45 (60.0%) | 38/45 (27) | 13/45 (28.9%) | 5/45 (1) | 0.6592 |
| `XOR` | 45 | 37/45 (82.2%) | 41/45 (16) | 25/45 (55.6%) | 5/45 (2) | 0.8262 |

### Breakdown of `FM_indep` vs `FM_coupled` by Party Profile

- **`FM_indep` (6 platform pairs per profile):**
  - `hom_AND`: 5/6 triadic, 3/6 full-eco top (2 unique), mean `whole_phi_max = 1.6154`, max `6.0000`.
  - `hom_OR`: 4/6 triadic, 2/6 full-eco top (1 unique), mean `0.4568`, max `2.0000`.
  - `hom_XOR`: 5/6 triadic, **5/6 full-eco top (5 unique)**, mean `0.7244`, max `1.5000`.
  - `het_AOX`: 3/6 triadic, 1/6 full-eco top (1 unique), mean `0.1186`, max `0.4150`.
- **`FM_coupled` (18 systems per profile):**
  - `hom_AND`: 14/18 triadic, `{S1,S2}` top 15/18 (12 unique), full-eco unique 0/18, mean `1.3661`.
  - `hom_OR`: 14/18 triadic, `{S1,S2}` top 16/18 (14 unique), full-eco unique 0/18, mean `0.9408`.
  - `hom_XOR`: 14/18 triadic, `{S1,S2}` top 13/18 (11 unique), full-eco unique 2/18, mean `0.5782`.
  - `het_AOX`: 11/18 triadic, `{S1,S2}` top 13/18 (7 unique), full-eco unique 1/18, mean `0.2856`.

## 4. Hypothesis Verdicts

| ID | Pre-registered claim | Result | Key numbers |
| --- | --- | --- | --- |
| **H1** | `SH_indep` 0/3 triadic & 3/3 single-platform; `SH_coupled` ≥ 3/9 triadic & ≥ 3/9 `{S1,S2}` top | **SUPPORTED** | `SH_indep`: 0/3 triadic, 3/3 single-platform; `SH_coupled`: 6/9 triadic, 6/9 `{S1,S2}` top. |
| **H2** | `PM_indep` ≥ 25% triadic and `P2_XOR > P2_{AND,OR}` | **SUPPORTED** | `PM_indep`: 10/18 (55.56%) triadic; `P2_XOR` 66.67% vs monotone 50.00%. |
| **H3** | `FM_indep > PM_indep` and `het_AOX > hom_*` | **REFUTED** | `FM_indep` 70.83% > `PM_indep` 55.56%, **but** `het_AOX` 50.00% < `hom_*` 77.78%. |
| **H4** | In `PM_indep ∪ FM_indep`, `S1 ≠ S2` beats `S1 == S2` on both rate and mean `whole_phi_max` | **REFUTED** | Rate supported (71.43% > 57.14%), **but** mean `whole_phi_max` reversed (0.6018 < 0.7311). |
| **H5** | `S1 <-> S2` coupling increases `{S1,S2}` top rate and reaches ≥ 30% | **SUPPORTED** | Coupled 104/135 (77.04%) vs uncoupled 0/45 (0.00%). |
| **H6** | Across `PM ∪ FM`, parity (`XOR`) beats purely monotone rules on 5-node irreducibility | **SUPPORTED** | Parity 86/105 (81.90%) vs monotone 23/63 (36.51%). |
| **H7** | Among 5-node triadic systems, full 5-node ecosystem is *unique* global maximal complex in < 25% | **SUPPORTED** | 13/115 (11.30%) unique; 29/115 (25.22%) in `global_top_ties`. |

## 5. PyPhi 4.0 Upstream Issue Audit (Standing Rule)

Full structured output is in `results/pyphi_audit.json`. During this 180-system `n = 5` run against PyPhi `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`), we observed and empirically quantified **6 upstream PyPhi issues**:

1. **`PYPHI-AUDIT-01` (High) — Silent tie-dropping and node-relabeling failure in `maximal_complex()`** (`pyphi/new_big_phi/__init__.py:578–582`):
   - `max(irreducible_complexes(...))` silently returns the first tied complex in generator order without exposing `.ties`.
   - Empirical `n = 5` impact: **100/180 (55.6%)** systems had per-state maximal-complex ties (**365/1,606 = 22.7%** of all reachable states), **84/180 (46.7%)** had global top ties, and Control `C2` confirmed 1 direct node-relabeling mismatch on a symmetric 5-node system.
2. **`PYPHI-AUDIT-02` (High) — `NullPhiStructure` return type and `repr()` crash in `maximal_complex()`** (`pyphi/new_big_phi/__init__.py:581, 179–191`):
   - On reducible states (524 empty-complex reachable states in our run, plus `CTRL_inert_platforms` state `(0,0,0,0,0)`), `maximal_complex()` returns `NullPhiStructure()` instead of `NullSystemIrreducibilityAnalysis()`, so `.node_indices` raises `AttributeError`, and `repr(mc)` crashes with `AttributeError: 'NoneType' object has no attribute 'coerce_to_labels'`.
3. **`PYPHI-AUDIT-03` (Critical) — Dead-code `partitions == "GENERAL"` silent false zero at `n = 5`** (`pyphi/new_big_phi/__init__.py:350–360`):
   - Line 352 checks `if partitions == "GENERAL":` inside `if partitions is None:`, so `is_disconnecting_partition` never runs and the all-zeros no-op cut leaks into `shortcircuit_func=utils.is_falsy`.
   - Minimal `n = 5` reproducer: on `SH_coupled__S1=AND_S2=COPY__op=AND` state `(1,1,1,1,1)`, `new_big_phi.sia(sub).phi == 2.0`, while `new_big_phi.sia(sub, partition_scheme="GENERAL").phi == 0.0` (silent false zero in `7.8 ms`).
4. **`PYPHI-AUDIT-04` (Medium) — `system_intrinsic_information` tie boundary at `n = 5`** (`pyphi/new_big_phi/__init__.py:369–370`):
   - Across 10 sampled strongly-connected triadic `n = 5` competing-platform systems, 0/10 exhibited nonzero Φ spread across tied `(cause, effect)` states (a clean boundary contrast with random `n = 3` TPMs where tie spread flips irreducibility).
5. **`PYPHI-AUDIT-05` (Medium / Performance) — Strongly-connected reducible `n = 5` partition waste** (`pyphi/new_big_phi/__init__.py:372–392`):
   - **62/180 (34.4%)** systems were strongly connected yet 5-node reducible (`is_strong=True, whole_triadic=False`), consuming **104.81 s** (**8.70%** of total per-system runtime) evaluating partitions that an exact zero-TV directional-cut pre-screen would short-circuit immediately.
6. **`PYPHI-AUDIT-06` (Medium / Python 3.13 packaging) — Eager `graphillion` import** (`pyphi/combinatorics.py:9`, `pyphi/relations.py:9`):
   - All **180/180** `n = 5` systems ran with **0** runtime calls to `graphillion` using the one-file stub; making the import lazy/optional restores native Python 3.13 compatibility.
