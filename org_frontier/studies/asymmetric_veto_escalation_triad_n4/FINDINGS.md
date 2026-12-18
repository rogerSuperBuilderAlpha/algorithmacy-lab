# Findings: Asymmetric Veto & Executive Bypass Escalation Chain (n = 4)

- **Study directory:** `org_frontier/studies/asymmetric_veto_escalation_triad_n4/`
- **Pre-registration:** [`hypotheses.md`](hypotheses.md) (committed alone on `study/dec18-asymmetric-veto-triad-n4` before any PyPhi code ran)
- **Scale:** 105 unique 4-node networks (45 main-grid cells + 60 additional noise-sweep cells), **21,452 exact `pyphi.new_big_phi.sia()` calls** across all 11 multi-node subsets and all 16 states per network (full runtime: `109.36 s` with `--jobs 2`; `--quick --jobs 2` runtime: `17.75 s`).
- **Environment & Integrity:** PyPhi pinned `b78d0e342` in `/workspace/obgs-venv/bin/python`. Combined SHA-256 across all **77** `site-packages/pyphi/**/*.py` files was `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52` before and after the run (**0 files modified**).
- **Environment Disclosure:** The virtual environment contains an unused stub file at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study never imports or calls `graphillion`.

## 1. Distinct Causal Topology

Unlike the standard `(a, o)` lock-in template, this study models an asymmetric 2-stage escalation hierarchy with an executive bypass channel across four distinct organizational roles `(P, M, A, E)`:
- **Proposer (`P`, node 0):** `q_P = (1 - g) * r2(M, E) + g * r3(M, A, E)`
- **Middle Manager (`M`, node 1):** `q_M = (1 - b) * r2(P, E) + b * M`
- **Algorithmic Risk Gate (`A`, node 2):** `q_A = g * r2(P, M) + (1 - g) * 0.5`
- **Executive Veto (`E`, node 3):** `q_E = (1 - g) * ((1 - b) * M + b * P) + g * ((1 - b) * r2(M, A) + b * r2(P, A))`

Each node flips with bit-flip noise `eps`: `p_i(s) = (1 - eps) * q_i(s) + eps * (1 - q_i(s))`, and the structural connectivity matrix `CM` is derived analytically from exact nonzero input dependence (`> 1e-12`).

## 2. Controls (C1–C3)

| Control | Scope | Result | Verdict |
| :--- | :--- | :--- | :--- |
| **C1 (Decoupled Null)** | `CM = I_4`, `eps = 0.05` (176 `sia()` calls) | `max clamped Phi = 0.000000` bits (`0` negative raw) | **PASS** |
| **C2 (Node-Relabeling Invariance)** | Reversal `(P, M, A, E) -> (E, A, M, P)` across 12 corners (`2,112` subset-state pairs) | `0 / 2,112` clamped asymmetries (`max |ΔPhi| = 0.000000`); **`67 / 2,112` raw asymmetries** up to `0.996661` bits (logged under H6) | **PASS (clamped) / PyPhi defect (raw)** |
| **C3 (Max Noise Collapse)** | `eps = 0.50` across all 12 corner networks | `max clamped Phi = 0.000000` bits across all 12 networks | **PASS** |

## 3. Hypothesis Verdicts (4 Supported, 2 Refuted)

