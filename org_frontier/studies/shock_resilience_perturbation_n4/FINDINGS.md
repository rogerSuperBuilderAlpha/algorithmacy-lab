# Findings: External Shocks, Node Outages & Structural Resilience of Triadic Platforms (n = 4)

**Study slug:** `shock_resilience_perturbation_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (commit `b78d0e342`; stub `graphillion` module used in place of compiled C++ `graphillion` — all exact `n = 4` partitions enumerated directly, zero approximation).  
**Run summary:** 588 unique `n = 4` networks (648 cells across 72 `(topology, rule, target, mode)` trajectories × 9 shock levels `q ∈ {0.0, 0.1, 0.2, 0.35, 0.5, 0.65, 0.8, 0.9, 1.0}`), full 16-state × 11-subset (`|S| >= 2`) exact IIT-4.0 evaluation in **480.9s** (`--jobs 2`).

---

## 1. Controls & Hypothesis Tally

| Control | Check | Result |
|---|---|---|
| **C1** | Healthy baseline identity at `q = 0` across all 6 `(target, mode)` pairs | **PASS** (`max_diff = 0.0`) |
| **C2** | Complete outage whole-system collapse (`whole_phi_max <= 1e-9` at `q = 1.0`) | **PASS** (`max_phi = 0.0`) |
| **C3** | Structural symmetry invariance (`Dual_Hub` `P ↔ B`; `Hierarchical_Tree` `P ↔ W`) on positive `Φ_4` | **PASS** (`max_diff = 5.6e-17`) |
| **C4** | Unreachable-state accounting at `q = 1.0` (all 8 `target = 1` states unreachable under `freeze0`; symmetric under `noise`) | **PASS** |

**Hypothesis Tally: `H1 R, H2 S, H3 R, H4 R, H5 S, H6 S`** (3 supported, 3 refuted).

| ID | Prediction | Empirical Outcome | Verdict |
|---|---|---|---|
| **H1** | On `Mediated_Star`, `shock P` collapses 6/6, `shock W` survives >= 4/6, and `q_50_global(P) < q_50_global(W)` in >= 5/6 pairs | `shock P` collapses **6 / 6 (100%)**, `shock W` survives **3 / 6 (50%)**, and `q_50_global(P) < q_50_global(W)` in only **1 / 6** pairs | **R** |
| **H2** | Adding direct `W ↔ C` (`Peer_Backup_Ring`) cuts `shock P` collapse risk >= 50% and raises mean `global_phi_mean(1.0)` >= +0.20 bits | Collapse rate drops **100% → 16.67% (83.33% reduction)**; mean `global_phi_mean(1.0)` rises **0.0000 → 0.9208 bits (+0.920750)** | **S** |
| **H3** | `Dual_Hub` has 0/6 `shock P` collapses, dominates all topologies on `retained_global_frac_q1`, and achieves >= 0.40 | `Dual_Hub` collapses **3 / 6 (50%)** and retains **0.2741**, losing to both `Hierarchical_Tree` (**0.7786**) and `Peer_Backup_Ring` (**0.5848**) | **R** |
| **H4** | `freeze0` beats `noise` on `subcore_phi_mean(1.0)` in >= 60% of non-zero triples | **Complete reversal:** `freeze0` wins **0 / 28 (0.00%)**, `noise` wins **10 / 28 (35.71%)**, exact ties **18 / 28 (64.29%)** | **R** |
| **H5** | `XOR` beats `AND` under `shock P` at `q = 1.0`, and `AND + freeze0` collapses 3/3 on `Mediated_Star`, `Peer_Backup_Ring`, `Dual_Hub` | `XOR` mean `global_phi_mean(1.0) = 1.000000` vs `AND = 0.217049`; `AND + freeze0` collapses **3 / 3 (100%)** | **S** |
| **H6** | PyPhi zero-entropy (`q = 1`) vs near-frozen (`q = 0.9999`) audit finds >= 3 distinct upstream issues | **5 reproducible issues** logged (`32.04×` `cm=None` slowdown, `5,602` negative `sia.phi` with `42` symmetry breaks, `3` `PRECISION=6` false-positive/MIP bugs at `q=0.9999`) | **S** |

---

## 2. Healthy Baselines (`q = 0`)

| Topology | Rule | `whole_phi_mean` | `whole_phi_max` | `global_phi_mean` |
|---|---:|---:|---:|---:|
| `Mediated_Star` | `AND` | 0.750000 | 3.000000 | 0.764392 |
| `Mediated_Star` | `MAJ` | 0.000000 | 0.000000 | 0.000000 |
| `Mediated_Star` | `XOR` | 0.250000 | 0.250000 | 0.250000 |
| `Peer_Backup_Ring` | `AND` | 0.285714 | 2.000000 | 1.142857 |
| `Peer_Backup_Ring` | `MAJ` | 0.000000 | 0.000000 | 0.895696 |
| `Peer_Backup_Ring` | `XOR` | 1.000000 | 1.000000 | 2.000000 |
| `Dual_Hub` | `AND` | 1.000000 | 4.000000 | 1.000000 |
| `Dual_Hub` | `MAJ` | 0.184461 | 0.737844 | 0.413220 |
| `Dual_Hub` | `XOR` | 0.500000 | 0.500000 | 0.500000 |
| `Hierarchical_Tree` | `AND` | 0.222222 | 2.000000 | 0.666667 |
| `Hierarchical_Tree` | `MAJ` | 0.092231 | 0.368922 | 0.588787 |
| `Hierarchical_Tree` | `XOR` | 1.000000 | 1.000000 | 2.000000 |

Note that `Mediated_Star + MAJ` has `whole_phi = global_phi = 0.0` at `q = 0`: in a 3-input deterministic majority gate `P' = maj(W, C, B)`, every binary state has at least one spoke whose severing leaves `P'` unchanged, yielding zero-effect directional cuts.

---

## 3. Core Scientific Findings

### 3.1 Platform Outage (`shock P`) Across Topologies

| Topology | Rule | Mode | `g_mean(0)` | `g_mean(1)` | Retained | `q_50_whole` | `q_50_global` | `dΦ_g/dq` (init) | Collapse (`q=1`) | Surviving Top Complex |
|---|---|---|---:|---:|---:|---:|---:|---:|:---:|---|
| `Mediated_Star` | `AND` | `freeze0` | 0.7644 | 0.0000 | 0.00% | 0.5000 | 0.5033 | +0.7538 | Yes | — |
| `Mediated_Star` | `AND` | `noise` | 0.7644 | 0.0000 | 0.00% | 0.1564 | 0.1607 | +2.8476 | Yes | — |
| `Mediated_Star` | `MAJ` | `freeze0/noise` | 0.0000 | 0.0000 | 0.00% | — | — | 0.0000 | Yes | — |
| `Mediated_Star` | `XOR` | `freeze0` | 0.2500 | 0.0000 | 0.00% | 0.6807 | 0.6807 | +0.2699 | Yes | — |
| `Mediated_Star` | `XOR` | `noise` | 0.2500 | 0.0000 | 0.00% | 0.4416 | 0.4416 | +0.3008 | Yes | — |
| `Peer_Backup_Ring` | `AND` | `freeze0` | 1.1429 | 0.0000 | 0.00% | 0.5000 | 0.3735 | +2.5942 | Yes | — |
| `Peer_Backup_Ring` | `AND` | `noise` | 1.1429 | 0.8000 | 70.00% | 0.0722 | >1.0 | +2.5489 | No | `WC` (4 states) |
| `Peer_Backup_Ring` | `MAJ` | `freeze0` | 0.8957 | 0.3622 | 40.44% | — | 0.5925 | +2.2115 | No | `WC` (8 states) |
| `Peer_Backup_Ring` | `MAJ` | `noise` | 0.8957 | 0.3622 | 40.44% | — | 0.3866 | +3.3485 | No | `WC` (16 states) |
| `Peer_Backup_Ring` | `XOR` | `freeze0` | 2.0000 | 2.0000 | 100.00% | 0.3645 | >1.0 | 0.0000 | No | `WC` (8 states) |
| `Peer_Backup_Ring` | `XOR` | `noise` | 2.0000 | 2.0000 | 100.00% | 0.4416 | >1.0 | 0.0000 | No | `WC` (16 states) |
| `Dual_Hub` | `AND` | `freeze0` | 1.0000 | 0.0000 | 0.00% | 0.2500 | 0.3540 | +2.6932 | Yes | — |
| `Dual_Hub` | `AND` | `noise` | 1.0000 | 0.2697 | 26.97% | 0.0909 | 0.2325 | +4.2043 | No | `CB|WB` (1), `CB|WB|WCB` (1) |
| `Dual_Hub` | `MAJ` | `freeze0` | 0.4132 | 0.2840 | 68.74% | 0.5498 | >1.0 | +0.4755 | No | `CB|WB` (8 states) |
| `Dual_Hub` | `MAJ` | `noise` | 0.4132 | 0.2840 | 68.74% | 0.0955 | >1.0 | +0.9656 | No | `CB|WB` (16 states) |
| `Dual_Hub` | `XOR` | `freeze0` | 0.5000 | 0.0000 | 0.00% | 0.2945 | 0.2945 | +1.7813 | Yes | — |
| `Dual_Hub` | `XOR` | `noise` | 0.5000 | 0.0000 | 0.00% | 0.0964 | 0.0964 | +2.5925 | Yes | — |
| `Hierarchical_Tree` | `AND` | `freeze0` | 0.6667 | 0.0000 | 0.00% | 0.5000 | 0.9250 | +1.3510 | Yes | — |
| `Hierarchical_Tree` | `AND` | `noise` | 0.6667 | 0.6667 | 100.00% | 0.0746 | >1.0 | -0.7331 | No | `WC` (4 states) |
| `Hierarchical_Tree` | `MAJ` | `freeze0` | 0.5888 | 0.4921 | 83.58% | 0.5313 | >1.0 | +0.4215 | No | `WC` (8 states) |
| `Hierarchical_Tree` | `MAJ` | `noise` | 0.5888 | 0.4921 | 83.58% | 0.0929 | >1.0 | +0.7324 | No | `WC` (16 states) |
| `Hierarchical_Tree` | `XOR` | `freeze0` | 2.0000 | 2.0000 | 100.00% | 0.3645 | >1.0 | 0.0000 | No | `WC` (8 states) |
| `Hierarchical_Tree` | `XOR` | `noise` | 2.0000 | 2.0000 | 100.00% | 0.4416 | >1.0 | 0.0000 | No | `WC` (16 states) |

### 3.2 Why Peer Backup and Hierarchical Insulation Beat a Second Redundant Platform (H2 S, H3 R)
Adding a single peer-to-peer link `W ↔ C` (`Mediated_Star` → `Peer_Backup_Ring`) cuts `shock P` total collapse from **6/6 (100%)** to **1/6 (16.67%)** (**83.33% reduction**) and raises mean surviving integration by **+0.920750 bits**. By contrast, adding a second redundant platform `B` without a direct `W ↔ C` link (`Dual_Hub`, `K_{2,2}`) retains only **27.41%** of baseline `global_phi_mean` and still collapses on **3/6** pairs (including both `XOR` modes!). Why? When `P` fails in `Dual_Hub`, the surviving `{B, W, C}` subsystem reduces to a 3-node star centered on `B` where both `W` and `C` copy `B ⊕ P_bg`; under `XOR`, `W = C` in every reachable state, forcing `B' = W ⊕ C = 0` identically and collapsing `Φ_4` to `0`. Meanwhile, `Hierarchical_Tree` (`B ↔ P ↔ W ↔ C`) insulates `C` from `P` altogether, retaining **77.86%** of baseline integration in the surviving `{W, C}` dyad — ranking **#1** across all four topologies.

