# Findings: AI Clinical Trial Recruitment & Protocol-Matching Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_clinical_trial_patient_matching_n4/`  
**Pre-registration:** [`hypotheses.md`](hypotheses.md) (committed alone as Commit 1 before any PyPhi execution)  
**Script:** [`study.py`](study.py)  
**Data:** [`results/summary.json`](results/summary.json), [`results/pyphi_audit.json`](results/pyphi_audit.json)  
**Runtime:** `141.47 s` (`--jobs 2`), `148` unique networks, `24,914` exact `pyphi.new_big_phi.sia()` calls (`22,626` across sweeps + `176` C1 null + `2,112` C2 relabeling).

## Environment & Integrity Disclosures

- **Python / PyPhi:** `/workspace/obgs-venv/bin/python` with pinned PyPhi `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`).
- **PyPhi immutability:** SHA-256 across all `77` `site-packages/pyphi/**/*.py` files matched identically before and after all runs:  
  `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`. Zero PyPhi files were modified on disk.
- **Unused `graphillion` stub disclosure:** The environment contains a minimal `graphillion.py` stub (`setset` raises `RuntimeError`) because `graphillion` could not be built on this box. Whole-system `pyphi.new_big_phi.sia()` and `maximal_complex()` never invoke `graphillion`; the stub was completely unused by all computations in this study.

## Model Specification

Four binary nodes `(0: P, 1: D, 2: A, 3: S)` representing Patient (`P`), Oncologist/Investigator (`D`), AI Eligibility Matcher (`A`), and Trial Sponsor/IRB (`S`). Clean activation probabilities `q_i(s)` with automated pre-screening weight `a in {0.0, 0.25, 0.5, 0.75, 1.0}`, investigator waiver/appeal weight `w in {0.0, 0.25, 0.5, 0.75, 1.0}`, and rule `r in {AND, XOR, MAJ}` (where `MAJ(x, y) = 0.5 * (x + y)`):

- `q_P(s) = (1 - a) * D + a * ((1 - w) * 0.5 + w * S)`
- `q_D(s) = (1 - a) * P + a * ((1 - w) * A + w * r(P, A))`
- `q_A(s) = (1 - a) * 0.5 + a * ((1 - w) * S + w * r(P, S))`
- `q_S(s) = (1 - a) * 0.5 + a * ((1 - w) * A + w * r(D, A))`

Symmetric channel noise `eps` maps `p_i(s) = (1 - 2 * eps) * q_i(s) + eps`. Exact analytical connectivity matrices `cm` are supplied to `pyphi.Network`.

## Controls (3/3 Passed)

| Control | Result | Exact Evidence |
|---|---|---|
| **C1 (Decoupled / Null)** | **PASS** | `176/176` exact `sia()` calls returned `Phi = 0.0` (`0/16` positive states). |
| **C2 (Node-Relabeling Invariance)** | **PASS** | Reversing `(P, D, A, S) -> (S, A, D, P)` across `12` anchor networks (`192` states, `2,112` subsystem pairs) yielded `0/192` clamped maximal-complex `Phi` asymmetries (max diff `8.88e-16`) and `0` winner-set flips. Raw `sia.phi` showed `42/2,112` relabeling asymmetries up to `0.433332` bits (logged in `PYPHI-CT-05`). |
| **C3 (`eps = 0.50` Collapse)** | **PASS** | All `12` anchor networks at `eps = 0.50` (`2,112/2,112` `sia()` calls) collapsed to `Phi = 0.0` identically. |

## Hypothesis Verdicts (6/6 Supported)

