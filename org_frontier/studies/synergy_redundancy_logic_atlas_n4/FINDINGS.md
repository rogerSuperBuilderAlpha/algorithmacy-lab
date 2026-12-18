# Findings: Complete 4-Node Logic-Gate Synergy vs. Redundancy Atlas (`synergy_redundancy_logic_atlas_n4`)

*Exact IIT-4.0 run on PyPhi 4.0 (`b78d0e342`), `PRECISION = 13`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, with a stub `graphillion` module (not invoked by whole-system `sia`). Runtime: **216.80s** (`--jobs 2`), **120** atlas networks (**16,480** reachable / **21,120** attempted subset `sia` evaluations) + explicit controls **C1–C3**.*

## Summary of Verdicts

- **Controls:** **C1 PASS** (`CONST_0`: 66 reachable states, `max_pos_phi = 0.0`, `0` unique full cores), **C2 PASS** (De Morgan algebra exact across `k in {1, 2, 3}`; max Parseval error `0.0`), **C3 PASS** (128 self-loop-free singleton evaluations, `0` nonzero).
- **Hypotheses (2 Supported, 4 Refuted):** **H1 S · H2 R · H3 R · H4 R · H5 R · H6 S**

| ID | Pre-registered claim | Verdict | Key exact result |
|---|---|---|---|
| **H1** | Non-monotone gates (`XOR, XNOR, NAND, NOR`) beat monotone (`AND, OR, MAJ`) on `unique_full_core` by `>= +0.15` and on `>= 2/3` multi-input topologies | **S** | **36.81% vs 9.10%** (`+27.70 pp`), wins **3 / 3** multi-input topologies (`Star_Hub` +22.92 pp, `Bidirectional_Ring` +12.50 pp, `Dense_Clique` +47.69 pp). Driven by affine `XOR/XNOR` (**66.67%**), not `NAND/NOR` (**6.94%**). |
| **H2** | `affine > nonmon_nonaffine >= monotone` on mean `max(0, Phi_4)` (`affine >= 2x monotone`), and Spearman `rho(I[f], Phi_4) >= +0.50` | **R** | `affine` (**1.0740**) > `monotone` (**0.4871**) > `nonmon_nonaffine` (**0.1586**): `affine/monotone = 2.20x` passes, but `monotone > nonmon_nonaffine` reverses the middle order, and pooled `rho(I[f], Phi_4) = +0.0263` (due to `Directed_Ring` achieving `1.4359` at `I[f] = 1.0`). |
| **H3** | Noise (`eps: 0.0 -> 0.15`) narrows `affine / monotone` ratio by `>= 20%` | **R** | Opposite direction: noise **widens** `affine / monotone` by **+218.3%** (`1.46x` at `0.00` → `4.17x` at `0.05` → `4.65x` at `0.15`), because monotone consensus crashes **-76.5%** at `eps = 0.05` while affine parity drops only **-32.9%**. |
| **H4** | Hub-parity (`MIX_H_XOR_L_AND`) beats leaf-parity (`MIX_H_AND_L_XOR`) on both `Phi_4` and `unique_full_core` on `>= 2/3` multi-input topologies | **R** | **0 / 3** multi-input topologies. Peer-parity (`MIX_H_AND_L_XOR`: `0.2502`, `29.44%`; `MIX_H_MAJ_L_XOR`: `0.7863`, `52.78%`) strongly outperforms hub-parity (`MIX_H_XOR_L_AND`: `0.0649`, `16.67%`). |
| **H5** | Non-affine pure gates have `>= +5 pp` higher negative `sia.phi` rate; affine gates have higher `maximal_complex()` tie rate on `>= 2/4` topologies | **R** | Split result: non-affine negative-`Phi` rate is **8.72% vs 2.33%** (`+6.39 pp`, passes), **but** affine has **0 / 240 (0.00%)** `maximal_complex()` ties across all 4 topologies vs **30.50%** for monotone (`MAJ` **52.80%**) and **15.18%** for `NAND/NOR`. |
| **H6** | De Morgan `0 <-> 1` duality holds 100% on `Phi > 0` pairs and breaks on `>= 10%` of negative `sia.phi` pairs | **S** | **0 / 458 (0.00%)** breaks on `Phi > 0` (max diff `1.78e-15`); **45 / 302 (14.90%)** breaks (`|ΔΦ| > 1e-6`) on negative-`Phi` pairs (max diff **0.497362** bits; `AND/OR` 13/152, `NAND/NOR` 32/150). |

## Core Atlas Results

