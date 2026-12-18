# Findings: Clinical Decision Support, Physician & Patient Triad (n = 4)

- **Study**: `org_frontier/studies/clinical_ai_diagnostic_triad_n4`
- **Branch**: `study/dec18-clinical-ai-triad-n4`
- **Pre-registration**: Commit 1 (`a618b62b`, `hypotheses.md` committed prior to running experiments)
- **Engine**: PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)
- **Scale**: 75 grid cells (`5 f_alert x 5 omega x 3 rules`) at `eps = 0.05`, 13,200 exact IIT-4.0 `sia` calls (`79.33s` full run with `--jobs 2`; `30.8s` local CI `--quick` PASS)

## 1. Executive Summary & Verdicts

All three explicit controls (**C1, C2, C3**) passed. Across the six pre-registered hypotheses, four were **SUPPORTED** (**H1, H3, H5, H6**) and two were **REFUTED** (**H2, H4**):

| Item | Verdict | Key Exact Result |
|---|---|---|
| **C1** (Decoupled `AI` baseline) | **PASS** | `Phi_4 = 0.0` (0/16 positive states), `AI` inclusion `0.0%` in all 3 rules; `{Pt, Cl, EHR}` peak `Phi_3`: `XOR = 1.5879`, `MAJ/OR = 0.7939`, `AND = 0.3213` |
| **C2** (Decoupled `Pt` chart-only) | **PASS** | `Phi_4 = 0.0`, `Pt` inclusion `0.0%`; chart-only dyads `{Cl, EHR}` (8/16) and `{AI, EHR}` (8/16) capture 100% of positive states |
| **C3** (Relabeling invariance) | **PASS** | `6/6` positive states invariant (`max |diff| = 3.05e-16`); `19/35` (`54.3%`) negative-`Phi` states break invariance (up to `0.588444` bits) |
| **H1** (Alert-fatigue `{AI, EHR}` collapse) | **SUPPORTED** | At `(1.0, 0.0)`: `Phi_4 = 0.0`, `Pt`/`Cl` inclusion `0.0%`, `{AI, EHR}` capture `100.0%` in all 3 rules. High-fatigue/low-override quadrant (`f_alert >= 0.75, omega <= 0.25`) mean `{AI, EHR}` capture = `100.0%` in all 3 rules |
| **H2** (Override rescues `{Pt, Cl}` at `f_alert = 1.0`) | **REFUTED** | At `(1.0, 1.0)`, `Pt` and `Cl` inclusion remain **`0.0%`** in **all 3 rules** (`0/3` rescued; `{AI, EHR}` captures `100.0%`). Override alone cannot rescue bedside care once EHR write-back is severed |
| **H3** (`XOR` beats `AND`/`MAJ` in interior) | **SUPPORTED** | Interior (`f_alert <= 0.75, omega >= 0.25`) mean `max(0, Phi_4)`: `XOR = 0.1173` vs `MAJ = 0.0338` (`3.47x`) and `AND = 0.0295` (`3.98x`); unique 4-node win rate: `XOR = 16.57%` vs `MAJ = 7.12%` and `AND = 6.00%` |
| **H4** (Mid-override trough at `f_alert = 0.0`) | **REFUTED** | Trough holds in **`1/3` rules (`XOR` only)**: `0.2266 -> 0.1569 -> 0.3470` (`-54.8%` vs `omega = 1.0`). In `AND` (`0.2266 -> 0.0666 -> 0.0199`) and `MAJ` (`0.2266 -> 0.0663 -> 0.0578`), `Phi_4` drops monotonically with `omega` |
| **H5** (Monotonic `Phi_4` decay with `f_alert` at `omega = 1.0`) | **SUPPORTED** | Strictly monotonic drop across `{0.0, 0.25, 0.5, 0.75, 1.0}` in all 3 rules (`XOR`: `0.3470 -> 0.2252 -> 0.0726 -> 0.0351 -> 0.0`; `MAJ`: `0.0578 -> 0.0286 -> 0.0112 -> 0.0052 -> 0.0`; `AND`: `0.0199 -> 0.0144 -> 0.0093 -> 0.0045 -> 0.0`) |
| **H6** (PyPhi 4.0 upstream audit) | **SUPPORTED** | 4 distinct, reproducible upstream issues logged (`PYPHI-CLIN-01` through `PYPHI-CLIN-04`) with exact file/line references |

## 2. Core Clinical & Theoretical Findings

### 2.1 Alert Fatigue Collapses Clinical Care into an `{AI, EHR}` Loop (H1 Supported, H2 Refuted)

