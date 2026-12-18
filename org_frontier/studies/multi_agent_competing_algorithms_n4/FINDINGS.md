# Findings: Multi-Agent Competing Algorithms & Human Tie-Break Arbitration (n = 4)

**Study ID:** `multi_agent_competing_algorithms_n4`  
**Branch:** `study/dec18-multi-agent-arbitration-n4`  
**Pre-registration:** `org_frontier/studies/multi_agent_competing_algorithms_n4/hypotheses.md` (Commit 1, `aeed4d7d`, pushed prior to any PyPhi execution)  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi commit `b78d0e342`)

---

## 1. Executive Summary & Headline Discovery

We modeled **dual-algorithmic contention** as a 4-node binary Markov system `(H, A1, A2, E)`—a Human Principal `H`, two symmetrically competing algorithms `A1` and `A2` coupled directly with weight `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`, and a Shared Environment/Outcome `E`—where `H` exercises passive, nominal, or full tie-break authority `h ∈ {0.0, 0.50, 1.0}` under `rule ∈ {AND, XOR, MAJ}`. Across **105 unique 4-node networks** and **23,270 exact `sia()` calls** (`16,934` sweep + `6,336` C2 relabeling; runtime `147.35 s` on `--jobs 2`), **3/3 controls passed** and **4 of 6 pre-registered hypotheses were supported (2 refuted)**:

1. **Tight inter-algorithm coupling expels *both* the Human Principal `H` and the Shared Environment `E` (`H1` refuted on strict 3-node clause, expulsion 100% confirmed):** At `(c = 1.0, h = 0.0, eps = 0.05)`, `H` inclusion is `0.00%` across `AND`, `XOR`, and `MAJ` (`100%` algorithmic-only wins on positive-`Φ` states). However, under `XOR`, instead of the 3-node triad `{A1, A2, E}` winning `16/16`, the **2-node competing-algorithm dyad `{A1, A2}` uniquely wins `16/16` (100%) states** (`mean Φ_{A1,A2} = 1.402154` bits vs `mean Φ_{A1,A2,E} = 0.688776` bits). As `c` rises from `0.0` to `1.0` at `h = 0.0`, `XOR` undergoes a sharp phase transition at `c = 0.50` from environment-mediated coordination (`{A1, A2, E}`, `8/8`) to a closed `{A1, A2}` loop (`16/16`).
2. **Nominal 50% human tie-break authority (`h = 0.50`) fails completely under `AND` and `MAJ` (`H2` supported):** Even when `H` has active causal edges into `A1`, `A2`, and `E` at `h = 0.50`, **`H` complex inclusion remains `0.00%` across all five coupling levels `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` under both `AND` and `MAJ`**. At `(c = 1.0, h = 0.50)`, `{A1, A2, E}` and its 2-node algorithmic sub-loops out-integrate the 4-node system (`AND`: `Φ_4 = 0.059553` vs `Φ_{A1,A2,E} = 0.325518` bits; `MAJ`: `Φ_4 = 0.046245` vs `Φ_{A1,A2,E} = 0.107799` bits, `Φ_{A1,A2} = 0.279639` bits). Only `XOR` recovers `H` to `75.00%` (`Φ_4 = 0.236379` vs `Φ_{A1,A2,E} = 0.199311` bits).
3. **Full tie-break authority (`h = 1.0`) locks in 4-node integration only under `XOR` (`H3` supported):** At `(c = 1.0, h = 1.0, eps = 0.05)`, `XOR` achieves `100.00%` (`16/16`) unique 4-node `{H, A1, A2, E}` wins (`H = 100.00%`, `mean Φ_4 = 3.016929` bits), whereas `AND` (`6.25%` unique 4-node, `H = 72.73%`, `0.518736` bits) and `MAJ` (`0.00%` unique 4-node, `H = 85.71%`, `0.476421` bits) fracture across 2-node complexes.
4. **Main-grid rule ordering & 26.1× coupling amplification (`H4` supported):** Across the 45-cell main grid (`eps = 0.05`), grand `mean clamped Φ_4` strictly orders `XOR (0.312794) > AND (0.109873) > MAJ (0.096731)` bits. At `(h = 1.0, XOR)`, raising `c` from `0.0` to `1.0` amplifies `mean Φ_4` by **26.14×** (`0.115397 -> 3.016929` bits).
5. **Deterministic `eps = 0.0` state-space collapse breaks strict noise monotonicity on 3/12 curves (`H5` refuted):** All `12/12` curves decay monotonically for `eps ∈ [0.01, 0.50]` and reach `0.000000` at `eps = 0.50`. At `eps = 0.0`, however, `151` states become unreachable (`StateUnreachableError`), collapsing all-state `mean Φ_4` below the `eps = 0.01` value on `(1.0, 0.50, MAJ)` (`0.0 -> 0.055784`), `(1.0, 1.0, XOR)` (`2.000000` across `8/16` reachable states at `4.000000` bits each `-> 3.786671`), and `(1.0, 1.0, MAJ)` (`0.0 -> 0.591038`).
6. **PyPhi 4.0 upstream software audit (`H6` supported, `8/9` reproduced):** Reproduced negative raw `sia.phi`, raw node-relabeling asymmetries (including under exact twin swap `A1 ↔ A2`), `14.61×` `cm=None` slowdown, `58.82×` `1e-9` ghost-edge slowdown with `0.086043`-bit drift, `maximal_complex()` `NullPhiStructure` returns and `24/64` relabeling flips, `NullPhiStructure` `AttributeError`, live `StateUnreachableError` pickle doubling in `ProcessPoolExecutor`, and `_cut_matrices(4, symmetric=True)` `32/63` asymmetry.

