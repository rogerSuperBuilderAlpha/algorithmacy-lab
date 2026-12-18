# Findings: Algorithmic Herding vs. Personalization in a 4-Node Recommender System (`algorithmic_herding_feedback_n4`)

**Date:** 2026-12-17
**Branch:** `study/dec17-algo-herding-n4`
**Runtime:** 103.40s (`--jobs 2`, 102 cells × 16 states = 1,632 states × 11 subsets = 17,952 exact IIT-4.0 `sia` evaluations)
**Environment:** `/workspace/obgs-venv/bin/python` (Python 3.13.5, PyPhi pinned `b78d0e342`, one-file `graphillion` stub disclosed)
**Preregistration:** [`hypotheses.md`](hypotheses.md) (pushed as Commit 1 before study code)

---

## 1. Executive Summary & Verdicts

We tested whether a 4-node recommender-mediated social system `{U1, U2, R, C}` (two users, a recommender `R`, and a shared popularity/trend feed `C`) exhibits a mixed-curation sweet spot between pure personalization (`p → 1, h → 0`) and extreme herding (`h → 1`), and whether exploration noise `ε ∈ {0.0, 0.05, 0.15, 0.30}` rescues or degrades whole-system integration.

| Hypothesis / Control | Verdict | Exact Outcome |
|---|---|---|
| **C1** Boundary controls | **PARTIAL FAIL** | `B1_exogenous_broadcast` PASS (`max_whole_phi = 0`, `max_top_phi = 0`); `B3_siloed_dyads` PASS (`max_whole_phi = 0`, `top_ties = U1R|U2C` at `2.000000` bits on 16/16 states); `B4_balanced_tetradic` FAIL (`whole_phi = 1.000000` on 16/16 states, but dyads `RC|U1R|U2C` tie at `2.000000` bits on 16/16 states, so `0/16` unique 4-node MC). |
| **C2** TPM symmetries | **PASS** (TPM) / **369 PyPhi breaks** | Exact TPM symmetries hold to machine precision (`max_swap = 0.00e+00`, `max_flip = 1.11e-16`); PyPhi `sia` violates them 369 times across 85/100 parametric cells via negative-`Φ` early-exit ordering. |
| **C3** Markov stationarity | **PASS** | `max_row_err = 4.44e-16`, `max_pi_resid = 3.30e-16` across all 102 cells. |
| **H1** Pure personalization splits 4-node system | **SUPPORTED** | At `h = 0.0` (20/20 cells), `max_whole_phi = 0.0`. At `(p=1.0, h=0.0, ε=0.0)`, `U1U2RC` appears in `0/16` `top_ties`, and strictly dyadic `{U1, R}` / `{U2, R}` complexes account for **10/12 (83.33%)** of positive-`Φ` states (`U1R`: 4, `U2R`: 4, `U1R|U2R`: 2; `U1U2R`: 2; `NONE`: 4). |
| **H2** Extreme herding lockstep collapses `Φ_whole` | **SUPPORTED** | At `(p=0.0, h=1.0, ε=0.0)`, `E_π[Φ_whole] = 0.0`, `mean_whole_phi = 0.0`, `mean_top_phi = 0.0`, `0/16` states with `U1U2RC` as maximal complex (all 16 states `NONE`; only 4 states reachable, all redundant). |
| **H3** Mixed-curation interior achieves peak `Φ_whole` & unique 4-node MC | **REFUTED** | `U1U2RC` is **0/1,600** times the unique maximal complex (and **0/1,600** times even in `top_ties`). Positive `whole_phi > 0` appears in 18/100 parametric cells (36/1,600 states, exclusively on the counter-aligned states `1100` and `0011`, peaking at `+0.179401` bits at `p=1.00, h=0.50, ε=0.05`), but is always beaten by a smaller subset (`U1U2R` at `0.195560` bits or `U1C|U2C` at `0.275432` bits). Raw `mean_whole_phi` is negative on all 9 interior `ε = 0` cells (best `-0.014940` at `p=0.25, h=0.50, ε=0.00`) due to PyPhi's negative-`Φ` bug. |
| **H4** Exploration noise rescues extreme herding `(p=0, h=1)` | **REFUTED** | At `(p=0.0, h=1.0)`, `max_whole_phi = 0.0` at all `ε ∈ {0, 0.05, 0.15, 0.30}` (raw `E_π[Φ_whole]` drops to `-0.004139` at `ε=0.05` and `-0.006391` at `ε=0.15`). However, `ε > 0` DOES rescue subset-level `mean_top_phi` (`0.000 → 0.068` at `ε=0.05`) AND creates positive `whole_phi` via stochastic resonance inside the mixed-curation interior (`p ≥ 0.5, h ∈ {0.5, 0.75}`). |
| **H5** Noise monotonically degrades interior `Φ_whole` | **REFUTED** | 25/27 interior `ε` steps violate non-increasing raw `mean_whole_phi` because noise shrinks negative-`Φ` magnitudes toward 0. Even after clamping `max(0, whole_phi)`, `(p=0.5, h=0.5)`, `(p=0.75, h=0.5)`, `(p=0.5, h=0.75)`, and `(p=1.0, h=0.5)` are **non-monotone** (inverted-U stochastic resonance: `0 → >0 → decay`). By contrast, `mean_top_phi` decays monotonically with `ε` across all 9 interior cells. |
| **H6** Ergodic lockstep concentration ratio separates herding from mixed curation | **REFUTED** | Lockstep concentration holds 100% (`min P_π(u1 == u2) = 1.000000` across all 10 `h = 1.0, ε ≤ 0.05` cells; `0.957484` at `p=0.5, h=0.5, ε=0.05`), but the raw ratio `E_π[Φ_whole] / mean_uniform[Φ_whole]` is undefined because raw `mean_whole_phi ≤ 0` across all 10 herding cells and at `(p=0.5, h=0.5, ε=0.05)`. On clamped `max(0, whole_phi)`, counter-aligned states `1100/0011` are rare transients whose stationary weight rises with `ε` (ratio `0.000 → 0.092 → 0.268 → 0.505` along `p=1.0, h=0.5`). |