| Hypothesis | Verdict | Key Quantitative Result |
|---|---|---|
| **H1 (Automated Pre-Screening Expulsion)** | **SUPPORTED** | At `(a = 1.0, w = 0.0, eps = 0.05)`, `{A, S}` uniquely wins `16/16` (`100.0%`) across `AND`, `XOR`, and `MAJ`; `P = 0.0%`, `D = 0.0%`. Expulsion already snaps to `100.0%` `{A, S}` by `a = 0.50`. |
| **H2 (Investigator Waiver Recovery)** | **SUPPORTED** | At `(a = 1.0, w = 1.0, eps = 0.05)`, `D` and `P` both recover `>= 50%` across all 3 rules: `XOR = 100.0% / 100.0%` (`16/16`), `AND = 75.0% / 75.0%` (`10` positive states; `77.8%` on `9` unique-winner states), `MAJ = 62.5% / 62.5%` (`16/16`). |
| **H3 (Rule-Dependent Whole-Triad Integration)** | **SUPPORTED** | At `(a = 1.0, w = 1.0, eps = 0.05)`, unique 4-node `{P, D, A, S}` wins are `100.0%` (`16/16`, `mean Phi_4 = 1.508465` bits) under `XOR`, vs `0.0%` (`0/16`) under `AND` (`0.067970` bits) and `MAJ` (`0.020984` bits), where the waiver routes around `A` into `{P, D, S}` (`7/16` `AND`, `10/16` `MAJ`) competing with `{A, S}` (`2/16` `AND`, `6/16` `MAJ`). |
| **H4 (Baseline Clinical Dyad & Grid Rule Ordering)** | **SUPPORTED** | At `a = 0.0`, `{P, D}` uniquely wins `16/16` (`100.0%`, `A = S = 0.0%`) across all `15/15` cells. Across the 75-cell main grid, mean clamped `Phi_4` strictly orders `XOR (0.105181) > AND (0.012314) > MAJ (0.007490)` bits. |
| **H5 (Monotonic Noise Decay)** | **SUPPORTED** | All `12/12` anchor noise curves (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`) decay monotonically and hit `0.0` at `eps = 0.50`. |
| **H6 (PyPhi 4.0 Upstream Audit)** | **SUPPORTED** | `9/10` read-only upstream PyPhi 4.0 probes reproduced with exact `file:line` references (`results/pyphi_audit.json`); all `77/77` PyPhi files untouched on disk. |

## Key Structural Transitions (`eps = 0.05`)

### Automated Pre-Screening Sweep Along `w = 0.0` (All Three Rules Identical)

| `a` | `P` incl. | `D` incl. | `A` incl. | `S` incl. | Unique Winners | Mean `Phi_4` (bits) |
|---:|---:|---:|---:|---:|---|---:|
| `0.00` | `100.0%` | `100.0%` | `0.0%` | `0.0%` | `{P, D}: 16/16` | `0.000000` |
| `0.25` | `100.0%` | `100.0%` | `0.0%` | `0.0%` | `{P, D}: 16/16` | `0.000000` |
| `0.50` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `{A, S}: 16/16` | `0.000000` |
| `0.75` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `{A, S}: 16/16` | `0.000000` |
| `1.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `{A, S}: 16/16` | `0.000000` |

### Investigator Waiver Sweep Along `a = 1.0`

| Rule | `w` | `P` incl. | `D` incl. | `A` incl. | `S` incl. | Mean `Phi_4` (bits) | Unique Winners (of 16) |
|---|---:|---:|---:|---:|---:|---:|---|
| `AND` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.000000` | `AS: 16` |
| `AND` | `0.25` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.003914` | `AS: 16` |
| `AND` | `0.50` | `12.5%` | `12.5%` | `87.5%` | `100.0%` | `0.012160` | `AS: 14, PDS: 2` |
| `AND` | `0.75` | `40.0%` | `40.0%` | `60.0%` | `100.0%` | `0.033217` | `AS: 9, PDS: 6` |
| `AND` | `1.00` | `75.0%` | `75.0%` | `30.0%` | `100.0%` | `0.067970` | `PDS: 7, AS: 2` (1 tie, 6 zero) |
| `XOR` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.000000` | `AS: 16` |
| `XOR` | `0.25` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.003543` | `AS: 16` |
| `XOR` | `0.50` | `75.0%` | `75.0%` | `25.0%` | `100.0%` | `0.010188` | `PDS: 12, AS: 4` |
| `XOR` | `0.75` | `50.0%` | `81.2%` | `100.0%` | `100.0%` | `0.364394` | `DAS: 7, PDAS: 6, PAS: 2, AS: 1` |
| `XOR` | `1.00` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `1.508465` | `PDAS: 16` |
| `MAJ` | `0.00` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.000000` | `AS: 16` |
| `MAJ` | `0.25` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.003011` | `AS: 16` |
| `MAJ` | `0.50` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `0.007251` | `AS: 16` |
| `MAJ` | `0.75` | `12.5%` | `12.5%` | `87.5%` | `100.0%` | `0.013120` | `AS: 14, PDS: 2` |
| `MAJ` | `1.00` | `62.5%` | `62.5%` | `37.5%` | `100.0%` | `0.020984` | `PDS: 10, AS: 6` |

### Deterministic Corners (`eps = 0.0`)

Zero noise produces substantial state unreachability (`StateUnreachableError`): `8/16` unreachable at `(0, 0)`, `12/16` at `(1, 0)`, `14/16` at `(1, 1)`, and `2–4/16` at `(0.5, 0.5)`. On the reachable states at `(1.0, 1.0)`, mean clamped `Phi_4` preserves the strict rule ordering: `XOR (2.000000) > AND (0.500000) > MAJ (0.195312)` bits.

## Standing PyPhi 4.0 Upstream Audit (`9/10` Reproduced)

Full structured output is in [`results/pyphi_audit.json`](results/pyphi_audit.json):

1. **`PYPHI-CT-01` (`new_big_phi/__init__.py:297`) — Reproduced:** `2,601 / 22,626` sweep `sia()` calls returned negative raw `sia.phi` (min `-1.808289` bits).
2. **`PYPHI-CT-02` (`convert.py:278`, `convert.py:218`, `tpm.py:478`) — Reproduced:** `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `75/75` main-grid networks in `ExplicitTPM.infer_cm()`, adding `571` false edges.
3. **`PYPHI-CT-03` (`network.py:58`) — Reproduced:** Passing `cm=None` caused a `12.81x` runtime slowdown (`0.3083 s` vs `0.0241 s`) on `(1.0, 0.0, XOR)`.
4. **`PYPHI-CT-04` (`tpm.py:478`) — Not reproduced as slowdown:** A `1e-9` perturbation in decoupled node `P` created `4` ghost false edges in `infer_cm()`, but runtime ratio was `0.90x` because the ghost edges fed into a dead-end node without forming a feedback cycle.
5. **`PYPHI-CT-05` (`new_big_phi/__init__.py:297`) — Reproduced:** Across `2,112` C2 subsystem pairs under `(P, D, A, S) -> (S, A, D, P)`, `42` raw `sia.phi` evaluations broke relabeling invariance by up to `0.433332` bits (while clamped maximal-complex `Phi` remained invariant).
6. **`PYPHI-CT-06` (`new_big_phi/__init__.py:578`) — Reproduced:** `maximal_complex()` flipped its tied winner under node-order reversal on `1/48` states (`0` singletons).
7. **`PYPHI-CT-07` (`new_big_phi/__init__.py:519,529`) — Reproduced:** `NullPhiStructure` raised `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'` on `16/16` null states.
8. **`PYPHI-CT-08` (`tpm.py:329`) — Reproduced:** `ExplicitTPM(tpm_2d).conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.
9. **`PYPHI-CT-09` (`exceptions.py:13`) — Reproduced:** Pickling/unpickling `StateUnreachableError` doubled its error message text.
10. **`PYPHI-CT-10` (`partition.py:721`) — Reproduced:** `_cut_matrices(4, symmetric=True)` returned `32/63` (`50.79%`) asymmetric matrices (`M != M.T`).

## Reproduction

```bash
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_clinical_trial_patient_matching_n4.study --quick --jobs 2
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_clinical_trial_patient_matching_n4.study --jobs 2
```