### 1. Gate-Config Comparison Across Multi-Input Topologies (`Star_Hub`, `Bidirectional_Ring`, `Dense_Clique`, Pooled Over `eps in {0.0, 0.05, 0.15}`)

| Gate config | Class | Mean `max(0, Phi_4)` | Max `Phi_4` | Unique 4-core | Mean `|MC|` (`Phi > 0`) | Neg `sia.phi` | MC tie rate | Mean `I[f]` | Mean `W_{>=2}` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `XOR` | `affine` | 1.0740 | 4.0000 | **66.67%** | **4.00** | 2.53% | **0.00%** | 2.167 | 0.750 |
| `XNOR` | `affine` | 1.0740 | 4.0000 | **66.67%** | **4.00** | 2.53% | **0.00%** | 2.167 | 0.750 |
| `MIX_H_MAJ_L_XOR` | `mixed` | 0.7863 | 3.0000 | **52.78%** | 3.02 | 6.82% | 22.22% | 1.833 | 0.562 |
| `AND` | `monotone` | 0.5499 | 12.0000 | 11.57% | 2.70 | 9.34% | 26.29% | 0.896 | 0.188 |
| `OR` | `monotone` | 0.5499 | 12.0000 | 11.57% | 2.70 | 9.60% | 26.29% | 0.896 | 0.188 |
| `MAJ` | `monotone` | 0.3616 | 4.0000 | 4.17% | 2.05 | 7.89% | **65.43%** | 1.208 | 0.188 |
| `MIX_H_AND_L_XOR` | `mixed` | 0.2502 | 3.0000 | 29.44% | 3.03 | 7.95% | 15.14% | 1.708 | 0.562 |
| `NAND` | `nonmon_nonaffine` | 0.1586 | 3.0000 | 6.94% | 2.39 | 8.33% | 39.09% | 0.896 | 0.188 |
| `NOR` | `nonmon_nonaffine` | 0.1586 | 3.0000 | 6.94% | 2.39 | 9.03% | 39.09% | 0.896 | 0.188 |
| `MIX_H_XOR_L_AND` | `mixed` | 0.0649 | 1.0000 | 16.67% | 2.90 | 8.46% | 19.53% | 1.354 | 0.375 |

**Key structural takeaways:**
1. **GF(2) affinity—not bare non-monotonicity—protects the 4-node core.** `XOR` and `XNOR` achieve **66.67%** unique 4-node core survival across multi-input topologies (**100.0%** on `Dense_Clique`, `|MC| = 4.00` whenever integrated, **0.00%** complex ties). By contrast, non-monotone non-affine `NAND` and `NOR` collapse to **6.94%** unique 4-core survival—lower than monotone `AND`/`OR` (**11.57%**) and completely zero on `Bidirectional_Ring` (`mean Phi_4 = 0.0000`).
2. **Noise favors synergy over redundant consensus.** Deterministic `Dense_Clique` `AND`/`OR` spikes to **12.0000 bits** on its unanimous state, giving `monotone` a high `eps = 0.0` average (**1.0828 bits**, `affine/monotone = 1.46x`). Adding just `5%` noise (`eps = 0.05`) crashes `monotone` by **-76.5%** (to **0.2548 bits**), whereas `affine` retains **67.1%** of its integration (**1.0623 bits**), widening the gap to **4.17x** (and **4.65x** at `eps = 0.15`).
3. **Topology can override local gate metrics.** On `Directed_Ring` (`k = 1`, every gate is `COPY` or `NOT`, `I[f] = 1.0`, `W_{>=2} = 0.0`), all 10 gate configurations identically achieve `mean Phi_4 = 1.4359`, **100.0%** unique 4-core survival, **0.00%** negative-`Phi`, and **0.00%** complex ties. This single-input cycle baseline drives pooled `rho(I[f], Phi_4)` down to `+0.0263`.
4. **Peer synergy beats hub synergy.** Putting `XOR` on the 3 peers with a `MAJ` coordinator (`MIX_H_MAJ_L_XOR`) yields the strongest mixed architecture (**0.7863 bits**, **52.78%** unique 4-core), beating `MIX_H_AND_L_XOR` (**0.2502**, **29.44%**) and `MIX_H_XOR_L_AND` (**0.0649**, **16.67%**).

### 2. Topology × Gate-Class Breakdown