---

## 2. Core Scientific Mechanisms

### 2.1 Boundary Regimes (H1, H2, C1)
- **Pure personalization (`p = 1.0, h = 0.0, ε = 0.0`):** With `C' = c` decoupled, `U1U2RC` cannot integrate (`max_whole_phi = 0.0`). The recommender `R` forms distinct dyadic complexes with the users: `U1R` (4 states), `U2R` (4 states), symmetric tie `U1R|U2R` (2 states), and the 3-node triad `U1U2R` only on the 2 states where both users agree against the recommender (`1100, 0011` / `1101, 0010` subset). Thus 10/12 (83.33%) of positive-`Φ` states are strictly dyadic.
- **Extreme herding lockstep (`p = 0.0, h = 1.0, ε = 0.0`):** Only 4 states are reachable (`0000, 1111, 0001, 1110`), and `U1, U2, R` are redundant copies of `C`. Every subset of size `≥ 2` has `Φ = 0.0` on all 16 states (`NONE`: 16/16). Even at `(p = 1.0, h = 1.0, ε = 0.0)`, 14/16 states have `NONE` and only 2 states have `U1C|U2C` (`mean_top_phi = 0.034586`).
- **Deterministic structural controls (`B1, B3, B4`):**
  - `B1_exogenous_broadcast` (`p = 0, h = 0, ε = 0`): `0.0` for every multi-node subset on all 16 states.
  - `B3_siloed_dyads` (`U1'=r, R'=u1, U2'=c, C'=u2`): `whole_phi = 0.0` and exact symmetric tie `U1R|U2C` at `2.000000` bits on all 16 states.
  - `B4_balanced_tetradic` (`U1'=r, R'=u1 XOR c, C'=u2 XOR r, U2'=c`): achieves `whole_phi = 1.000000` bits on all 16 states, yet the three 2-node dyads `RC`, `U1R`, and `U2C` each achieve `2.000000` bits (`top_ties = RC|U1R|U2C` on 16/16 states). Under IIT-4.0's normalized-cut criterion, tight 2-node feedback loops out-integrate a 4-node ring even with XOR coupling.

