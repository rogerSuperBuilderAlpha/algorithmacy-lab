# algorithmic_recourse_contestability_n4 — Findings

**Study:** `org_frontier/studies/algorithmic_recourse_contestability_n4`  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia` (PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)  
**Run:** 96 cells (75 noisy `eps = 0.05` grid + 15 deterministic `eps = 0.0` anchor + 6 controls), `15,442` exact `sia` evaluations, `68.19s` wall clock (`--jobs 2`).

## Verdict Tally

`H1 R, H2 S, H3 R, H4 R, H5 R, H6 S`

All three controls passed (`C1 PASS, C2 PASS, C3 PASS`). Four of five substantive hypotheses were refuted by a single structural mechanism we did not anticipate before running the grid: **Ombudsman capture**. Giving the Ombudsman `O` binding overturn authority (`alpha -> 1`) replaces Platform `P`'s direct dependence on Applicant `A` and Policy `G` with `P' = O`, which strengthens the institutional loop `{P, O, G}` and *expels* Applicant `A` from the maximal complex—even when `A` has full recourse (`r = 1.0`). Conversely, purely advisory appeals paired with full applicant recourse (`alpha = 0.0, r = 1.0`) preserve `P`'s direct sensitivity to `A` and achieve the study's highest 4-node integration under both `XOR` and `MAJ`.

## Controls

| Control | Test | Result | Exact Metrics |
|---|---|---|---|
| **C1** | Decoupled Ombudsman `O` (`alpha=0, r=0, eps=0.05`, 3 rules) | **PASS** | `0.0%` `O` inclusion, `max_pos_phi4 = 0.000000` across all 48 states |
| **C2** | Decoupled Applicant `A` (`alpha=0.5, r=0, eps=0.05`, 3 rules) | **PASS** | `0.0%` `A` inclusion, `max_pos_phi4 = 0.000000` across all 48 states |
| **C3** | Node-relabeling `(P,A,O,G)->(G,O,A,P)` at `(0.5, 0.5, eps=0.05)` | **PASS** | Positive states (`n = 3`): `max_diff = 5.55e-17 <= 1e-12`; negative states (`36 / 36` broken, `max_diff = 0.279323`) logged in `PYPHI-REC-01` |

## Hypothesis Verdicts

- **H1 — REFUTED (`R`)**: At `alpha = 0.0, r > 0, eps = 0.05` (12 cells), overall unique 4-node complex win rate was `8.33%` (`0.083333 < 25%`), passing the first clause, **but** advisory-only mean `max(0, Phi_4)` was *higher* than full contestability `(1.0, 1.0)` under `XOR` (`0.223447` vs. `0.208351`) and `MAJ` (`0.022724` vs. `0.000000`), and lower only under `AND` (`0.024948` vs. `0.047140`). At `(0.0, 1.0)`, `XOR` reached `50.0%` unique 4-node wins (`mean_pos_phi4 = 0.436225`, `max = 0.872449`), whereas `(1.0, 1.0)` fell to `0.0%` unique 4-node wins and `0.0%` Applicant `A` inclusion.
- **H2 — SUPPORTED (`S`)**: At `r = 0.0, alpha > 0, eps = 0.05` (12 cells), Applicant `A` had `0.0%` inclusion in maximal complexes and `max_pos_phi4 = 0.000000` on every state across all 3 rules, while subsystems contained in `{P, O, G}` captured `100.0%` of positive-`Phi` states. Binding appeal without applicant recourse merges `O` into the institutional core and leaves `A` completely outside.
- **H3 — REFUTED (`R`)**: At `r = 1.0, eps = 0.05`, `alpha = 1.0` beat `alpha = 0.5` on `mean_pos_phi4` only under `XOR` (`0.208351` vs. `0.151433`). Under `AND`, `mean_pos_phi4` was flat across all `alpha` (`0.047140` vs. `0.047140`, `max = 0.754232`); under `MAJ`, both collapsed to `0.000000`.
- **H4 — REFUTED (`R`)**: Across the high-contestability interior (`alpha >= 0.5, r >= 0.5, eps = 0.05`, 9 cells/rule), mean Applicant `A` inclusion (`A_in_any_max_rate`) ordered **`MAJ (36.11%) > AND (19.44%) > XOR (13.89%)`** (unique-max: `MAJ 34.72% > AND 19.44% > XOR 13.89%`), inverting the predicted `XOR > MAJ > AND`. High `alpha` under `XOR` makes `{P, O, G}` so tightly integrated (`mean_max_phi = 0.648756` at `(1.0, 1.0)`, `1.455462` at `(1.0, 0.0)`) that it crowds `A` out of the maximal complex completely at `alpha = 1.0`.
- **H5 — REFUTED (`R`)**: At the deterministic anchor `eps = 0.0`, full contestability `(1.0, 1.0)` beat both `(0.0, 1.0)` and `(1.0, 0.0)` only under `AND` (`0.166667` vs. `0.125000` and `0.000000`). Under `XOR`, advisory-only `(0.0, 1.0)` achieved `mean_pos_phi4 = 1.000000` bit with `100.0%` (`8/8`) unique 4-node complex wins—double `(1.0, 1.0)`'s `0.500000` bits (`0.0%` unique 4-node wins, `0.0%` `A` inclusion). Under `MAJ`, advisory-only `(0.0, 1.0)` retained `0.103759` bits while `(1.0, 1.0)` collapsed to `0.000000`.
- **H6 — SUPPORTED (`S`)**: Six distinct, reproducible PyPhi 4.0 upstream issues (`PYPHI-REC-01` through `PYPHI-REC-06`) were surfaced and documented in `results/pyphi_audit.json`.