When automated AI alert-logging saturates the EHR (`f_alert = 1.0`), the 4-node clinical system `(Pt, Cl, AI, EHR)` loses strong connectivity (`Phi_4 = 0.0` on 16/16 states across all rules) and splits into an upstream `{AI, EHR}` alert loop feeding downstream `(Cl, Pt)`.

The sharpest surprise is the **complete refutation of H2**: giving the physician 100% override authority (`omega = 1.0`) at `f_alert = 1.0` fails to rescue `Pt` or `Cl` inclusion in *any* clinical rule (`Pt = 0.0%`, `Cl = 0.0%`, `{AI, EHR} = 100.0%` for `AND`, `XOR`, and `MAJ`). Because `{AI, EHR}` forms an undiluted 2-node copy loop while `Cl` depends on external `(AI, EHR)` inputs, the automated chart loop strictly outscores `{Pt, Cl}` on every state.

Crucially, clinician override *does* rescue bedside participation whenever the EHR retains a live write-back channel from the bedside (`f_alert < 1.0`). At `f_alert = 0.75, omega = 1.0` (only 25% bedside EHR write-back), `Pt` and `Cl` inclusion jump from `0.0%` to `43.8%` under `XOR`, `31.3%` under `MAJ`, and `12.5%` under `AND`. Governance implication: **physician override authority is structurally powerless unless the EHR preserves bedside feedback**.

### 2.2 Diagnostic-Disagreement (`XOR`) Outperforms Dual Confirmation (`AND`) and Committee (`MAJ`) (H3 Supported, H4 Refuted, H5 Supported)

Across the 16-cell strongly-connected interior (`f_alert in {0.0, 0.25, 0.5, 0.75}`, `omega in {0.25, 0.5, 0.75, 1.0}`):

- **Mean `max(0, Phi_4)`**: `XOR = 0.1173` bits vs `MAJ = 0.0338` (`3.47x`) and `AND = 0.0295` (`3.98x`).
- **Unique 4-node core win rate**: `XOR = 16.57%` vs `MAJ = 7.12%` (`2.33x`) and `AND = 6.00%` (`2.76x`).
- **At `(f_alert = 0.0, omega = 1.0)`**: `XOR` peaks at `mean_pos_phi4 = 0.3470` bits (`peak = 1.5085`, `37.5%` unique 4-node wins, `Pt = 87.5%`, `Cl = 100.0%`), whereas `MAJ` drops to `0.0578` (`10.0%` unique 4-node) and `AND` drops to `0.0199` (`0.0%` unique 4-node).

H4 was refuted on breadth because a mid-override trough (`omega = 0.5 < omega = 0.0` and `< omega = 1.0`) occurs **only in `XOR`** (`0.2266 -> 0.1569 -> 0.3470`). Under `AND` (`0.2266 -> 0.0666 -> 0.0199`) and `MAJ` (`0.2266 -> 0.0663 -> 0.0578`), raising clinician override monotonically *lowers* `Phi_4` because monotone compression (`AND`/`MAJ`) discards sensitivity to individual input flips relative to the pure 4-cycle at `omega = 0.0`.

### 2.3 Selected Grid Slice (`omega in {0.0, 0.5, 1.0}`)

