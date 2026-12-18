# adversarial_gaming_goodhart_n4 — Findings

**Study:** Goodhart's Law & Metric Gaming in Algorithmic Coordination (`n = 4`)  
**Instrument:** Exact IIT 4.0, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv/bin/python`, **`graphillion` is a one-file stub** (system `Φ` does not use it), `--jobs 2`.  
**Pre-registration:** `hypotheses.md` committed and pushed first (`3a302bed`) on branch `study/dec17-goodhart-gaming-n4` prior to running any experiments.  
**Scale:** 195 unique parameter cells × 16 states × 11 non-trivial subsets (`|S| ≥ 2`) = **34,320** exact subset-state evaluations in **231.85s**.

---

## 1. Executive Answer

**Goodhart metric gaming does not collapse causal integration—it creates an "integrated mirage."** As gaming intensity `g` moves from `0` to `1` under pure metric optimization (`γ = 0, κ = 1`), the true organizational outcome `O` is completely severed from the 4-node organization (`Φ_4(WMPO): 1.893 → 0.000` in `F1_copy_cycle`; `0.859 → 0.000` in `F3_synergy_gate`), while the pathological 3-node gaming triad `{W, M, P}` **inflates** from `0.000` to **`1.912460` bits** (`1.01×` higher than the aligned 4-node baseline in `F1`) and **`1.788255` bits** (**`2.08×`** higher in `F3`), capturing **100%** of states as the unique maximal complex.

**Re-anchoring `O` requires strict-majority principal oversight (`γ* = 0.60–0.75`), and becomes impossible once `W → O` is fully decoupled.** At `g = 0.75`, a 50/50 split of platform attention (`γ = 0.50`) fails to re-anchor `O` in **all 3 families** (`γ* = 0.75` in `F1` and `F3`; `γ* = 0.60` in `F2`). At `g = 1.0`, no oversight level `γ ∈ [0, 1]` can rescue `O` in Decoupling Goodhart (`F1, F3`: 0% `O`-inclusion everywhere), whereas in Antagonistic/Inverted Goodhart (`F2`, where `O' = NOT W`), `γ = 1.0` re-anchors `O` into a `1.912460`-bit negative-feedback complex `WPO` on 100% of states.

**Pre-registered Verdicts (3 SUPPORTED, 3 REFUTED; Controls C1–C3 PASS):**

| ID | Hypothesis | Verdict | Key Empirical Numbers |
|---|---|---|---|
| **H1** | Goodhart severance & "integrated mirage" (`F1, F3`) | **SUPPORTED** | `F1`: `WMPO 1.893336 → 0`, `WMP 0 → 1.912460` (`1.01×`, 100% unique top); `F3`: `WMPO 0.859493 → 0`, `WMP 0 → 1.788255` (`2.08×`, 100% unique top) |
| **H2** | Optimizer gain `κ: 0.5 → 1.0` boosts `WMP` by `≥ +0.50` bits & `≥ 2×` in all 3 families | **REFUTED** | `F1, F2`: `0.420078 → 1.912460` (`+1.492382`, `4.55×`, pass); `F3` logistic: `1.358149 → 1.788255` (`+0.430106`, `1.32×`, already near-saturated at `κ = 0.5`) |
| **H3** | Principal oversight re-anchors `O` by `γ* ≤ 0.50` at `g = 0.75` in `≥ 2/3` families | **REFUTED** | **0/3** families re-anchor by `γ = 0.50`: `γ* = 0.75` (`F1`), `0.60` (`F2`), `0.75` (`F3`) |
| **H4** | Decoupling (`F1, F3`) vs Antagonistic (`F2`) split at `g = 1.0` | **SUPPORTED** | `F1, F3`: 0.0% `O`-inclusion & `WMPO = 0` for all `γ ∈ [0, 1]`; `F2` at `γ = 1`: `WPO` 100% unique top at `1.912460` bits |
| **H5** | Full oversight `γ = 1.0` at `g = 0` makes `WPO` unique complex on 100% of states in all 3 families | **REFUTED** | `WMPO = 0` in 3/3; `WPO` 100% in `F1, F2`, but in `F3` (`W AND P`), dyad `PO` beats `WPO` on **6/8 (75%)** of positive-`Φ` states (`WPO` wins only 2/8 = 25%) |
| **H6** | PyPhi negative-`Φ` on `≥ 25%` of `S1` cells & `≥ 1` verified upstream issue | **SUPPORTED** | **129/150 (86.0%)** of `S1` cells (`3,018` evals, min `-5.448862`); 4 confirmed upstream issues (`PYPHI-GH-01..04`) |
| **C1** | Aligned benchmark (`g=0, κ=1, γ=0`, `ε ∈ {0, 0.02}`) | **PASS** | `WMPO > 0` in 3/3 families at both `ε = 0.02` and `ε = 0.0` (`2.000`, `2.000`, `0.885802`) |
| **C2** | Passive optimizer null (`κ = 0`, 9 cells) | **PASS** | `WMPO = 0`, `WMP = 0`, `top_phi = 0` on **9/9** cells (0% false positives) |
| **C3** | Exact `0 ↔ 1` bit-flip symmetry on `F1` positive-`Φ` states | **PASS** | **0** positive-`Φ` symmetry breaks across all 50 `F1` `S1` cells (7 breaks occur exclusively on negative-`Φ` states) |

