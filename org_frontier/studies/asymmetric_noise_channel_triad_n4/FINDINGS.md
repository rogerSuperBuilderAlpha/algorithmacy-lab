# Findings — Heterogeneous Channel Noise: Human Fatigue vs. Algorithmic Determinism (n = 4)

**Study path:** `org_frontier/studies/asymmetric_noise_channel_triad_n4/`  
**Date:** 2026-12-18  
**Environment:** Python 3.13.5 (`/workspace/obgs-venv/bin/python`), PyPhi IIT 4.0 (`b78d0e342`), exact `pyphi.new_big_phi.sia()`, `--jobs 2`.  
**Environment disclosure:** The venv contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`.  
**PyPhi integrity:** Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files verified identical before and after the run (`7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).  
**Pre-registration:** `hypotheses.md` was committed alone as Commit 1 (`0f63bb805443fbd65cf06b180b93f45d719f52ed`) before any PyPhi computation.

---

## 1. Model, Scale & Controls

- **Model (fixed strongly connected feedback graph):** `H1' = rule(H2, A, O)`, `H2' = rule(H1, A, O)`, `A' = rule(H1, H2, O)`, `O' = rule(H1, H2, A)`; `cm[i, j] = 1` iff `i != j` (12 edges). Each node has its own symmetric noise channel: humans `H1, H2` at `eps_H`, algorithm `A` at `eps_A`, outcome `O` at baseline `0.05`.
- **Scale:** **108 unique 4-node networks** = 75 main-grid cells (`eps_H` × `eps_A` ∈ {0.01, 0.05, 0.15, 0.30, 0.50}² × {AND, XOR, MAJ}) + 33 deterministic corner probes (`eps_H = 0` with `eps_A` ∈ {0.0 … 0.50}, `eps_A = 0` with `eps_H` ∈ {0.01 … 0.50}, × 3 rules). **16,918** sweep exact `sia()` calls (some states unreachable in deterministic corners; **213** unreachable states), **26,400** C2 paired relabeling `sia()` calls, **176** determinism re-run calls = **43,494** total exact `sia()` calls in **506.68 s**.
- **Controls (3/3 PASS):**
  - **C1 (TPM/CM validity & `(0.50, 0.50)` null):** PASS. All TPM entries in `[0, 1]`; every `cm[i, j] == 0` (diagonal) entry has exact zero causal dependence; at `(eps_H, eps_A) = (0.50, 0.50)` the `H1, H2, A` columns are exactly `0.5` and `mean Phi_max = 0.000000` for all three rules (the null holds even though `O` keeps `eps_O = 0.05`).
  - **C2 (Node-relabeling invariance):** PASS on clamped `Phi` — **0/26,400** clamped asymmetries (`max |delta clamped Phi| = 0.0`). Raw `sia.phi` is not invariant: twin swap `H1 <-> H2` gives **296/13,200** raw asymmetries (max **2.417793** bits), full reversal **457/13,200** (max **2.155179** bits); total **753/26,400**.
  - **C3 (PyPhi SHA-256 & determinism):** PASS. 77-file SHA-256 unchanged; re-run of `(0.30, 0.01, XOR)` gave `max |delta Phi| = 0.0`.

---

## 2. Hypothesis Verdicts (2/6 supported, 4/6 refuted)

### H1 — Ultra-reliable AI expels fatigued humans: REFUTED (holds only under MAJ)
At `(eps_H = 0.30, eps_A = 0.01)`:
- **MAJ:** `{A, O}` unique winner on **8/14** positive-`Phi` states (**57.14%**), `H1 = H2 = 42.86%` inclusion → criterion met.
- **AND:** `{A, O}` unique on **3/11** (**27.27%**); `H1 = H2 = 45.45%`; winners `{A, O}` 3, `{H1, A}` 2, `{H2, A}` 2, `{H1, H2}` 1, `{H1, H2, A, O}` 1, `{H1, O}` 1, `{H2, O}` 1 → not met.
- **XOR:** `{A, O}` unique on **0/16** (**0.00%**); the full 4-node `{H1, H2, A, O}` wins **16/16** (`mean Phi_4 = 0.447413` bits), `H1 = H2 = 100%` → not met. Under XOR, fatigued humans stay fully integrated with a near-deterministic algorithm.

