# Findings: Algorithmic University Admissions & Holistic Review Triad (n = 4)

- **Study:** `org_frontier/studies/algorithmic_university_admissions_holistic_n4/`
- **Date:** 2026-12-18
- **Pre-registration:** `hypotheses.md` (Commit 1, `84bef4fc`, pushed before any PyPhi execution)
- **Environment:** `/workspace/obgs-venv/bin/python`, pinned PyPhi `b78d0e342`. All `77` `site-packages/pyphi/**/*.py` files verified unmodified before and after runs (SHA-256: `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471`).
- **Stub disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub raising `RuntimeError` if `setset` is invoked; whole-system `pyphi.new_big_phi.sia()` does not call `graphillion`, so this stub was never invoked.

## 1. Scale & Controls

- **Exact sweeps:** `123` unique 4-node networks (`75` main-grid cells at `eps = 0.05`, `36` additional noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}` on 3 anchors, `12` deterministic `eps = 0.0` corners), totaling `20,701` exact `pyphi.new_big_phi.sia()` calls (all reachable subsystem-states across `11` multi-node subsystems × `16` states; unreachable deterministic subsystem-states were skipped cleanly via `StateUnreachableError`) plus `1,232` control `sia` calls (`151.59 s` full runtime with `--jobs 2`).
- **C1 (Decoupled null control, `eps = 0.05`):** **PASS** — `mean_max_phi = 0.000000` bits, `0/16` positive states (`176` `sia` calls).
- **C2 (Node-relabeling invariance, reversal `(3,2,1,0)` at `(1.0, 1.0, eps = 0.05)`):** **PASS** — `48/48` states match clamped maximal-complex `Phi` within `1.11e-15` and `48/48` winning complex sets match equivariantly (`1,056` `sia` calls). However, raw `sia.phi` exhibited `40` relabeling asymmetries up to `0.885991` bits on non-winning subsystems (logged in `PYPHI-ADM-01`).
- **C3 (Maximal-noise collapse, `eps = 0.50`):** **PASS** — `9/9` anchor × rule cells yield exact `0.000000` bits across all `11 × 16 = 176` subsystem-states.

## 2. Hypothesis Verdicts (5 Supported, 1 Refuted)

| ID | Verdict | Summary & Exact Numbers |
|---|---|---|
| **H1** | **SUPPORTED** | At `(a = 1.0, h = 0.0, eps = 0.05)`, `{O, A}` uniquely wins `100.00%` (`16/16`) across `AND`, `XOR`, and `MAJ`; `S = 0.00%`, `F = 0.00%`, `mean Phi_4 = 0.000000` bits. Along `h = 0.0`, total expulsion already occurs by `a = 0.75` (`100.00%` `{O, A}` in all three rules), with a transition at `a = 0.50` (`25%` `SO`, `25%` `OA`, `25%` `SOA`, `25%` ties). |
| **H2** | **SUPPORTED** | At `(a = 1.0, h = 1.0, eps = 0.05)`, both `S` and `F` recover above `50%` across all three rules: `XOR` `S = 100.00%`, `F = 100.00%`; `AND` `S = 68.18%`, `F = 81.82%`; `MAJ` `S = 60.00%`, `F = 80.00%`. |
| **H3** | **SUPPORTED** | At `(a = 0.0, h = 1.0, eps = 0.05)`, `A = 0.00%` across all three rules and `{S, O, F}` uniquely wins `100.00%` under `XOR` (vs `14.29%` `AND`, `0.00%` `MAJ`). At `(a = 1.0, h = 1.0, eps = 0.05)`, unique 4-node `{S, O, A, F}` wins are `50.00%` under `XOR` (`mean Phi_4 = 0.416703` bits) vs `0.00%` under `AND` (`0.047140` bits) and `0.00%` under `MAJ` (`0.094279` bits). |
| **H4** | **SUPPORTED** | Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders `XOR (0.043419) > AND (0.012696) > MAJ (0.009824)` bits, with `XOR / MAJ = 4.42x` (`>= 3.0x`). |
| **H5** | **REFUTED** | `8/9` noise curves decay monotonically to `0.0` at `eps = 0.50`, and `9/9` hit exact `0.0` at `eps = 0.50`, **but** the pure human `MAJ` holistic triad `(a = 0.0, h = 1.0, MAJ)` exhibits **non-monotonic stochastic resonance**: `mean max Phi` rises from `0.000000` at `eps = 0.00` (consensus lock-in, `4` reachable states, `0` positive) to `0.137861` (`0.01`) -> `0.144067` (`0.05`) -> **`0.147779` bits (`0.15`)**, before falling to `0.110633` (`0.30`) and `0.000000` (`0.50`). |
| **H6** | **SUPPORTED** | `9/9` PyPhi 4.0 upstream audit probes reproduced with exact `file:line` locations in `results/pyphi_audit.json`; all `77/77` PyPhi files remained byte-for-byte unchanged on disk. |

## 3. Core Institutional Findings

1. **Automated screening lock-in expels both Applicant and Faculty Committee:** Once automated filtering reaches `a >= 0.75` without holistic pull-up (`h = 0.0`), Admissions Officer `O` and Automated Scorer `A` form a self-reinforcing dyad `{O, A}` (`100.00%` unique wins, `mean max Phi = 1.671429` bits at `a = 1.0, eps = 0.05`), completely expelling Applicant `S` and Faculty Committee `F` (`0.00%` inclusion).
2. **Holistic pull-up rescues human actors, but rule structure decides whether the system integrates or fractures:** At `(a = 1.0, h = 1.0, eps = 0.05)`, holistic pull-up restores `S` and `F` above `50%` under all three rules. Yet under `AND` and `MAJ`, unique 4-node `{S, O, A, F}` integration remains `0.00%`: instead, the system fractures into competing dyads (`AND`: `63.64%` `{S, F}`, `18.18%` `{O, A}`, `9.09%` `{O, F}`; `MAJ`: `40.00%` `{S, F}`, `20.00%` `{O, A}`, `20.00%` `{O, F}`, `20.00%` `{S, O, F}`). Only difference-sensitive `XOR` review unifies all four actors into a genuine 4-node complex (`50.00%` unique `{S, O, A, F}` at `eps = 0.05`, `100.00%` at `eps = 0.0`, `mean Phi_4 = 0.416703` bits).
3. **Noise-assisted integration in majority-vote holistic committees (H5 refutation):** Under deterministic `MAJ` review without automation `(a = 0.0, h = 1.0, eps = 0.0)`, majority voting locks into absorbing consensus states (`4` reachable states, `0` positive-`Phi` states, `mean max Phi = 0.0`). Introducing moderate judgment noise (`eps = 0.01 -> 0.15`) restores counterfactual differentiation and raises `mean max Phi` to `0.147779` bits at `eps = 0.15` before higher noise erodes it back to `0.0` at `eps = 0.50`.

## 4. PyPhi 4.0 Upstream Audit Summary (`results/pyphi_audit.json`)

All `9/9` probes reproduced against pinned PyPhi `b78d0e342`:
- **`PYPHI-ADM-01`** (`pyphi/new_big_phi/__init__.py:297-413`): `3,285` negative `sia.phi` calls in the 75-cell main grid (`3,518` across all sweeps; min `-2.195871` bits overall, `-0.915054` bits in main grid) plus `40` raw relabeling asymmetries in C2 up to `0.885991` bits (`MAJ`, state `(0,0,1,1)`, subsystem `OA`: `+0.877822` vs `-0.008169` bits).
- **`PYPHI-ADM-02`** (`pyphi/convert.py:218-275`, `pyphi/tpm.py:478-488`): `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `74/75` main-grid networks in `ExplicitTPM.infer_cm()` (`380` false edges).
- **`PYPHI-ADM-03`** (`pyphi/network.py:58-75`): `Network(tpm, cm=None)` caused a `29.77x` slowdown (`0.021026 s` vs `0.000706 s` per `sia` call) on sparse `(1.0, 0.0, XOR)`.
- **`PYPHI-ADM-04`** (`pyphi/tpm.py:478-488`): A single `1e-9` ghost perturbation added `3` false edges (`4 -> 7`) in `ExplicitTPM.infer_cm()`.
- **`PYPHI-ADM-05`** (`pyphi/new_big_phi/__init__.py:578-582`): `maximal_complex()` returned `10/48` 1-node singletons and flipped `5/48` tied winners under node reversal `(3, 2, 1, 0)`.
- **`PYPHI-ADM-06`** (`pyphi/new_big_phi/__init__.py:519-526`): `NullPhiStructure` lacked `.node_indices` on `8/8` zero-`Phi` states.
- **`PYPHI-ADM-07`** (`pyphi/tpm.py:329-347`): `ExplicitTPM(tpm_16x4).conditionally_independent()` raised `ValueError` (`shapes (16,4) (2,2,2,2,4)`).
- **`PYPHI-ADM-08`** (`pyphi/exceptions.py:13-19`): `StateUnreachableError` doubled its message string across `pickle.loads(pickle.dumps(...))`.
- **`PYPHI-ADM-09`** (`pyphi/partition.py:721-745`): `_cut_matrices(4, symmetric=True)` yielded `32/63` asymmetric cut matrices.

## 5. Reproduction

```bash
# Fast CI check (< 45 s; measured 31.32 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_university_admissions_holistic_n4.study --quick --jobs 2

# Full study (123 cells, 20,701 sweep sia calls; measured 151.59 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_university_admissions_holistic_n4.study --jobs 2
```
