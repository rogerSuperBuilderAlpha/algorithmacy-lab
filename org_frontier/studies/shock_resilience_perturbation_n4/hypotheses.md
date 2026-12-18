# Hypotheses: External Shocks, Node Outages & Structural Resilience of Triadic Platforms (n = 4)

**Study slug:** `shock_resilience_perturbation_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (commit `b78d0e342`, stub `graphillion`), full state-space evaluation (all 16 binary states) across the whole 4-node system and all 11 non-trivial subsets (`|S| >= 2`).

## 1. Research Question

How do 4-node organizational platform topologies `(P, W, C, B)` — Primary Platform `P`, Worker `W`, Customer `C`, and Backup/Second Node `B` — degrade and survive under **partial-to-complete node outage / external shock `q ∈ [0, 1]`**?

Specifically:
1. How does exact causal fragility (`dΦ_4/dq`, half-life `q_50`, and complex-collapse threshold `q*`) differ between **platform outage** (`shock P`), **party outage** (`shock W`), and **backup outage** (`shock B`)?
2. Is a mediated star strictly more fragile to platform outage than party outage, and does adding a single peer-to-peer backup link (`W ↔ C`) cut platform-outage collapse risk by at least 50%?
3. Does **freeze-to-0** outage preserve surviving subcore integration better or worse than **random-noise** (`0.5`) outage?
4. What upstream bugs, edge cases, or performance pathologies does PyPhi 4.0 exhibit on zero-entropy (`q = 1`) vs. near-frozen (`q = 0.9999`) TPM columns?

## 2. Experimental Design

### Topologies (4)
Nodes are ordered `(0: P, 1: W, 2: C, 3: B)`. All edges are bidirectional in the healthy baseline (`q = 0`):
1. **`Mediated_Star`**: `P` central, no `W–C` link. Incoming sets: `P ← {W, C, B}`, `W ← {P}`, `C ← {P}`, `B ← {P}`.
2. **`Peer_Backup_Ring`**: `Mediated_Star` + direct `W ↔ C` backup link. Incoming sets: `P ← {W, C, B}`, `W ← {P, C}`, `C ← {P, W}`, `B ← {P}`.
3. **`Dual_Hub`**: Two redundant platforms `P, B` serving `W, C` (complete bipartite `K_{2,2}`). Incoming sets: `P ← {W, C}`, `B ← {W, C}`, `W ← {P, B}`, `C ← {P, B}`.
4. **`Hierarchical_Tree`**: 3-tier path `B ↔ P ↔ W ↔ C`. Incoming sets: `P ← {B, W}`, `W ← {P, C}`, `C ← {W}`, `B ← {P}`.

### Rule Classes (3)
For a node with `k` incoming inputs:
- **`AND`**: `1` iff all `k` inputs equal `1`, else `0` (`k=1`: copy).
- **`MAJ`**: `1` if `sum > k/2`, `0` if `sum < k/2`, and `0.5` (symmetric tie) if `sum == k/2` (`k=1`: copy; `k=2`: `(x+y)/2`; `k=3`: strict majority `>= 2`).
- **`XOR`**: parity `sum % 2` (`k=1`: copy).

### External Shock / Outage Model
For a targeted node `target ∈ {P, W, B}` and shock severity `q ∈ {0.0, 0.1, 0.2, 0.35, 0.5, 0.65, 0.8, 0.9, 1.0}`:
- **`freeze0`**: `T[s, target] = (1 - q) * T_base[s, target]` (fails to constant `0` with probability `q`).
- **`noise`**: `T[s, target] = (1 - q) * T_base[s, target] + q * 0.5` (fails to coin-flip `0.5` with probability `q`).
All non-targeted nodes keep `T_base[s, j]`.

Total unique `n = 4` networks: `12` healthy baselines (`q = 0`) + `4 × 3 × 3 × 2 × 8 = 576` shocked networks = **588 unique networks** (9,408 network-states, 103,488 subset evaluations across all 11 subsets with `|S| >= 2`), plus dedicated PyPhi audit probes at `q = 0.9999`.

### Metrics
Over reachable states `R` of each network:
- `whole_phi_mean`, `whole_phi_max`: mean and max of `max(0, Φ_4(PWCB))`.
- `global_phi_mean`, `global_phi_max`: mean and max of `max_{|S|>=2} max(0, Φ_4(S))` (peak surviving integration across whole + all subcores).
- `subcore_phi_mean`, `subcore_phi_max`: mean and max of `max_{2<=|S|<=3, target not in S} max(0, Φ_4(S))`.
- `dphi_dq_init`: initial fragility `-(phi_mean(0.1) - phi_mean(0.0)) / 0.1`.
- `q_50_whole`, `q_50_global`: linearly interpolated shock level where mean `Φ_4` drops to 50% of its `q = 0` value (`> 1.0` if retained above 50% at `q = 1.0`).
- `q_star_whole`, `q_star_global`: smallest grid `q` where `phi_max <= 1e-9` (`> 1.0` if positive at `q = 1.0`).
- `retained_global_frac_q1`: `global_phi_mean(1.0) / global_phi_mean(0.0)`.

## 3. Explicit Controls

- **C1 (Healthy Baseline Identity, `q = 0`):** For all 12 `(topology, rule)` pairs, all 6 `(target, mode)` trajectories at `q = 0` yield identical TPMs and identical `whole_phi_mean`, `global_phi_mean`, and `top_ties` (max abs diff `0.0`).
- **C2 (Complete Outage Whole-System Collapse, `q = 1`):** Across all 72 `(topology, rule, target, mode)` trajectories at `q = 1.0`, `whole_phi_max <= 1e-9` (decoupling any node eliminates 4-node irreducibility).
- **C3 (Structural Symmetry Invariance):** On `Dual_Hub`, `shock P` and `shock B` produce identical positive `whole_phi_mean` and `global_phi_mean` (`max diff <= 1e-9`); on `Hierarchical_Tree`, `shock P` and `shock W` produce identical positive `whole_phi_mean` and `global_phi_mean` (`max diff <= 1e-9`) across all rules, modes, and `q`.
- **C4 (Unreachable-State Accounting at `q = 1`):** Under `freeze0` at `q = 1.0`, all 8 states with `target = 1` are unreachable (`StateUnreachableError`) on the full 4-node system across all 36 `(topology, rule, target)` combinations; under `noise` at `q = 1.0`, `0` states are unreachable solely due to `target`.

## 4. Falsifiable Quantitative Hypotheses

- **H1 (Mediated Star Platform Fragility):** On `Mediated_Star`, `shock P` causes total collapse (`global_phi_max <= 1e-9`) at `q = 1.0` in **6 / 6 (100%)** `(rule, mode)` pairs, whereas `shock W` retains a positive surviving subcore (`global_phi_max > 1e-9`) in at least **4 / 6** pairs, AND `q_50_global(shock P) < q_50_global(shock W)` in at least **5 / 6** pairs.
- **H2 (Peer Backup Link Halves Platform-Outage Collapse Risk):** Adding the single `W ↔ C` link (`Mediated_Star` → `Peer_Backup_Ring`) reduces `shock P` total collapse rate at `q = 1.0` by **>= 50%** (from 100% to <= 50%) and increases mean `global_phi_mean(1.0)` under `shock P` by at least **+0.20 bits** across the 6 `(rule, mode)` pairs.
- **H3 (Dual-Hub Redundancy Dominates Global Resilience):** Under `shock P`, `Dual_Hub` achieves **0 / 6** total collapses at `q = 1.0`, strictly higher mean `retained_global_frac_q1` than each of the other 3 topologies, and mean `retained_global_frac_q1 >= 0.40`.
- **H4 (Freeze-to-0 Preserves Subcores Better Than Random-Noise Outage):** Across all `(topology, rule, target)` triples at `q = 1.0` where at least one outage mode has `subcore_phi_mean > 1e-9`, `freeze0` achieves strictly higher `subcore_phi_mean` than `noise` in at least **60%** of non-zero triples.
- **H5 (Parity `XOR` Outperforms Conjunctive `AND` Under Platform Outage):** Across all 4 topologies and both outage modes under `shock P` at `q = 1.0`, `XOR` achieves strictly higher mean `global_phi_mean` than `AND`, and under `freeze0` `AND` suffers **100%** collapse (`subcore_phi_max <= 1e-9`) on every topology where all surviving nodes receive `P` as an `AND` input (`Mediated_Star`, `Peer_Backup_Ring`, `Dual_Hub`).
- **H6 (PyPhi Zero-Entropy vs. Near-Frozen Audit):** Comparing `q = 1.0` (`freeze0`) vs. `q = 0.9999` reveals at least **3** distinct reproducible PyPhi 4.0 upstream issues: (1) `Network(tpm, cm=None)` fails to short-circuit `is_strong()` on decoupled zero-entropy columns (`>= 5x` slowdown vs. `infer_cm()`), (2) negative `sia.phi` values occur on stochastic shock states and break exact structural symmetries (`Dual_Hub` `P ↔ B` or `Hierarchical_Tree` `P ↔ W`), and (3) `q = 0.9999` exhibits precision/MIP or `backward_tpm()` anomalies relative to `q = 1.0`.
