# Findings: Algorithmic Organ Transplant Allocation & Clinical Exception Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_organ_transplant_allocation_n4/`  
**Pre-registration:** [`hypotheses.md`](hypotheses.md) (committed alone as Commit 1, `b01d3320`, before any PyPhi execution)  
**Script:** [`study.py`](study.py)  
**Data:** [`results/summary.json`](results/summary.json), [`results/pyphi_audit.json`](results/pyphi_audit.json)  
**Runtime:** `92.31 s` (`--jobs 2`), `148` unique networks, `24,914` exact `pyphi.new_big_phi.sia()` calls (`22,626` across sweeps + `176` C1 null + `2,112` C2 relabeling).

## Environment & Integrity Disclosures

- **Python / PyPhi:** `/workspace/obgs-venv/bin/python` with pinned PyPhi `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`).
- **PyPhi immutability:** Combined SHA-256 across all `77` `site-packages/pyphi/**/*.py` files matched identically before and after all runs:  
  `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`. Zero PyPhi files were modified on disk.
- **Unused `graphillion` stub disclosure:** The environment contains a minimal `graphillion.py` stub (documented as a stand-in because `graphillion` could not be built on this box). Whole-system `pyphi.new_big_phi.sia()` and `maximal_complex()` never call `graphillion`; the stub was unused by every computation in this study.
- **Model-family disclosure:** As pre-registered, the structural equations are the same algebraic form (nodes relabeled) as the lab's `algorithmic_clinical_trial_patient_matching_n4` model. After the run we compared the two `results/summary.json` files: all `75/75` main-grid cells match exactly after relabeling (`P->P, D->S, A->A, S->R`) in both unique-winner counts and mean clamped `Phi_4` (max difference `0.0`). This study therefore confirms that the sibling pattern carries over unchanged to the transplant-allocation labeling; it does not add a new dynamical structure.

## Model Specification

Four binary nodes `(0: P, 1: S, 2: A, 3: R)`: Transplant Patient (`P`), Surgeon/Transplant Committee (`S`), Allocation Algorithm (`A`), Organ Procurement Registry (`R`). Allocation automation `a in {0.0, 0.25, 0.5, 0.75, 1.0}`, clinical exception override `e in {0.0, 0.25, 0.5, 0.75, 1.0}`, rule `r in {AND, XOR, MAJ}` (with `MAJ(x, y) = 0.5 * (x + y)`):

- `q_P(s) = (1 - a) * S + a * ((1 - e) * 0.5 + e * R)`
- `q_S(s) = (1 - a) * P + a * ((1 - e) * A + e * r(P, A))`
- `q_A(s) = (1 - a) * 0.5 + a * ((1 - e) * R + e * r(P, R))`
- `q_R(s) = (1 - a) * 0.5 + a * ((1 - e) * A + e * r(S, A))`

Symmetric channel noise `eps` maps `p_i(s) = (1 - 2 * eps) * q_i(s) + eps`. Exact analytical connectivity matrices `cm` are supplied to `pyphi.Network`.

## Controls (3/3 Passed)

| Control | Result | Exact Evidence |
|---|---|---|
| **C1 (Decoupled Null)** | **PASS** | `176/176` exact `sia()` calls returned `Phi = 0.0` (`0/16` positive states). |
| **C2 (Node-Relabeling Invariance)** | **PASS** | Reversing `(P, S, A, R) -> (R, A, S, P)` across `12` anchor networks (`192` states, `2,112` subsystem pairs) gave `0/192` clamped maximal-complex `Phi` asymmetries (max diff `8.88e-16`) and `0` winner-set flips. Raw `sia.phi` showed `42/2,112` relabeling asymmetries up to `0.433332` bits (logged in `PYPHI-OTA-05`). |
| **C3 (`eps = 0.50` Collapse)** | **PASS** | All `12` anchor networks at `eps = 0.50` (`2,112/2,112` `sia()` calls) collapsed to `Phi = 0.0`. |

## Hypothesis Verdicts (6/6 Supported)