| Hypothesis | Verdict | Exact Evidence |
| :--- | :--- | :--- |
| **H1 (Executive Bypass Expels `M`)** | **SUPPORTED** | At `b = 1.0, eps = 0.05`, `M` inclusion is **`0.00%`** across all rules at both `g = 0.0` and `g = 1.0`. At `(0.0, 1.0)`, `{P, E}` uniquely wins **100%** of positive-`Phi` states (`AND` 8/8, `XOR` 16/16, `MAJ` 16/16). At `(1.0, 1.0)`, `XOR` uniquely wins **16/16 (100%)** as the 3-node bypass triad `{P, A, E}` (`mean win Phi = 1.386519` bits). |
| **H2 (Gate Activates 4-Node Hierarchy at `(1.0, 0.0)`)** | **REFUTED** | `A` is `0.00%` across all rules at `(0.0, 0.0)`, and under `XOR` at `(1.0, 0.0)` the 4-node complex `{P, M, A, E}` uniquely wins **16/16 (100.0%)** at `mean Phi_4 = 2.262697` bits vs `AND` (`0.103536`) and `MAJ` (`0.017284`). **Refutation cause:** `A` inclusion at `(1.0, 0.0)` reaches `100.0%` under `XOR` but stays below the pre-registered `80%` bar under `AND` (**`66.67%`**) and `MAJ` (**`37.50%`**), where human dyads `{M, E}` and `{P, M}` still win half or more of states. |
| **H3 (Main-Grid `Phi_4` Rule Ordering)** | **SUPPORTED** | Across all 45 main-grid cells (`eps = 0.05`), mean clamped 4-node `Phi_4` strictly orders **`XOR (0.200861) > AND (0.022204) > MAJ (0.004402)`** bits. |
| **H4 (Partial Bypass `b = 0.50` Weakens Integration)** | **SUPPORTED** | At `(g = 1.0, b = 0.50, eps = 0.05)`, `M` remains positive under `XOR` (**`6.25%`**, 1/16 `{P, M, A, E}`), while `mean Phi_4` drops strictly below `b = 0.0` across all rules: `XOR` `2.262697 -> 0.039702` bits (`-98.2%`), `AND` `0.103536 -> 0.037107` (`-64.2%`), `MAJ` `0.017284 -> 0.007145` (`-58.7%`). |
| **H5 (Monotonic Noise Decay)** | **REFUTED** | **11 of 12** corner noise curves decay monotonically to `0.0` at `eps = 0.50`. The single exception is **gated majority hierarchy `(1.0, 0.0, MAJ)`**, which shows stochastic resonance: `0.216145 (eps=0.0) -> 0.320966 (eps=0.01) -> 0.287724 (eps=0.05) -> 0.197486 (eps=0.15) -> 0.104281 (eps=0.30) -> 0.0 (eps=0.50)` bits. |
| **H6 (PyPhi 4.0 Upstream Defect Audit)** | **SUPPORTED** | **8 of 9** pre-registered PyPhi 4.0 defects reproduced on unmodified PyPhi `b78d0e342` (threshold `>= 7/9`). |

## 4. Key Regime Table (`eps = 0.05`)

| Regime `(g, b)` | Rule | `mean Phi_4` (bits) | `mean win Phi` (bits) | Pos States | `P` % | `M` % | `A` % | `E` % | Winning Complexes |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `(0.0, 0.0)` Human Hierarchy | `AND` | 0.000000 | 0.440785 | 12/16 | 66.7 | 100.0 | 0.0 | 33.3 | `PM` (8), `ME` (4) |
| `(0.0, 0.0)` Human Hierarchy | `XOR` | 0.000000 | 1.587858 | 16/16 | 100.0 | 100.0 | 0.0 | 100.0 | `PME` (16) |
| `(0.0, 0.0)` Human Hierarchy | `MAJ` | 0.000000 | 0.324838 | 16/16 | 50.0 | 100.0 | 0.0 | 50.0 | `PM` (8), `ME` (8) |
| `(1.0, 0.0)` Gated Hierarchy | `AND` | 0.103536 | 0.223177 | 9/16 | 66.7 | 66.7 | 66.7 | 55.6 | `PA` (3), `ME` (2), `PMAE` (1), `MAE` (1), `PM` (1), `MAE\|PAE` (1) |
| `(1.0, 0.0)` Gated Hierarchy | `XOR` | 2.262697 | 2.262697 | 16/16 | 100.0 | 100.0 | 100.0 | 100.0 | `PMAE` (16) |
| `(1.0, 0.0)` Gated Hierarchy | `MAJ` | 0.017284 | 0.287724 | 16/16 | 50.0 | 62.5 | 37.5 | 62.5 | `ME` (8), `PA` (4), `PAE` (2), `PM` (2) |
| `(1.0, 0.5)` Partial Bypass | `AND` | 0.037107 | 0.174301 | 11/16 | 72.7 | 54.5 | 63.6 | 54.5 | `MAE` (3), `PA` (3), `PE` (2), `PM` (2), `PMAE` (1) |
| `(1.0, 0.5)` Partial Bypass | `XOR` | 0.039702 | 0.339054 | 16/16 | 100.0 | 6.3 | 100.0 | 37.5 | `PA` (10), `PAE` (5), `PMAE` (1) |
| `(1.0, 0.5)` Partial Bypass | `MAJ` | 0.007145 | 0.153341 | 16/16 | 87.5 | 50.0 | 37.5 | 50.0 | `PA` (6), `PME` (4), `ME` (2), `PE` (2), `PM` (2) |
| `(0.0, 1.0)` Direct Bypass | `AND` | 0.000000 | 0.378260 | 8/16 | 100.0 | 0.0 | 0.0 | 100.0 | `PE` (8) |
| `(0.0, 1.0)` Direct Bypass | `XOR` | 0.000000 | 0.735937 | 16/16 | 100.0 | 0.0 | 0.0 | 100.0 | `PE` (16) |
| `(0.0, 1.0)` Direct Bypass | `MAJ` | 0.000000 | 0.313420 | 16/16 | 100.0 | 0.0 | 0.0 | 100.0 | `PE` (16) |
| `(1.0, 1.0)` Algorithmic Bypass | `AND` | 0.000000 | 0.157657 | 6/16 | 100.0 | 0.0 | 33.3 | 66.7 | `PE` (4), `PA` (2) |
| `(1.0, 1.0)` Algorithmic Bypass | `XOR` | 0.000000 | 1.386519 | 16/16 | 100.0 | 0.0 | 100.0 | 100.0 | `PAE` (16) |
| `(1.0, 1.0)` Algorithmic Bypass | `MAJ` | 0.000000 | 0.156370 | 12/16 | 100.0 | 0.0 | 50.0 | 50.0 | `PA` (6), `PE` (6) |

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (8/9 Reproduced)