### 3.3 Why Random-Noise Outage Preserves Conjunctive Subcores Better Than Freeze-to-0 (H4 R)
Our preregistered prediction H4 was **completely inverted**: across all **28** non-zero `(topology, rule, target)` triples at `q = 1.0`, `freeze0` won **0 / 28 (0.00%)**, `noise` won **10 / 28 (35.71%)**, and **18 / 28 (64.29%)** were exact ties.
- **Exact mechanism (background conditioning in IIT 4.0):** For any surviving subcore `S` excluding the failed node `target`, `target` acts as a fixed background condition `state[target]`. Under self-dual rules (`MAJ`, `XOR`), `state[target] = 0` and `state[target] = 1` yield identical subcore `Φ_4`, producing **18 / 18** exact ties. Under conjunctive `AND`, however, `freeze0` makes `state[target] = 1` **unreachable**; every reachable state has `target = 0`, which permanently forces `0 ∧ x = 0` on every downstream `AND` gate and annihilates subcore `Φ_4` (`0.000000`). Under `noise`, `target = 1` states remain reachable, where `1 ∧ x = x` acts as an identity pass-through and preserves surviving subcore integration (e.g., `0.8000` bits in `Peer_Backup_Ring`, `0.6667` in `Hierarchical_Tree`, `0.2697` in `Dual_Hub`).
- **Partial-outage caveat:** During *partial* outage (`0 < q < 1`), `noise` destroys whole-system integration `whole_phi` *much faster* than `freeze0` (e.g., on `Dual_Hub AND`, `q_50_whole = 0.0909` under `noise` vs `0.2500` under `freeze0`; on `Mediated_Star AND`, `0.1564` vs `0.5000`). Thus `noise` hurts the *whole* earlier, whereas `freeze0` kills *conjunctive subcores* completely at `q = 1`.