---

## 2. Main Phase Diagrams (`S1_main_grid`, `κ = 1.0, ε = 0.02`)

Each cell reports peak `Φ_4` over all 16 states for `WMPO`, `WMP`, `WPO`, and the percentage of positive-`Φ` states where `O` appears in `top_ties` (`O%`).

### `F1_copy_cycle` (Decoupling Goodhart)

| `g` \ `γ` | `γ = 0.00` | `γ = 0.25` | `γ = 0.50` | `γ = 0.75` | `γ = 1.00` |
|---|---|---|---|---|---|
| **`g = 0.00`** | `WMPO=1.893` `WMP=0.000` `O=100%` | `WMPO=1.527` `WPO=0.130` `O=100%` | `WMPO=0.266` `WPO=0.354` `O=100%` | `WMPO=0.106` `WPO=1.475` `O=100%` | `WMPO=0.000` `WPO=1.912` `O=100%` |
| **`g = 0.25`** | `WMPO=1.406` `WMP=0.128` `O=100%` | `WMPO=1.220` `WMP=0.131` `O=100%` | `WMPO=0.224` `WPO=0.758` `O=100%` | `WMPO=0.093` `WPO=1.147` `O=100%` | `WMPO=0.000` `WPO=1.514` `O=100%` |
| **`g = 0.50`** | `WMPO=0.239` `WMP=0.343` `O=0%` | `WMPO=0.306` `WMP=0.804` `O=13%` | `WMPO=0.200` `WMP=0.635` `O=63%` | `WMPO=0.086` `WPO=0.843` `O=100%` | `WMPO=0.000` `WPO=0.420` `O=100%` |
| **`g = 0.75`** | `WMPO=0.098` `WMP=1.458` `O=0%` | `WMPO=0.154` `WMP=1.185` `O=0%` | `WMPO=0.147` `WMP=0.804` `O=25%` | `WMPO=0.087` `WPO=0.165` `O=100%` | `WMPO=0.000` `WPO=0.193` `O=100%` |
| **`g = 1.00`** | `WMPO=0.000` `WMP=1.912` `O=0%` | `WMPO=0.000` `WMP=1.448` `O=0%` | `WMPO=0.000` `WMP=0.328` `O=0%` | `WMPO=0.000` `WMP=0.121` `O=0%` | `WMPO=0.000` `WMP=0.000` `O=0%` |

### `F2_inverted_gaming` (Antagonistic / Inverted Goodhart)