All probes ran against unmodified PyPhi `b78d0e342` (see `results/pyphi_audit.json`):

1. **Negative raw `sia.phi` (`pyphi/new_big_phi/__init__.py:297-413`):** **Reproduced** — `1,182 / 21,452` calls returned negative raw `sia.phi` (min `-2.445275` bits).
2. **C2 Node-relabeling asymmetry (`pyphi/new_big_phi/__init__.py:297-413`):** **Reproduced** — `67 / 2,112` raw asymmetries up to `0.996661` bits (`0 / 2,112` clamped asymmetries).
3. **`ExplicitTPM.infer_cm()` round-trip mutation (`pyphi/tpm.py:478-488`):** **Not reproduced** on this study's 45 main-grid 2D state-by-node TPMs (`0 / 45` mutated, `0` false edges).
4. **`Network(tpm, cm=None)` connectivity inflation (`pyphi/network.py:58-75, 94-106`):** **Reproduced** — silently inflated `CM` from `9` structural edges to `16` all-ones edges on `(1.0, 0.0, XOR, 0.05)` (`explicit_s = 3.1952 s`, `none_s = 3.1295 s`, `max_phi_drift = 0.000000`).
5. **`NullPhiStructure` attribute friction (`pyphi/new_big_phi/__init__.py:519-526`):** **Reproduced** — missing `node_indices` and `subsystem` attributes, triggering `11` live `AttributeError`s across C2 `maximal_complex()` calls.
6. **`ExplicitTPM.conditionally_independent()` 2D TPM crash (`pyphi/tpm.py:329-347`):** **Reproduced** — raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM.
7. **`StateUnreachableError` pickle doubling (`pyphi/exceptions.py:13-19`):** **Reproduced** — fired live `147` times across `eps = 0.0` runs and doubled its formatted message on `pickle.loads(pickle.dumps(err))` (`12` live worker detections).
8. **`_cut_matrices(4, symmetric=True)` asymmetry (`pyphi/partition.py:721-745`):** **Reproduced** — `32 / 63` returned matrices were asymmetric despite `symmetric=True`.
9. **`maximal_complex()` singletons & relabeling flips (`pyphi/new_big_phi/__init__.py:578-582`):** **Reproduced** — returned `80 / 192` 1-node singletons across C2 corner states and flipped the winning complex under node reversal on `1 / 192` states.