| Topology | `monotone` (`Phi_4` / `UFC`) | `affine` (`Phi_4` / `UFC`) | `nonmon_nonaffine` (`Phi_4` / `UFC`) | `mixed` (`Phi_4` / `UFC`) |
|---|---:|---:|---:|---:|
| `Star_Hub` | 0.2039 / 8.33% | 0.1151 / **50.00%** | **0.3058** / 12.50% | 0.1403 / 20.83% |
| `Directed_Ring` | 1.4359 / 100.00% | 1.4359 / 100.00% | 1.4359 / 100.00% | 1.4359 / 100.00% |
| `Bidirectional_Ring` | **0.4242** / 12.50% | 0.2350 / **50.00%** | 0.0000 / 0.00% | 0.1366 / 38.89% |
| `Dense_Clique` | 0.8333 / 6.48% | **2.8718** / **100.00%** | 0.1700 / 8.33% | 0.8245 / 39.17% |

## PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`)

Systematic pathology census across **16,480** reachable subset `sia` evaluations, **4,224** exact De Morgan dual pairs, and **384** direct `maximal_complex()` API calls:

| Gate class | Reachable `sia` | Neg `sia.phi` | Nonzero-II `system_state` ties | `maximal_complex()` ties (`Phi > 0`) | Worst neg `sia.phi` |
|---|---:|---:|---:|---:|---:|
| `monotone` | 4,798 | **425 (8.86%)** | 541 (11.28%) | **104 / 341 (30.50%)** | `-1.236782` |
| `nonmon_nonaffine` | 3,228 | **275 (8.52%)** | 397 (12.30%) | 34 / 224 (15.18%) | `-1.236782` |
| `mixed` | 5,022 | 368 (7.33%) | 1,322 (26.32%) | 49 / 388 (12.63%) | `-1.020470` |
| `affine` | 3,432 | 80 (2.33%) | **1,064 (31.00%)** | **0 / 240 (0.00%)** | `-0.183234` |

**Four concrete upstream issue candidates logged in `results/pyphi_audit.json`:**
1. **`PYPHI-ATLAS-01` (High) — Negative `sia.phi` short-circuit breaks exact `0 <-> 1` De Morgan duality (`pyphi/new_big_phi/__init__.py:385-396`):** `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first partition with `phi <= 0`. Across **302** negative-`Phi` De Morgan dual pairs, **45 / 302 (14.90%)** break exact `0 <-> 1` symmetry by `> 1e-6` (up to **0.497362 bits**; e.g., `Bidirectional_Ring`, `eps = 0.05`, `AND` at `(0,0,1,0)` gives `-0.321202` vs dual `OR` at `(1,1,0,1)` giving `-0.199477`), whereas **0 / 458 (0.00%)** positive-`Phi` pairs break duality (max diff `1.78e-15`).
2. **`PYPHI-ATLAS-02` (High) — `maximal_complex()` silent tie-dropping and `NullPhiStructure` type mismatch (`pyphi/new_big_phi/__init__.py:578-582`):** `max(irreducible_complexes(...), default=NullPhiStructure())` silently drops tied maximal complexes on **187 / 1,193 (15.67%)** positive atlas states (**56 / 384** direct API calls; e.g., `Star_Hub NAND eps=0.05 state (1,1,1,1)` has a 3-way tie `{(0,1), (0,2), (0,3)}` at `0.054069`, silently returning only `(0,3)`), and returns `NullPhiStructure` (which lacks `.node_indices`) on **113 / 384 (29.43%)** direct API calls.
3. **`PYPHI-ATLAS-03` (Medium) — High-frequency silent `system_state` ties (`pyphi/new_big_phi/__init__.py:32-115, :370`):** Nonzero-II `system_state` ties occur in **3,324 / 16,480 (20.17%)** evaluations, peaking in `affine` (**31.00%**) and `mixed` (**26.32%**) networks, where `sia()` selects one tied state without flagging tie sensitivity.
4. **`PYPHI-ATLAS-04` (Medium) — `Network(tpm, cm=None)` all-ones CM bypasses `connectivity.is_strong()` (`pyphi/network.py:93-105`):** Leaving `cm=None` constructs an all-ones CM even when `ExplicitTPM(tpm).infer_cm()` recovers the exact sparse topology, slowing `Directed_Ring AND (eps=0.05)` by **1.35x** while matching exact `Phi` to `2.22e-16`.

## Reproduction

```bash
# Fast deterministic CI verification (~25s, controls C1-C3 + key atlas & De Morgan checks)
/workspace/obgs-venv/bin/python ci/reproduce.py synergy-redundancy-logic-atlas-n4-quick

# Full 120-network atlas + PyPhi upstream audit (~217s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.synergy_redundancy_logic_atlas_n4.study --jobs 2
```

Artifacts: `results/summary.json`, `results/networks.csv`, `results/pyphi_audit.json`.