| Rule | `f_alert` | `omega` | Mean `max(0, Phi_4)` | Peak `Phi_4` | Unique 4-Node | `{AI, EHR}` | `{Pt, Cl}` | `Pt` Incl. | `Cl` Incl. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `AND` | 0.00 | 0.00 | 0.2266 | 1.5085 | 25.0% | 0.0% | 0.0% | 25.0% | 100.0% |
| `AND` | 0.00 | 0.50 | 0.0666 | 0.2330 | 20.0% | 0.0% | 20.0% | 50.0% | 100.0% |
| `AND` | 0.00 | 1.00 | 0.0199 | 0.3176 | 0.0% | 0.0% | 100.0% | 100.0% | 100.0% |
| `AND` | 0.50 | 1.00 | 0.0093 | 0.1481 | 0.0% | 87.5% | 12.5% | 12.5% | 12.5% |
| `AND` | 0.75 | 1.00 | 0.0045 | 0.0717 | 0.0% | 87.5% | 12.5% | 12.5% | 12.5% |
| `AND` | 1.00 | 1.00 | 0.0000 | 0.0000 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| `XOR` | 0.00 | 0.00 | 0.2266 | 1.5085 | 25.0% | 0.0% | 0.0% | 25.0% | 100.0% |
| `XOR` | 0.00 | 0.50 | 0.1569 | 1.5085 | 25.0% | 0.0% | 25.0% | 75.0% | 100.0% |
| `XOR` | 0.00 | 1.00 | 0.3470 | 1.5085 | 37.5% | 0.0% | 50.0% | 87.5% | 100.0% |
| `XOR` | 0.50 | 1.00 | 0.0726 | 0.5158 | 0.0% | 50.0% | 43.8% | 50.0% | 50.0% |
| `XOR` | 0.75 | 1.00 | 0.0351 | 0.2298 | 0.0% | 56.3% | 43.8% | 43.8% | 43.8% |
| `XOR` | 1.00 | 1.00 | 0.0000 | 0.0000 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| `MAJ` | 0.00 | 0.00 | 0.2266 | 1.5085 | 25.0% | 0.0% | 0.0% | 25.0% | 100.0% |
| `MAJ` | 0.00 | 0.50 | 0.0663 | 0.3096 | 23.1% | 0.0% | 38.5% | 69.2% | 100.0% |
| `MAJ` | 0.00 | 1.00 | 0.0578 | 0.6311 | 10.0% | 0.0% | 60.0% | 80.0% | 100.0% |
| `MAJ` | 0.50 | 1.00 | 0.0112 | 0.1796 | 0.0% | 62.5% | 37.5% | 37.5% | 37.5% |
| `MAJ` | 0.75 | 1.00 | 0.0052 | 0.0828 | 0.0% | 68.8% | 31.3% | 31.3% | 31.3% |
| `MAJ` | 1.00 | 1.00 | 0.0000 | 0.0000 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% |

## 3. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`, H6 Supported)

Following the standing PyPhi upstream audit rule, four distinct issues were empirically verified against PyPhi 4.0 (`b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed):

1. **`PYPHI-CLIN-01` (`pyphi/network.py:94-106`, `_build_cm`) — High**: Passing `cm=None` to `pyphi.Network(tpm)` constructs an all-ones connectivity matrix, bypassing `connectivity.is_strong()` on disconnected clinical boundary cells (`f_alert = 1.0, omega = 0.0`) and causing a **20.65x slowdown** (`0.55060s` vs `0.02666s`).
2. **`PYPHI-CLIN-02` (`pyphi/new_big_phi/__init__.py:380-413`, `sia`) — High**: Negative `sia.phi` occurred on **959 / 13,200 (7.265%)** evaluations (worst `-0.832821` bits), alongside **718** `system_state` tie calls. In Control C3 (node relabeling `(3, 2, 1, 0)` at `(0.5, 0.5)`), **19 / 35 (54.3%)** negative-`Phi` states broke relabeling invariance by up to **`0.588444` bits**, while all `6/6` positive states remained invariant (`max |diff| = 3.05e-16`).
3. **`PYPHI-CLIN-03` (`pyphi/new_big_phi/__init__.py:578-582`, `maximal_complex`) — Medium**: `maximal_complex()` uses Python `max(..., default=NullPhiStructure())`, which silently drops tied complexes and returns `NullPhiStructure` lacking `.node_indices` on **18 / 96 (18.75%)** direct calls across `(0.0, 1.0)` and `(1.0, 1.0)`.
4. **`PYPHI-CLIN-04` (`pyphi/tpm.py:446-488`, `ExplicitTPM.infer_edge`/`infer_cm`; `pyphi/new_big_phi/__init__.py:350-352`) — Medium**: Exact `!=` in `infer_edge()` makes a `1e-6` ghost edge (`f_alert = 1 - 1e-6, omega = 1.0`) run **40.04x (`AND`), 145.14x (`XOR`), and 46.51x (`MAJ`) slower** just to return `<= 8.35e-7` bits; switching to `PRECISION = 6` introduces up to **`0.540583` bits** absolute error and **8 sign flips**. Additionally, `pyphi/new_big_phi/__init__.py:350-352` contains a verified dead-code bug: `if partitions == "GENERAL":` sits inside `if partitions is None:`, so it is always `False` (intended `partition_scheme == "GENERAL"`).

## 4. Reproducibility

```bash
# Quick CI check (30.8s, PASS)
/workspace/obgs-venv/bin/python ci/reproduce.py clinical-ai-diagnostic-triad-n4-quick

# Full 75-cell sweep + controls + PyPhi audit (79.3s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.clinical_ai_diagnostic_triad_n4.study --jobs 2
```