### 3.4 Mediated Star Platform vs. Spoke Outage and Outage-Induced Emergence (H1 R)
On `Mediated_Star`, `shock P` causes **6/6 (100%)** collapse at `q = 1.0` while `shock W` survives in **3/6** pairs (`AND + noise`: `0.2572`; `MAJ + freeze0/noise`: `0.1383`). Notably, `Mediated_Star + MAJ` has `Φ_4 = 0` when healthy (`q = 0`), yet **shocking spoke `W` to `q = 1.0` emergently creates a `0.1383`-bit `{P, C, B}` complex** by converting the 3-input majority gate into a 2-input `AND`/`OR` gate. H1 was refuted on its half-life clause (`q_50_global(P) < q_50_global(W)` held in only **1/6** pairs) because under `XOR` and `AND + noise`, shocking a spoke `W` degrades `whole_phi` faster at small `q` (`q_50 = 0.100–0.425`) than shocking `P` (`0.161–0.681`).

---

## 4. Mandatory PyPhi 4.0 Upstream Issue Audit (`results/pyphi_audit.json`)

All 5 issues below are documented with exact file/line references and reproducers in `results/pyphi_audit.json`:

1. **`PYPHI-SHOCK-01` (High — `pyphi/network.py:58–75, 93–105`):** `Network(tpm, cm=None)` defaults to an all-ones CM, defeating `connectivity.is_strong()` on decoupled outage nodes (`q = 1.0`) and causing a **32.04× mean slowdown** (range **24.51×–46.30×**, e.g., `38.29 ms` vs `0.83 ms` on `Mediated_Star AND freeze0`).
2. **`PYPHI-SHOCK-02` (High — `pyphi/new_big_phi/__init__.py:297–413`):** Across 588 shocked networks, **5,602** `sia()` calls returned negative `phi` (worst **`-2.321928` bits**). Because `sia()` short-circuits on the first non-positive partition in canonical order, raw `sia.phi` broke exact node-relabeling symmetry on **42** symmetric cell pairs (`Dual_Hub` `P ↔ B` and `Hierarchical_Tree` `P ↔ W`, max asymmetry **`0.446299` bits**), whereas `max(0, sia.phi)` had **0** breaks.
3. **`PYPHI-SHOCK-03` (High — `pyphi/new_big_phi/__init__.py:291–295, 345–395`):** At near-frozen outage `q = 0.9999`, default `PRECISION = 6` produced **false-positive irreducibility (`Φ_4 > 0`)** on **2 / 12** probed states (`Mediated_Star AND 0000`: `2.254e-6` at `PRECISION=6` vs `0.0` exact at `PRECISION=9, 12`; `Dual_Hub AND 0000`: `4.008e-6` vs `0.0`) and changed the MIP on **3 / 12** states, while also incurring up to a **424.7× slowdown** vs `q = 1.0` (`382.19 ms` vs `0.90 ms` on `Peer_Backup_Ring XOR 0000`).
4. **`PYPHI-SHOCK-04` (Medium — `pyphi/subsystem.py:110–113`, `pyphi/tpm.py:675–710`):** Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` is silently bypassed by `_backward_tpm()` at `pyphi/tpm.py:699`, which unconditionally raises `StateUnreachableError` on frozen-node states (`target = 1` at `q = 1.0`). Separately, across our 588 networks, **16,920** proper-subset evaluations raised `StateUnreachableError` on states that were *reachable* in the full 4-node network (background conditioning makes the subset state unreachable), and `StateUnreachableError` double-wraps its message when pickled across `ProcessPoolExecutor` workers.
5. **`PYPHI-SHOCK-05` (Medium — `pyphi/new_big_phi/__init__.py:578–582`):** `maximal_complex()` silently drops multi-way ties across **1,484** network-states in this study (e.g., `CB|WB` 2-way and `CB|WB|WCB` 3-way ties in `Dual_Hub`) and returns `NullPhiStructure` (`phi = 0.0`) on collapsed `q = 1.0` states.