Full human expulsion does occur, but only when humans are coin flips: at `eps_H = 0.50`, `{A, O}` wins every positive-`Phi` state under AND (4/4) and MAJ (8/8) for every `eps_A` ∈ {0.01, 0.05, 0.15, 0.30}, while under XOR every `eps_H = 0.50` cell has `mean Phi_max = 0.000000`.

### H2 — Matched noise maximizes 4-node integration: SUPPORTED
For each rule the main-grid maximum of `mean Phi_4` is unique and lies on the matched diagonal `eps_H = eps_A = 0.05`: **AND 0.518736**, **XOR 3.016929**, **MAJ 0.476421** bits. Notably `0.05` is exactly the outcome's baseline noise `eps_O`, so the maximum sits where all four channels are equally noisy.

### H3 — Low total noise maximizes 4-node integration: REFUTED
At the lowest-noise cell `(0.01, 0.01)`, `mean Phi_4` is only **AND 0.146765**, **XOR 0.853571**, **MAJ 0.276582** bits — well below the `(0.05, 0.05)` peak. XOR at `(0.01, 0.01)` does not even produce a 4-node winner (0 unique 4-node wins; winners `{H1, A}`, `{H1, H2}`, `{H2, A}` at 5.33 each, `O` inclusion 0.0%). Near-deterministic channels do not maximize integration; channels matched to the outcome's noise do.

### H4 — Noisy AI restores the human triad: REFUTED (holds only under XOR)
At `(eps_H = 0.01, eps_A = 0.50)`, `A` inclusion is **0.00%** under all three rules, but:
- **XOR:** `{H1, H2, O}` unique on **16/16** (**100%**) → met.
- **AND:** `{H1, H2, O}` unique on **0/7**; winners `{H1, H2}` 4, `{H1, O}` 1.5, `{H2, O}` 1.5 (`O` inclusion 42.86%) → not met.
- **MAJ:** `{H1, H2, O}` unique on **0/14**; winners `{H1, H2}` 8, `{H1, O}` 3, `{H2, O}` 3 (`O` inclusion 42.86%) → not met.
Under AND and MAJ a coin-flip algorithm leaves the two humans bound to each other or to the outcome in dyads rather than in the triad.

### H5 — Rule ordering XOR > AND > MAJ: REFUTED
Grand mean `mean Phi_4` over the 25 main-grid cells per rule: **XOR 0.599415 > MAJ 0.122245 > AND 0.094660** bits (grand mean `mean Phi_max`: XOR 0.752297 > MAJ 0.366359 > AND 0.264608). XOR leads as predicted, but MAJ beats AND.

### H6 — PyPhi 4.0 upstream audit: SUPPORTED (8/9 probes reproduced, SHA unchanged)

---

## 3. Main-Grid `mean Phi_4` (bits; rows `eps_H`, columns `eps_A`)

| AND | 0.01 | 0.05 | 0.15 | 0.30 | 0.50 |
|---|---|---|---|---|---|
| 0.01 | 0.146765 | 0.281669 | 0.090992 | 0.040735 | 0.000000 |
| 0.05 | 0.405433 | 0.518736 | 0.083787 | 0.037510 | 0.000000 |
| 0.15 | 0.156248 | 0.149935 | 0.201229 | 0.030029 | 0.000000 |
| 0.30 | 0.057606 | 0.055278 | 0.049459 | 0.061097 | 0.000000 |
| 0.50 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

| XOR | 0.01 | 0.05 | 0.15 | 0.30 | 0.50 |
|---|---|---|---|---|---|
| 0.01 | 0.853571 | 1.638168 | 0.605868 | 0.316385 | 0.000000 |
| 0.05 | 2.357968 | 3.016929 | 0.557898 | 0.291335 | 0.000000 |
| 0.15 | 1.040379 | 0.998343 | 1.339882 | 0.233229 | 0.000000 |
| 0.30 | 0.447413 | 0.429336 | 0.384143 | 0.474529 | 0.000000 |
| 0.50 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