### 2.2 Where Positive 4-Node Integration Appears — and Why Smaller Subsets Still Win (H3)
Across all 1,600 parametric state evaluations:
- **Exactly 36 states (18/100 cells)** have `whole_phi > 0`.
- **All 36/36 positive states are the two counter-aligned states `s = 1100` and `s = 0011`**, where both users agree with each other (`u1 == u2`) while opposing both algorithmic nodes (`r = c = 1 - u1`). In these states, the user consensus and the algorithmic consensus pull in opposite directions, making every partition of `{U1, U2, R, C}` costly.
- **Peak `whole_phi`** occurs at `(p = 1.00, h = 0.50, ε = 0.05)` with `whole_phi = +0.179401` bits on `1100` and `0011` (2-part MIP `{U2R, U1C}`). Even at this global peak, the 3-node triad `U1U2R` achieves `0.195560` bits, so `U1U2RC` never wins maximal-complex status (`0/1,600` states).
- Across all 1,600 parametric states, the winning maximal complexes are dominated by dyads and triads: `NONE` (682), `U1C|U2C` (174), `U1U2R` (116), `U2R` (115), `U1R` (115), `U2C` (98), `U1C` (97), `RC` (77), `U1R|U2R` (32), `U1U2C` (30), `U2RC` (28), `U1RC` (28), `U1RC|U2RC` (8).

### 2.3 Exploration-Noise Stochastic Resonance in Mixed Curation (H4, H5, H6)
Although exploration noise `ε` fails to rescue extreme herding `(p = 0, h = 1)` for `whole_phi`, it produces a sharp **stochastic-resonance onset** of positive `whole_phi` on states `1100`/`0011` inside the mixed-curation region:

| Cell `(p, h)` | `max_whole_phi` (`ε=0.00`) | `ε=0.05` | `ε=0.15` | `ε=0.30` | Clamped `E_π[max(0, Φ_whole)]` (`ε=0 → 0.05 → 0.15 → 0.30`) |
|---|---:|---:|---:|---:|---|
| `(1.00, 0.50)` | `0.000000` | **`+0.179401`** | `+0.158092` | `+0.129230` | `0.000000 → 0.002059 → 0.005298 → 0.008156` |
| `(0.75, 0.50)` | `0.000000` | `0.000000` | **`+0.153519`** | `+0.130486` | `0.000000 → 0.000000 → 0.005253 → 0.008278` |
| `(0.50, 0.50)` | `0.000000` | `0.000000` | **`+0.065968`** | `+0.053105` | `0.000000 → 0.000000 → 0.002374 → 0.003382` |
| `(0.50, 0.75)` | `0.000000` | **`+0.094959`** | `+0.093260` | `+0.080023` | `0.000000 → 0.001771 → 0.004615 → 0.006811` |
| `(0.75, 0.75)` | **`+0.078849`** | `+0.078685` | `+0.077574` | `+0.073748` | `0.000000 → 0.001948 → 0.004966 → 0.007419` |

At `ε = 0.00`, `(0.75, 0.75)` has `max_whole_phi = +0.078849` on `1100/0011` yet `E_π[max(0, Φ_whole)] = 0.000000` because `1100/0011` carry zero stationary mass under deterministic lockstep absorption. Injecting exploration noise `ε` simultaneously (a) unlocks positive `whole_phi` on `1100/0011` at `(1.00, 0.50)`, `(0.75, 0.50)`, `(0.50, 0.50)`, and `(0.50, 0.75)`, and (b) shifts stationary mass onto `1100/0011` so clamped `E_π[max(0, Φ_whole)]` rises monotonically with `ε` up to `0.008278` bits at `(0.75, 0.50, 0.30)`.

---

## 3. PyPhi Upstream Issue Audit (Standing Rule)

Full structured log in [`results/pyphi_audit.json`](results/pyphi_audit.json). Four concrete, empirically grounded upstream issues in PyPhi `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`) were encountered and reproduced:

### Issue 1 (High) — Negative `φ_s` & Permutation-Symmetry Breaking in `new_big_phi.sia`
- **Location:** `pyphi/new_big_phi/__init__.py:389-407` (early-exit `if sia.phi <= 0: break` during partition iteration).
- **Impact in this study:** **4,263 negative-`Φ` evaluations across 92/102 cells** (minimum `-1.321928` bits), causing **369 exact `U1 <-> U2` and `0 <-> 1` spin-flip symmetry violations across 85/100 parametric cells** even though the TPMs satisfy both symmetries to `0.00e+00` and `1.11e-16`. Also causes **83 `system_state` tie-spread events** (up to `0.333333` bits spread on `p=0.00, h=0.25, ε=0.00, state=(1,0,1,0)` across 3 tied cause states).
- **Minimal reproducer:** `build_parametric_tpm(p=0.0, h=0.25, eps=0.0)`: `Subsystem(net, (1,0,0,0), (0,1,2,3))` returns `sia.phi = 0.000000` (early-exiting on unidirectional `{U1, U2RC}`), whereas its exact `U1 <-> U2` mirror `(0,1,0,0)` returns `sia.phi = -0.248417` (hitting bidirectional `{U1, U2RC}` first in partition iteration order and breaking immediately).