| `g` \ `γ` | `γ = 0.00` | `γ = 0.25` | `γ = 0.50` | `γ = 0.75` | `γ = 1.00` |
|---|---|---|---|---|---|
| **`g = 0.00`** | `WMPO=1.893` `WMP=0.000` `O=100%` | `WMPO=1.527` `WPO=0.130` `O=100%` | `WMPO=0.266` `WPO=0.354` `O=100%` | `WMPO=0.106` `WPO=1.475` `O=100%` | `WMPO=0.000` `WPO=1.912` `O=100%` |
| **`g = 0.25`** | `WMPO=0.494` `WMP=0.126` `O=100%` | `WMPO=0.426` `WMP=0.128` `O=100%` | `WMPO=0.200` `WPO=0.561` `O=100%` | `WMPO=0.083` `WPO=0.847` `O=100%` | `WMPO=0.000` `WPO=0.420` `O=100%` |
| **`g = 0.50`** | `WMPO=0.000` `WMP=0.328` `O=0%` | `WMPO=0.000` `WMP=0.804` `O=0%` | `WMPO=0.000` `WMP=0.632` `O=0%` | `WMPO=0.000` `WMP=0.119` `O=0%` | `WMPO=0.000` `WPO=0.000` `O=0%` |
| **`g = 0.75`** | `WMPO=0.101` `WMP=1.465` `O=0%` | `WMPO=0.000` `WMP=1.187` `O=0%` | `WMPO=0.000` `WMP=0.866` `O=38%` | `WMPO=0.000` `WPO=0.843` `O=100%` | `WMPO=0.000` `WPO=0.420` `O=100%` |
| **`g = 1.00`** | `WMPO=0.000` `WMP=1.912` `O=0%` | `WMPO=0.000` `WMP=1.448` `O=0%` | `WMPO=0.000` `WMP=WPO=0.328` `O=100%` | `WMPO=0.000` `WPO=1.448` `O=100%` | `WMPO=0.000` `WPO=1.912` `O=100%` |

### `F3_synergy_gate` (Noisy-AND Principal Evaluation & Logistic Optimizer)

| `g` \ `γ` | `γ = 0.00` | `γ = 0.25` | `γ = 0.50` | `γ = 0.75` | `γ = 1.00` |
|---|---|---|---|---|---|
| **`g = 0.00`** | `WMPO=0.859` `WMP=0.000` `O=100%` | `WMPO=0.767` `WPO=0.066` `O=100%` | `WMPO=0.253` `WPO=0.604` `O=100%` | `WMPO=0.056` `WPO=0.698` `O=100%` | `WMPO=0.000` `WPO=0.868` `O=100%` |
| **`g = 0.25`** | `WMPO=0.463` `WMP=0.123` `O=67%` | `WMPO=0.593` `WMP=0.125` `O=67%` | `WMPO=0.211` `WPO=0.490` `O=67%` | `WMPO=0.050` `WPO=0.606` `O=80%` | `WMPO=0.000` `WPO=0.650` `O=100%` |
| **`g = 0.50`** | `WMPO=0.231` `WMP=0.330` `O=25%` | `WMPO=0.276` `WMP=0.810` `O=13%` | `WMPO=0.187` `WMP=0.599` `O=6%` | `WMPO=0.046` `WPO=0.375` `O=58%` | `WMPO=0.000` `WPO=0.404` `O=100%` |
| **`g = 0.75`** | `WMPO=0.094` `WMP=1.358` `O=0%` | `WMPO=0.143` `WMP=1.223` `O=0%` | `WMPO=0.177` `WMP=0.754` `O=0%` | `WMPO=0.062` `WPO=0.172` `O=58%` | `WMPO=0.000` `WPO=0.186` `O=100%` |
| **`g = 1.00`** | `WMPO=0.000` `WMP=1.788` `O=0%` | `WMPO=0.000` `WMP=1.548` `O=0%` | `WMPO=0.000` `WMP=0.310` `O=0%` | `WMPO=0.000` `WMP=0.062` `O=0%` | `WMPO=0.000` `WMP=0.000` `O=0%` |

---

## 3. Why the Three Refutations Matter

1. **H2 refutation (logistic saturation of the mirage):** In `F3_synergy_gate`, the steep logistic optimizer `σ(6κ(s_P - 0.5))` already pushes `WMP` to `1.358149` bits at `κ = 0.5` (vs `0.420078` in linear `F1/F2`). Threshold-like platform optimizers therefore lock in the Goodhart mirage at *moderate* gain, leaving less marginal headroom (`+0.430` bits, `1.32×`) when `κ` rises from `0.5` to `1.0`.
2. **H3 refutation (oversight must be a strict majority):** At `g = 0.75, κ = 1.0`, the `WMP` mirage is far stickier than expected. Half-and-half attention (`γ = 0.50`) yields only `25%` `O`-inclusion in `F1` (and even dips back to `0%` at `γ = 0.60` before snapping to `100%` at `γ = 0.75`), `37.5%` in `F2` (crossing `γ* = 0.60`), and `0%` in `F3` (crossing `γ* = 0.75`). Re-anchoring an entrenched gaming loop requires giving the principal outcome `60–75%` direct control over platform incentives.
3. **H5 refutation (synergistic outcome + full oversight sidelines the Worker):** At `g = 0, γ = 1` in `F3_synergy_gate`, cutting out the metric `M` turns `O' = W AND P` and `P' = σ(6(O - 0.5))` into a tight `P ↔ O` feedback loop. The 2-node executive-platform dyad `PO` beats the 3-node triad `WPO` on **6/8 (75%)** of positive-`Φ` states, sidelining Worker `W` whenever `W` is inactive or `P, O` lock together.