| MAJ | 0.01 | 0.05 | 0.15 | 0.30 | 0.50 |
|---|---|---|---|---|---|
| 0.01 | 0.276582 | 0.349400 | 0.216437 | 0.151312 | 0.000000 |
| 0.05 | 0.248240 | 0.476421 | 0.197457 | 0.137814 | 0.000000 |
| 0.15 | 0.174365 | 0.226210 | 0.145523 | 0.099990 | 0.000000 |
| 0.30 | 0.107171 | 0.102841 | 0.092015 | 0.054350 | 0.000000 |
| 0.50 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

Observations beyond the hypotheses:
- Under XOR, whenever `eps_A >= 0.30` and `eps_H <= 0.05` (also `(0.05, 0.15)`, `(0.15, 0.50)`, `(0.30, 0.50)`, and `eps_H = 0` corners), `{H1, H2, O}` wins 16/16: a noisy algorithm drops out and the human triad takes over. Under XOR at `eps_H = 0.50` the whole system is at `Phi = 0`.
- Under XOR the 4-node complex wins 16/16 across a band around matched noise (e.g. `(0.05, 0.0)`, `(0.05, 0.01)`, `(0.15, 0.0 … 0.15)`, `(0.30, 0.0 … 0.30)`).
- Deterministic corners (`eps_H = 0` or `eps_A = 0`) produce **213** unreachable states across the 33 probes.

---

## 4. PyPhi 4.0 Upstream Defects Reproduced (8/9)

| # | Defect | Location | Result |
|---|---|---|---|
| 1 | Negative raw `sia.phi` | `pyphi/new_big_phi/__init__.py:297-413` | **669/16,918** sweep calls negative, min **-3.158880** bits |
| 2 | Raw `sia.phi` node-relabeling asymmetry | `pyphi/new_big_phi/__init__.py:297-413` | **753/26,400** paired calls (twin swap 296/13,200, max 2.417793; reversal 457/13,200, max 2.155179); 0 clamped |
| 3 | `ExplicitTPM.infer_cm()` drops edges | `pyphi/tpm.py:478-488` | **27/75** main-grid networks mutated, **135** missing edges, 0 false edges — exactly the 27 networks where `eps_A = 0.50` or `eps_H = 0.50` makes a node's outgoing channel a coin flip (5 per coin node); the structural graph is fixed, so these are edges the model declares |
| 4 | `Network(tpm, cm=None)` slowdown/drift | `pyphi/network.py:94` (`_build_cm`) | **Not reproduced**: on `(0.01, 0.01, XOR)` `cm=None` infers 16 edges vs 12 explicit (adds 4 self-loops), slowdown **1.02×**, max raw drift **0.000000** |
| 5 | `1e-9` ghost-edge sensitivity in `infer_cm()` | `pyphi/tpm.py:478-488` | Adding `1e-9` to one TPM entry adds **1** inferred edge (12 → 13) |
| 6 | `maximal_complex()` / `NullPhiStructure` | `pyphi/new_big_phi/__init__.py:519-526,578-582` | **7/48** states at `(0.30, 0.01, rule)` return `NullPhiStructure`, each raising `AttributeError` on `.node_indices`; 0 relabeling flips, 0 singletons |
| 7 | `ExplicitTPM.conditionally_independent()` crash | `pyphi/tpm.py:329-341` | Valid 2D state-by-node TPM raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`; the state-by-state form works |
| 8 | `StateUnreachableError` pickle message doubling | `pyphi/exceptions.py:13-19` | Message crossing `ProcessPoolExecutor` becomes `"The state The state (1, 1, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."` (58 → 104 chars); 213 live unreachable states in the sweep |
| 9 | `_cut_matrices(4, symmetric=True)` asymmetry | `pyphi/partition.py:721-745` | **32/63** returned matrices are asymmetric |

Zero bytes of `site-packages/pyphi/` were modified (C3).

---

## 5. Reproduction

```bash
/workspace/obgs-venv/bin/python -m org_frontier.studies.asymmetric_noise_channel_triad_n4.study --quick --jobs 2
/workspace/obgs-venv/bin/python -m org_frontier.studies.asymmetric_noise_channel_triad_n4.study --jobs 2
```

Full results: `results/summary.json`, `results/pyphi_audit.json`.
