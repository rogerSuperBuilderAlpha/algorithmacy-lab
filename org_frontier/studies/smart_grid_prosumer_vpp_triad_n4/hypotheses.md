# Hypotheses: Smart Grid Virtual Power Plant (VPP), Prosumer & Automated Dispatch Coordination (`n = 4`)

**Study:** `org_frontier/studies/smart_grid_prosumer_vpp_triad_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (pinned at commit `b78d0e342`, `PRECISION = 13`, stub `graphillion`)  
**Status:** Pre-registered before any experiment was run.

## 1. System Model

We model a 4-node smart-grid coordination system with binary nodes `(0: H, 1: B, 2: G, 3: A)`:
- **`H` (Prosumer Household)**: Rooftop solar / flexible household load (`H = 1`: exporting or responding).
- **`B` (Distributed Battery / Aggregator)**: Battery fleet / aggregator dispatching stored energy (`B = 1`: discharging).
- **`G` (Grid Utility)**: Distribution utility / system operator (`G = 1`: grid stressed / calling for support).
- **`A` (Automated Dispatch Algorithm)**: VPP automated dispatch / load-shedding controller (`A = 1`: dispatch/curtailment command active).

### Parameters
1. **Automated load-shedding authority `d ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`**: tightens the `A ↔ B ↔ G` dispatch loop and bypasses `H`.
2. **Prosumer override & peer energy-sharing `o ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`**: restores direct `H ↔ B` and `H ↔ G` reciprocity.
3. **Grid-balancing rule `r ∈ {AND, XOR, MAJ}`** used by the dispatch algorithm `A` and the utility `G`:
   - `AND`: `x ∧ y` (support only when both inputs call for it).
   - `XOR`: `x ⊕ y` (respond to imbalance / disagreement).
   - `MAJ`: `1[x + y + z ≥ 2]` (majority of three inputs).
4. **Grid-disturbance noise `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`** (main grid at `ε = 0.05`), applied symmetrically to each node's clean update probability `p_i` via `p_i^noisy = (1 - ε) p_i + ε (1 - p_i)`.

### Prosumer coupling
`c = 1 - d · (1 - o)`. The prosumer is fully coupled at `d = 0` or `o = 1`, and fully bypassed at `(d = 1, o = 0)`.

### Node Transition Equations (before noise `ε`)
Let `w_auto = d (1 - o)`, `w_peer = o`, `w_base = (1 - d)(1 - o)` (these sum to 1).
- **Battery `B`**: `p_B = w_auto · A + w_peer · H + w_base · ½ (H + G)`.
- **Utility `G`**:
  - `AND`/`XOR`: `p_G = w_auto · f_r(B, A) + (1 - w_auto) · f_r(H, B)`.
  - `MAJ`: `p_G = w_auto · MAJ(B, A, G) + (1 - w_auto) · MAJ(H, B, G)`.
- **Dispatch `A`**:
  - `AND`/`XOR`: `p_A = c · f_r(H, B) + (1 - c) · f_r(B, G)`.
  - `MAJ`: `p_A = c · MAJ(H, B, G) + (1 - c) · MAJ(B, G, A)`.
- **Household `H`**: `p_H = c · (1 - B) · G + (1 - c) · A` (the prosumer responds to battery and grid when coupled; when bypassed it is only load-shed by the dispatch command, a one-way input).

### Phase-Space Grids
- **Main grid**: `d` (5) × `o` (5) × 3 rules = **75 cells** at `ε = 0.05`.
- **Noise sweep**: `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` × `(d, o) ∈ {(0, 0), (1, 0), (1, 1), (0.5, 0.5)}` × 3 rules = **60 cells** (12 overlap the main grid).
- For every cell we compute exact IIT-4.0 `sia(subsystem).phi` across all **16 states** and all **11 non-trivial subsets** (`|S| ≥ 2`), tracking `Φ_4({H, B, G, A})`, maximal-complex winners (unique winner vs. exact ties), and inclusion of `H` in the maximal complex(es) over positive-`Φ` states (a state is positive if some subset has `Φ > 1e-12`).

---

## 2. Explicit Controls

- **C1 (H-decoupled control):** At `(d = 0.5, o = 0.5, ε = 0.05)`, set `p_H = 0.5` and replace every occurrence of `H` in the updates of `B`, `G`, `A` by its marginal `0.5`. Across all 3 rules, `Φ_4 ≤ 0` on all 16 states and `H` has `0.0%` maximal-complex inclusion.
- **C2 (Node-relabeling invariance on untied positive states):** Relabeling `(H, B, G, A) → (G, A, H, B)` at `(d = 0.5, o = 0.5, ε = 0.05)` preserves `Φ_4` on every state where `Φ_4 > 0` in either labeling, to within `1e-9`, for all 3 rules. (If this fails, the failure is reported and traced to a PyPhi tie-breaking mechanism.)
- **C3 (High-noise collapse at `ε = 0.50`):** At `ε = 0.50` every TPM entry is `0.5`, so at `(d, o) ∈ {(0, 0), (1, 0), (1, 1), (0.5, 0.5)}` and all 3 rules, no subset has `Φ > 1e-12` in any state (0 positive system states).

---

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Full automated dispatch expels the prosumer):** At `(d = 1, o = 0, ε = 0.05)`, `H` is in the maximal complex(es) on `0.0%` of positive states in all 3 rules, and the unique maximal complex is `{B, G, A}` or `{G, A}` on `≥ 50%` of positive states in all 3 rules.

- **H2 (Critical dispatch threshold `d*`):** At `o = 0`, `H` inclusion is monotonically non-increasing in `d` and crosses below `50%` at an interior threshold `d* ∈ (0, 1)` (the smallest grid `d` at which inclusion is `< 50%`) in at least 2 of 3 rules.

- **H3 (Prosumer override restores 4-node integration rather than islanding):** At `d = 1, o = 1`, the whole `{H, B, G, A}` is the unique maximal complex on a strictly larger share of positive states than the island `{H, B}`, in all 3 rules. (The alternative outcome — `{H, B}` islanding dominating — refutes H3 informatively.)

- **H4 (Dispatch-rule hierarchy):** Across the 75 main-grid cells, mean clamped `Φ_4` (mean of `max(0, Φ_4)` over 16 states, averaged over cells) orders `XOR > MAJ > AND`.

- **H5 (Noise robustness):** At `(d = 0.5, o = 0.5)`, mean clamped `Φ_4` at `ε = 0.15` is at least `50%` of its value at `ε = 0.01`, in all 3 rules.

- **H6 (PyPhi 4.0 upstream audit):** Running the study surfaces at least **2** distinct, verifiable PyPhi 4.0 upstream issues (bugs, edge cases, bottlenecks, numerical or tie-breaking quirks, or API friction), each logged with exact file/line references in `results/pyphi_audit.json`.