### Issue 2 (Medium) — `StateUnreachableError` Doubles Error Message on Pickle Round-Trip
- **Location:** `pyphi/exceptions.py:15-19`.
- **Cause:** `StateUnreachableError.__init__(self, state)` formats `msg = "The state {} cannot be reached in the given TPM.".format(state)` and passes `msg` to `super().__init__(msg)` without defining `__reduce__`. When raised inside a `ProcessPoolExecutor` worker and unpickled in the parent process, Python calls `StateUnreachableError(msg)`, formatting the already-formatted string a second time.
- **Minimal reproducer:**
  ```python
  import pickle
  from pyphi.exceptions import StateUnreachableError
  e = StateUnreachableError((1, 0, 0, 0))
  assert str(pickle.loads(pickle.dumps(e))) == (
      "The state The state (1, 0, 0, 0) cannot be reached in the given TPM. "
      "cannot be reached in the given TPM."
  )
  ```
- **Fix:** Implement `def __reduce__(self): return (type(self), (self.state,))`.

### Issue 3 (Medium) — `config.VALIDATE_SUBSYSTEM_STATES = False` Silently Bypassed by `backward_tpm`
- **Location:** `pyphi/subsystem.py:111-113` and `pyphi/tpm.py:697-699`.
- **Cause:** Even when `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` disables `validate.state_reachable(self)` at line 111, line 113 unconditionally computes `self.cause_tpm = _backward_tpm(...)`, which raises `exceptions.StateUnreachableError(current_state)` whenever `np.sum(pr_current_state) == 0.0`.
- **Impact in this study:** Triggered **210 times across 24/102 cells** (deterministic `ε = 0` and boundary TPMs). Callers who disable `VALIDATE_SUBSYSTEM_STATES` expecting non-raising evaluation of unreachable states still crash unless they wrap `Subsystem(...)` in `try/except StateUnreachableError`.

### Issue 4 (Medium) — `new_big_phi.maximal_complex()` Return-Type Mismatch & Silent Tie-Dropping
- **Location:** `pyphi/new_big_phi/__init__.py:578-582`.
- **Cause:** `maximal_complex(network, state)` calls `max(irreducible_complexes(...), default=NullPhiStructure())`, returning a `SystemIrreducibilityAnalysis` on non-empty results (which exposes `.node_indices`, not `.subsystem`) but a `NullPhiStructure` on empty results—two incompatible types. In addition, `max(...)` silently drops subset ties (observed on **152 sampled tied states across 76/102 cells**), and includes 1-node self-looping singletons (e.g., returning singleton `C` with `φ_s = 1.0` on the pure feedforward broadcast `p=0, h=0, ε=0`).

---

## 4. Files Produced

- [`hypotheses.md`](hypotheses.md) — Preregistered hypotheses H1–H6 and controls C1–C3 (Commit 1).
- [`study.py`](study.py) — Full & `--quick` exact IIT-4.0 study script with PyPhi audit instrumentation.
- [`results/summary.json`](results/summary.json) — Machine-readable control and hypothesis verdicts.
- [`results/cells.csv`](results/cells.csv) — 102-row cell summary table.
- [`results/states.csv`](results/states.csv) — 1,632-row per-state table with all 11 subset `Φ` values, `top_ties`, MIPs, and stationary occupancy `π`.
- [`results/pyphi_audit.json`](results/pyphi_audit.json) — Structured upstream PyPhi audit log and minimal reproducers.
- [`substack/experiments/2026-12-17-algorithmic-herding-feedback-n4.md`](../../../substack/experiments/2026-12-17-algorithmic-herding-feedback-n4.md) — Plain-language Substack writeup.