---

## 2. Scale, Controls & Environment Disclosure

| Metric / Control | Result | Details |
|---|---:|---|
| Unique 4-node networks | `105` | 45 main-grid (`eps = 0.05`) + 60 additional noise-sweep cells |
| Total exact `sia()` calls | `23,270` | `16,934` sweep calls + `6,336` C2 relabeling calls (`147.35 s`, `--jobs 2`) |
| **C1** TPM/CM causal support & max-noise | **PASS** | `0/45` main-grid CM mismatches; `max clamped Φ = 0.000000` across all 12 `eps = 0.50` networks |
| **C2** Node-relabeling invariance (9 corners × 2 perms) | **PASS (clamped)** | `0/3,168` clamped asymmetries (`max |ΔΦ| = 0.000000`); `102/3,168` raw asymmetries (`max |ΔΦ| = 0.828206` bits) |
| **C3** PyPhi `site-packages` immutability | **PASS** | All `77` `*.py` files unchanged: `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52` |

**Environment Disclosure (`graphillion` stub):** The box virtual environment (`/workspace/obgs-venv/`) contains a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` because `graphillion` could not be compiled on this Linux box. Its `setset` class is only used by IIT 4.0 relations/combinatorics paths and is never called by whole-system `pyphi.new_big_phi.sia()` or `maximal_complex()`. No files inside `site-packages/pyphi/` were modified on disk (verified by C3).

---

## 3. Pre-Registered Hypothesis Verdicts (`H1–H6`)

| Hypothesis | Verdict | Key Quantitative Evidence |
|---|---|---|
| **H1** Autonomous triad expels passive `H` at `(1.0, 0.0)` | **REFUTED** | `H = 0.00%` across all 3 rules and `100%` algorithmic-only wins (`AND 14/14`, `XOR 16/16`, `MAJ 16/16`), **but** under `XOR` the 2-node dyad `{A1, A2}` uniquely wins `16/16` (`1.402154` bits), leaving `unique {A1,A2,E} = 0/16` (below the pre-registered `16/16` triad bar). |
| **H2** Nominal authority `h = 0.50` fails under tight coupling `c = 1.0` | **SUPPORTED** | `2/3` rules keep `H < 50%`: `AND = 0.00%`, `MAJ = 0.00%`, `XOR = 75.00%`. |
| **H3** Full authority `h = 1.0` recovers 4-node integration under `XOR` only | **SUPPORTED** | At `(1.0, 1.0, 0.05)`: `XOR` unique 4-node `100.00%` (`16/16`, `H = 100.00%`, `Φ_4 = 3.016929` bits) vs `AND` `6.25%` (`1/16`, `0.518736` bits) and `MAJ` `0.00%` (`0/16`, `0.476421` bits). |
| **H4** Main-grid rule ordering & `XOR` coupling amplification | **SUPPORTED** | Grand main-grid `mean Φ_4`: `XOR (0.312794) > AND (0.109873) > MAJ (0.096731)` bits; at `(h = 1.0, XOR)`, `Φ_4(c=1.0) = 3.016929 > Φ_4(c=0.0) = 0.115397` bits (`26.14×`). |
| **H5** Monotonic noise decay on `12/12` corner curves | **REFUTED** | `9/12` strictly monotonic; `3/12` dip at `eps = 0.0` due to deterministic unreachable states (`(1.0,0.50,MAJ)`, `(1.0,1.0,XOR)`, `(1.0,1.0,MAJ)`). All `12/12` are monotonic on `[0.01, 0.50]` and hit `0.000000` at `eps = 0.50`. |
| **H6** PyPhi 4.0 upstream audit reproduces `>= 7/9` defects | **SUPPORTED** | `8/9` pre-registered defects reproduced live; `D3` (`infer_cm()` on clean analytic TPMs) was `0/21` (clean negative control contrasting with `D5`). |

---

## 4. Key Main-Grid Results (`eps = 0.05`)

### 4.1 Corner & Coupling Phase-Transition Table

| `(c, h)` | Rule | `mean Φ_4` | `mean Φ_{A1,A2,E}` | `mean Φ_{A1,A2}` | `H` Incl. (%) | Unique 4-Node | Top Winning Complex(es) |
|---|---|---:|---:|---:|---:|---:|---|
| `(0.00, 0.00)` | `AND` | `0.000000` | `0.191676` | `0.000000` | `0.0%` | `0/16` | `A1E:6, A2E:6, A1A2E:2` |
| `(0.00, 0.00)` | `XOR` | `0.000000` | `0.219317` | `0.000000` | `0.0%` | `0/16` | `A1A2E:8` (`8/8` pos) |
| `(0.00, 0.00)` | `MAJ` | `0.000000` | `0.092356` | `0.000000` | `0.0%` | `0/16` | `A1E:16, A2E:16` (tied) |
| `(0.50, 0.00)` | `XOR` | `0.000000` | `0.132026` | `0.232743` | `0.0%` | `0/16` | `A1A2:11, A1A2E:2, A1E:2, A2E:2` |
| `(1.00, 0.00)` | `AND` | `0.000000` | `0.575029` | `0.329265` | `0.0%` | `0/16` | `A1E:5, A2E:5, A1A2:4, A1A2E:2` |
| `(1.00, 0.00)` | `XOR` | `0.000000` | `0.688776` | `1.402154` | `0.0%` | `0/16` | **`A1A2:16` (100% unique dyad)** |
| `(1.00, 0.00)` | `MAJ` | `0.000000` | `0.103991` | `0.318649` | `0.0%` | `0/16` | `A1A2:6, A1E:4, A2E:4, A1A2E:2` |
| `(1.00, 0.50)` | `AND` | `0.059553` | `0.325518` | `0.203718` | **`0.0%`** | `0/16` | `A1E:5, A2E:5, A1A2:4, A1A2E:2` |
| `(1.00, 0.50)` | `XOR` | `0.236379` | `0.199311` | `0.102936` | `75.0%` | `2/16` | `HE:4, HA1:4, HA2:4, HA1A2E:2` |
| `(1.00, 0.50)` | `MAJ` | `0.046245` | `0.107799` | `0.279639` | **`0.0%`** | `0/16` | `A1E:8, A2E:8, A1A2:4` |
| `(0.00, 1.00)` | `XOR` | `0.115397` | `0.000000` | `0.000000` | `100.0%` | `4/16` | `HA1A2E:4` (`4/4` pos) |
| `(1.00, 1.00)` | `AND` | `0.518736` | `0.287515` | `0.185649` | `72.7%` | `1/16` | `A1E:3, A2E:3, HE:3, A1A2:3` |
| `(1.00, 1.00)` | `XOR` | **`3.016929`** | `0.966637` | `1.180736` | **`100.0%`** | **`16/16`** | **`HA1A2E:16` (100% unique 4-node)** |
| `(1.00, 1.00)` | `MAJ` | `0.476421` | `0.233160` | `0.486862` | `85.7%` | `0/16` | `A1A2:8, A1E:8, A2E:8, HA2:8` |

### 4.2 Why Nominal Authority (`h = 0.50`) Fails Across Every Coupling Level
Across all five values of `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` at `h = 0.50`, Human Principal `H` has **`0.0%` inclusion** under both `AND` and `MAJ`. Even though `H` exerts 50% causal weight on `A1`, `A2`, and `E`, a convex blend of consensus/conjunctive rules dilutes `H`'s marginal causal specificity relative to the tighter internal recurrence of `{A1, A2, E}` and `{A1, A2}`. In IIT 4.0 terms, nominal oversight creates *causal edges* without creating *irreducible integration* strong enough to out-compete the autonomous algorithmic loop.

---

## 5. PyPhi 4.0 Upstream Software Audit (`results/pyphi_audit.json`)

Per the standing rule to log real upstream PyPhi 4.0 (`b78d0e342`) defects encountered during experiments:

| ID | Defect | `file:line` | Reproduced | Empirical Measurement |
|---|---|---|:---:|---|
| **D1** | Negative raw `sia.phi` | `pyphi/new_big_phi/__init__.py:297` | **YES** | `1,395 / 16,934` sweep calls negative; min `-4.193459` bits |
| **D2** | Node-relabeling asymmetry in `sia()` | `pyphi/new_big_phi/__init__.py:297` | **YES** | `102 / 3,168` raw asymmetries up to `0.828206` bits (`0` clamped), including under exact symmetric twin swap `A1 ↔ A2` (e.g., `(1.0, 0.50, AND)` swap max `0.802546` bits) |
| **D3** | `infer_cm()` round-trip mutation on clean sparse TPMs | `pyphi/tpm.py:478` | NO | `0 / 21` clean analytic sparse TPMs mutated (exact float equality holds without perturbation; contrasts with **D5**) |
| **D4** | `Network(tpm, cm=None)` all-ones default slowdown | `pyphi/network.py:98` | **YES** | `16` vs `7` edges on `(1.0, 0.0, XOR)`; **`14.61×` slowdown** (`0.4008 s` vs `0.0274 s`), `0.0` drift |
| **D5** | `1e-9` ghost edge in TPM -> `infer_cm()` & `sia()` | `pyphi/tpm.py:478` | **YES** | `+3` false edges; **`58.82×` slowdown** (`1.6134 s` vs `0.0274 s`) and **`0.086043`-bit `Φ` drift** |
| **D6** | `maximal_complex()` anomalies | `pyphi/new_big_phi/__init__.py:578` | **YES** | `9 / 64` `NullPhiStructure` returns and **`24 / 64` relabeling winner flips** across 4 corner networks |
| **D7** | `NullPhiStructure` missing `SIA` attributes | `pyphi/new_big_phi/__init__.py:519` | **YES** | Raises `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'` |
| **D8** | `StateUnreachableError` pickle doubling | `pyphi/exceptions.py:13` | **YES** | `151` live unreachable states at `eps = 0.0`; direct pickle & live `ProcessPoolExecutor` both double the message: `"The state The state (0, 1, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."` |
| **D9** | `_cut_matrices(4, symmetric=True)` asymmetry | `pyphi/partition.py:721` | **YES** | `32 / 63` cut matrices fail `M == M.T` because upper/lower triangle index order is not transposed |

---

## 6. Reproducibility

```bash
# Fast CI check (< 25 s)
python -m org_frontier.studies.multi_agent_competing_algorithms_n4.study --quick --jobs 2

# Full sweep + controls + PyPhi 4.0 audit (~147 s)
python -m org_frontier.studies.multi_agent_competing_algorithms_n4.study --jobs 2
```