| Hypothesis | Verdict | Key Quantitative Result |
|---|---|---|
| **H1 (Automated Allocation Expulsion)** | **SUPPORTED** | At `(a = 1.0, e = 0.0, eps = 0.05)`, `{A, R}` uniquely wins `16/16` (`100.0%`) across `AND`, `XOR`, and `MAJ`; `P = 0.0%`, `S = 0.0%`. The switch already happens at `a = 0.50`. |
| **H2 (Clinical Exception Recovery)** | **SUPPORTED** | At `(a = 1.0, e = 1.0, eps = 0.05)`, `P` and `S` both recover `>= 50%` under all 3 rules: `XOR = 100.0% / 100.0%`, `AND = 75.0% / 75.0%` (`10` positive states; `77.8%` on `9` unique-winner states), `MAJ = 62.5% / 62.5%`. |
| **H3 (Rule-Dependent Four-Party Integration)** | **SUPPORTED** | At `(a = 1.0, e = 1.0, eps = 0.05)`, unique 4-node `{P, S, A, R}` wins are `100.0%` (`16/16`, mean `Phi_4 = 1.508465` bits) under `XOR`, vs `0.0%` (`0/16`) under `AND` (`0.067970` bits) and `MAJ` (`0.020984` bits), so `XOR > AND >= MAJ` and `XOR > AND > MAJ` for `Phi_4`. Under `AND`/`MAJ` the exception instead forms `{P, S, R}` (`7/16` `AND`, `10/16` `MAJ`), which leaves out `A`, competing with `{A, R}` (`2/16` `AND`, `6/16` `MAJ`). |
| **H4 (Clinical Baseline Dyad & Grid Rule Ordering)** | **SUPPORTED** | At `a = 0.0`, `{P, S}` uniquely wins `16/16` (`A = R = 0.0%`) across all `15/15` cells. Across the 75-cell main grid, mean clamped `Phi_4` strictly orders `XOR (0.105181) > AND (0.012314) > MAJ (0.007490)` bits. |
| **H5 (Monotonic Noise Decay)** | **SUPPORTED** | All `12/12` anchor noise curves (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`) decay monotonically and reach `0.0` at `eps = 0.50`. |
| **H6 (PyPhi 4.0 Upstream Audit)** | **SUPPORTED** | `9/10` read-only upstream PyPhi 4.0 probes reproduced with exact `file:line` references (`results/pyphi_audit.json`); all `77/77` PyPhi files untouched. |

## Key Structural Transitions (`eps = 0.05`)

### Automation Sweep Along `e = 0.0` (All Three Rules Identical)

| `a` | `P` incl. | `S` incl. | `A` incl. | `R` incl. | Unique Winners | Mean `Phi_4` (bits) | Mean max `Phi` (bits) |
|---:|---:|---:|---:|---:|---|---:|---:|
| `0.00` | `100.0%` | `100.0%` | `0.0%` | `0.0%` | `{P, S}: 16/16` | `0.000000` | `1.671429` |
| `0.25` | `100.0%` | `100.0%` | `0.0%` | `0.0%` | `{P, S}: 16/16` | `0.000000` | `0.468941` |
| `0.50` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `{A, R}: 16/16` | `0.000000` | `0.563526` |
| `0.75` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `{A, R}: 16/16` | `0.000000` | `1.043918` |
| `1.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `{A, R}: 16/16` | `0.000000` | `1.671429` |

### Clinical Exception Sweep Along `a = 1.0`

| Rule | `e` | `P` incl. | `S` incl. | `A` incl. | `R` incl. | Mean `Phi_4` (bits) | Unique Winners (of 16) |
|---|---:|---:|---:|---:|---:|---:|---|
| `AND` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.000000` | `AR: 16` |
| `AND` | `0.25` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.003914` | `AR: 16` |
| `AND` | `0.50` | `12.5%` | `12.5%` | `87.5%` | `100.0%` | `0.012160` | `AR: 14, PSR: 2` |
| `AND` | `0.75` | `40.0%` | `40.0%` | `60.0%` | `100.0%` | `0.033217` | `AR: 9, PSR: 6` (1 zero) |
| `AND` | `1.00` | `75.0%` | `75.0%` | `30.0%` | `100.0%` | `0.067970` | `PSR: 7, AR: 2` (1 tie, 6 zero) |
| `XOR` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.000000` | `AR: 16` |
| `XOR` | `0.25` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.003543` | `AR: 16` |
| `XOR` | `0.50` | `75.0%` | `75.0%` | `25.0%` | `100.0%` | `0.010188` | `PSR: 12, AR: 4` |
| `XOR` | `0.75` | `50.0%` | `81.2%` | `100.0%` | `100.0%` | `0.364394` | `SAR: 7, PSAR: 6, PAR: 2, AR: 1` |
| `XOR` | `1.00` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `1.508465` | `PSAR: 16` |
| `MAJ` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.000000` | `AR: 16` |
| `MAJ` | `0.25` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.003011` | `AR: 16` |
| `MAJ` | `0.50` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.007251` | `AR: 16` |
| `MAJ` | `0.75` | `12.5%` | `12.5%` | `87.5%` | `100.0%` | `0.013120` | `AR: 14, PSR: 2` |
| `MAJ` | `1.00` | `62.5%` | `62.5%` | `37.5%` | `100.0%` | `0.020984` | `PSR: 10, AR: 6` |

### Noise Curves (Mean Clamped Maximal-Complex `Phi`, bits)

| Anchor / rule | `eps=0.01` | `0.05` | `0.15` | `0.30` | `0.50` |
|---|---:|---:|---:|---:|---:|
| `(0.0, 0.0)` all rules; `(1.0, 0.0)` all rules | `1.931778` | `1.671429` | `1.106198` | `0.475718` | `0.000000` |
| `(1.0, 1.0)` `AND` | `0.627678` | `0.478940` | `0.235558` | `0.089859` | `0.000000` |
| `(1.0, 1.0)` `XOR` | `1.893336` | `1.508465` | `0.799228` | `0.233102` | `0.000000` |
| `(1.0, 1.0)` `MAJ` | `0.397789` | `0.350577` | `0.252203` | `0.134319` | `0.000000` |
| `(0.5, 0.5)` `AND` | `0.271863` | `0.243672` | `0.178185` | `0.089999` | `0.000000` |
| `(0.5, 0.5)` `XOR` | `0.218169` | `0.194162` | `0.138943` | `0.068811` | `0.000000` |
| `(0.5, 0.5)` `MAJ` | `0.306702` | `0.274536` | `0.199090` | `0.100410` | `0.000000` |

### Deterministic Corners (`eps = 0.0`)

Zero noise makes many states unreachable (`StateUnreachableError`): `8/16` unreachable at `(0, 0)`, `12/16` at `(1, 0)`, `14/16` at `(1, 1)`, and `2–4/16` at `(0.5, 0.5)`. On reachable states: `(0, 0)` gives `{P, S}` on `8/8`; `(1, 0)` gives `{A, R}` on `4/4`; at `(1, 1)` only `2/16` states are reachable, with mean clamped `Phi_4` `XOR 2.000000 > AND 0.500000 > MAJ 0.195312` bits, and `MAJ` uniquely wins `{P, S, R}` on `2/2`.

## Standing PyPhi 4.0 Upstream Audit (`9/10` Reproduced)

Full structured output is in [`results/pyphi_audit.json`](results/pyphi_audit.json):

1. **`PYPHI-OTA-01` (`new_big_phi/__init__.py:297`) — Reproduced:** `2,601 / 22,626` sweep `sia()` calls returned negative raw `sia.phi` (min `-1.808289` bits).
2. **`PYPHI-OTA-02` (`convert.py:278`, `convert.py:218`, `tpm.py:478`) — Reproduced:** `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `75/75` main-grid networks in `ExplicitTPM.infer_cm()`, adding `571` false edges.
3. **`PYPHI-OTA-03` (`network.py:58`) — Reproduced:** `cm=None` caused a `6.03x` slowdown (`0.1589 s` vs `0.0264 s`) on `(1.0, 0.0, XOR)`, with `0.0` raw `sia.phi` drift. (Timing ratios vary between runs.)
4. **`PYPHI-OTA-04` (`tpm.py:478`) — Not reproduced as a slowdown:** A `1e-9` perturbation in decoupled node `P` created `4` ghost edges in `infer_cm()`, but the runtime ratio was `0.35x`, so no slowdown occurred.
5. **`PYPHI-OTA-05` (`new_big_phi/__init__.py:297`) — Reproduced:** Across `2,112` C2 subsystem pairs under `(P, S, A, R) -> (R, A, S, P)`, `42` raw `sia.phi` evaluations broke relabeling invariance by up to `0.433332` bits (clamped maximal-complex `Phi` stayed invariant).
6. **`PYPHI-OTA-06` (`new_big_phi/__init__.py:578`) — Reproduced:** `maximal_complex()` flipped its tied winner under node-order reversal on `1/48` states (`0` singletons).
7. **`PYPHI-OTA-07` (`new_big_phi/__init__.py:519,529`) — Reproduced:** `NullPhiStructure` raised `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'` on `16/16` null states.
8. **`PYPHI-OTA-08` (`tpm.py:329`) — Reproduced:** `ExplicitTPM(tpm_2d).conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.
9. **`PYPHI-OTA-09` (`exceptions.py:13`) — Reproduced:** Pickling/unpickling `StateUnreachableError` doubled its message (`"The state (0, 0, 0, 0) cannot be reached..."` becomes `"The state The state (0, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`).
10. **`PYPHI-OTA-10` (`partition.py:721`) — Reproduced:** `_cut_matrices(4, symmetric=True)` returned `32/63` asymmetric matrices (`M != M.T`).

## Reproduction

```bash
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_organ_transplant_allocation_n4.study --quick --jobs 2
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_organ_transplant_allocation_n4.study --jobs 2
```