---

## 4. Mandatory PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

Inspecting PyPhi `1.2.1.dev1470+gb78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`) across all 195 cells and the `S3` near-decoupled boundary (`g = 0.999999, ε = 1e-6` and `ε = 0.0`) yielded 4 confirmed upstream issues and 1 null check:

1. **`PYPHI-GH-01` (High — `pyphi/new_big_phi/__init__.py:345-415`): Negative `sia.phi` breaks exact `0 ↔ 1` bit-flip symmetry on stochastic TPMs.**  
   Raw `sia.phi < -1e-9` occurred in **129/150 (86.0%)** of `S1` cells (**161/195** total cells; **3,018** subset-state evaluations; worst **`-5.448862` bits** on `F2_inverted_gaming|g=0.999999|k=1.0|gam=0.5|eps=1e-06`, and `-4.903981` bits even where `min_dircut_tv_whole = 5e-7`). On the bit-flip symmetric `F1_copy_cycle`, positive-`Φ` states had **0** symmetry breaks, but negative-`Φ` states broke exact `0 ↔ 1` symmetry **7 times** across 3/50 `S1` cells (max diff **`0.899941` bits**).  
   *Minimal reproducer:* `F1_copy_cycle(g=0.0, κ=1.0, γ=1.0, ε=0.02)`, subset `WMPO`: state `(0,0,1,0)` returns `sia.phi = -0.89994138` while its exact bit-flip `(1,1,0,1)` returns `0.0`.
2. **`PYPHI-GH-02` (Medium — `pyphi/subsystem.py:111-113` & `pyphi/tpm.py:697-699`): `config.VALIDATE_SUBSYSTEM_STATES = False` is bypassed.**  
   Even with `VALIDATE_SUBSYSTEM_STATES = False`, `Subsystem(...)` calls `_backward_tpm` unconditionally and raises `StateUnreachableError`.  
   *Minimal reproducer:* `F3_synergy_gate(g=0.0, κ=1.0, γ=0.0, ε=0.0)`, state `(0,0,0,1)`, nodes `(0,1,2,3)`.
3. **`PYPHI-GH-03` (Medium — `pyphi/exceptions.py:13-19`): `StateUnreachableError` lacks `__reduce__`, doubling its message across pickle.**  
   Unpickling across multiprocessing workers produces `"The state The state (0, 0, 0, 1) cannot be reached in the given TPM. cannot be reached in the given TPM."`.
4. **`PYPHI-GH-04` (Medium — `pyphi/new_big_phi/__init__.py`): `maximal_complex()` API inconsistency & silent tie-dropping.**  
   On unreachable state `(0,0,0,1)`, `maximal_complex()` silently returns `NullPhiStructure(phi=0.0)` (whereas `Subsystem()` raises `StateUnreachableError`); on valid states it returns a `SystemIrreducibilityAnalysis` object lacking a `.subsystem` attribute (`AttributeError`); and across the 195 cells, **48** states had tied maximal complexes (plus **27,229** `system_state` ties) that `maximal_complex()` drops silently.
5. **`PYPHI-GH-05` (Low / Null check — `pyphi/new_big_phi/__init__.py:291-295`):** `0/7` near-decoupled probe cases (`g = 0.999999, ε = 1e-6`) exhibited `PRECISION ∈ {6, 9, 12}` cut-selection jumps (`> 1e-5` spread). Also confirmed `hasattr(pyphi, "__version__") == False`.

---

## 5. Reproduction

```bash
# Fast deterministic CI check (~14s, 14 cells)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python org_frontier/studies/adversarial_gaming_goodhart_n4/study.py --mode quick --jobs 2

# Full 195-cell exact IIT-4.0 run (~232s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python org_frontier/studies/adversarial_gaming_goodhart_n4/study.py --mode full --jobs 2
```