## Selected Grid Summary (`eps = 0.05` & `eps = 0.0`)

| Rule | `(alpha, r)` | `eps` | Unique 4-Node Win | `A` Inclusion (Any) | `O` Inclusion (Any) | Mean `max(0, Phi_4)` | Max `Phi_4` |
|---|---|---:|---:|---:|---:|---:|---:|
| `AND` | `(0.00, 1.00)` | `0.05` | `0.0%` | `18.8%` | `18.8%` | `0.047140` | `0.754232` |
| `AND` | `(0.50, 0.50)` | `0.05` | `6.3%` | `18.8%` | `25.0%` | `0.018157` | `0.290519` |
| `AND` | `(1.00, 0.00)` | `0.05` | `0.0%` | `0.0%` | `25.0%` | `0.000000` | `0.000000` |
| `AND` | `(1.00, 1.00)` | `0.05` | `0.0%` | `18.8%` | `37.5%` | `0.047140` | `0.754232` |
| `XOR` | `(0.00, 1.00)` | `0.05` | `50.0%` | `50.0%` | `50.0%` | `0.436225` | `0.872449` |
| `XOR` | `(0.50, 0.50)` | `0.05` | `0.0%` | `0.0%` | `100.0%` | `0.025336` | `0.202689` |
| `XOR` | `(1.00, 0.00)` | `0.05` | `0.0%` | `0.0%` | `100.0%` | `0.000000` | `0.000000` |
| `XOR` | `(1.00, 1.00)` | `0.05` | `0.0%` | `0.0%` | `100.0%` | `0.208351` | `0.416703` |
| `MAJ` | `(0.00, 1.00)` | `0.05` | `0.0%` | `25.0%` | `25.0%` | `0.039702` | `0.317614` |
| `MAJ` | `(0.50, 0.50)` | `0.05` | `0.0%` | `37.5%` | `62.5%` | `0.000000` | `0.000000` |
| `MAJ` | `(1.00, 0.00)` | `0.05` | `0.0%` | `0.0%` | `62.5%` | `0.000000` | `0.000000` |
| `MAJ` | `(1.00, 1.00)` | `0.05` | `0.0%` | `37.5%` | `75.0%` | `0.000000` | `0.000000` |
| `XOR` | `(0.00, 1.00)` | `0.00` | `100.0%` | `100.0%` | `100.0%` | `1.000000` | `1.000000` |
| `XOR` | `(1.00, 1.00)` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `0.500000` | `0.500000` |

Full 96-row table: `results/grid_results.csv`. Structured summary: `results/summary.json`.

## PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

1. **`PYPHI-REC-01`** (`pyphi/new_big_phi/__init__.py:297-413`, **high**): Negative `sia.phi` occurred on `1,425 / 14,386 (9.91%)` of study grid `sia` evaluations (worst `-1.024799` bits) and broke node-relabeling invariance on `36 / 36 (100.0%)` of negative states at `(0.5, 0.5, eps=0.05)` by up to `0.279323` bits, while positive states matched to `5.55e-17`.
2. **`PYPHI-REC-02`** (`pyphi/network.py:58-92`, **medium**): `Network(tpm, cm=None)` defaults to an all-ones connectivity matrix, bypassing `is_strong()` early exit at `(0.0, 0.0, eps=0.05)` for a `27.11x` mean slowdown (`24.37x` `MAJ`, `26.42x` `AND`, `30.55x` `XOR`) and `21 / 48` spurious negative `sia.phi` states (worst `-0.661528` bits).
3. **`PYPHI-REC-03`** (`pyphi/new_big_phi/__init__.py:578-582`, **medium**): `maximal_complex()` returned `NullPhiStructure` (lacking `.node_indices`) on `14 / 144 (9.72%)` direct calls and silently dropped tied maximal complexes on `2 / 144 (1.39%)` calls.
4. **`PYPHI-REC-04`** (`pyphi/tpm.py:446-488` & `pyphi/new_big_phi/__init__.py:297-413`, **medium**): `ExplicitTPM.infer_edge()` uses exact `!=` with no tolerance, causing a `46.48x` mean slowdown (`27.26x` `MAJ`, `43.20x` `AND`, `68.98x` `XOR`) on `1e-6` ghost edges that yield `<= 3.40e-7` bits; `PRECISION = 6` also introduced `1.11e-6` max value drift vs. `PRECISION = 13`.
5. **`PYPHI-REC-05`** (`pyphi/new_big_phi/__init__.py:32-62`, **low**): Silent cause/effect `system_state` ties occurred on `1,009 / 14,386 (7.01%)` of grid `sia` evaluations.
6. **`PYPHI-REC-06`** (`pyphi/exceptions.py:13-19`, **low**): `StateUnreachableError.__init__` formats its message in `__init__` before passing it to `super().__init__`, so unpickling across `ProcessPoolExecutor` workers double-wraps the message: `"The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`.

## Reproduction

```bash
# Quick CI check (<45s)
/workspace/obgs-venv/bin/python ci/reproduce.py algorithmic-recourse-contestability-n4-quick

# Full 96-cell study (~68s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_recourse_contestability_n4.study --jobs 2
```
