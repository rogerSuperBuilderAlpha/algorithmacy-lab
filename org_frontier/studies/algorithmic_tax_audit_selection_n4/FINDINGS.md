# Findings: Algorithmic Tax Audit Selection & Compliance Triad (n = 4)

- **Study:** `org_frontier/studies/algorithmic_tax_audit_selection_n4/`
- **Pre-registration:** Committed alone as Commit 1 (`2204d11ce93c3a9147513cdf53f6ff154b9ca13a`) in `hypotheses.md` before any PyPhi execution.
- **Scale:** **135 unique 4-node networks** (75-cell main grid `a in {0.0, 0.25, 0.5, 0.75, 1.0} x r in {0.0, 0.25, 0.5, 0.75, 1.0} x {AND, XOR, MAJ}` at `eps = 0.05`, plus 48 additional noise-sweep cells across `eps in {0.01, 0.15, 0.30, 0.50}` and 12 deterministic corners at `eps = 0.0` on the 4 institutional anchors) = **23,760 exact `pyphi.new_big_phi.sia()` calls** across all 11 multi-node subsystems `x 16` binary states, plus controls C1–C3 and 9 PyPhi 4.0 upstream audit probes.
- **Full runtime:** `145.03 s` (`--jobs 2`); CI quick check runtime: `14.59 s`.

## 1. Environment & PyPhi Integrity

- **Interpreter:** `/workspace/obgs-venv/bin/python` (Python 3.13.5, pinned PyPhi `b78d0e342`).
- **Disk integrity:** All **77** `site-packages/pyphi/**/*.py` files were hashed before and after execution and remained 100% unmodified:
  - Combined SHA-256 (absolute paths): `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` (pre == post)
  - Combined SHA-256 (relative paths): `2366fbc64a4ed27670a01ca3a1162c1446c55062acec2ba27c6baa3f25ce8ae3` (pre == post)
- **Dependency disclosure:** An unused `graphillion.py` stub (`401` bytes) is present in `site-packages` because `graphillion` cannot be built on this Linux box. Exact whole-system `pyphi.new_big_phi.sia()` and `maximal_complex()` never invoke `graphillion.setset` (which is only called by relations/combinatorics paths).

## 2. Controls (C1–C3)

| Control | Scope | Outcome | Exact Numbers |
|---|---|---|---|
| **C1 (Decoupled null)** | 1 network (`P = 0.5`, `cm = 0`), 176 `sia` calls | **PASS** | `max clamped Phi = 0.000000`, `0/16` positive states |
| **C2 (Node-relabeling invariance)** | 6 networks (`(1.0, 1.0)` and `(0.5, 0.5)` `x {AND, XOR, MAJ}` at `eps = 0.05`), 96 states reversed `(T,E,A,O) -> (O,A,E,T)` | **FAIL (PyPhi 4.0 defect caught)** | `90/96` states exact (`100%` on `AND`, `XOR`, and `(0.5, 0.5) MAJ`); **`6/96` states on `(1.0, 1.0, MAJ, eps = 0.05)` broke invariance** with `max |Delta clamped Phi| = 0.869202` bits (flipping `{E, A}` and `{T, O}` winners between `0.869202`/`0.389693`/`0.319797` bits and `0.0`) and `177` raw `sia.phi` asymmetries up to `0.959215` bits |
| **C3 (`eps = 0.50` noise collapse)** | 12 networks (4 anchors `x` 3 rules), 2,112 `sia` calls | **PASS** | `max clamped Phi = 0.000000` everywhere |

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

**Summary:** 3 supported (**H1, H4, H6**), 3 refuted (**H2, H3, H5**).

### H1 — Algorithmic Capture & Taxpayer Expulsion Without Appeals: **SUPPORTED**
At `(a = 1.0, r = 0.0, eps = 0.05)`, the Auditor–Engine dyad `{E, A}` uniquely wins **100.0%** of positive-`Phi` states across all three rules, expelling Taxpayer `T` and Appeals Officer `O` to **0.0%** inclusion with `mean clamped Phi_4 = 0.000000` bits:

| Rule | `{E, A}` unique win % | `T` inclusion % | `O` inclusion % | `mean clamped Phi_4` (bits) |
|---|---|---|---|---|
| `AND` | 100.00% | 0.00% | 0.00% | 0.000000 |
| `XOR` | 100.00% | 0.00% | 0.00% | 0.000000 |
| `MAJ` | 100.00% | 0.00% | 0.00% | 0.000000 |

### H2 — Appeals Override Recovery of Taxpayer Inclusion: **REFUTED**
At `(a = 1.0, r = 1.0, eps = 0.05)`, Taxpayer `T` inclusion **does** recover above 50% across all three rules (`AND = 100.00%`, `XOR = 100.00%`, `MAJ = 57.14%`), and `XOR` strictly exceeds `AND` and `MAJ` in unique 4-node `{T, E, A, O}` wins. However, `XOR` achieves **50.00%** unique 4-node wins (below the pre-registered 80% threshold), splitting evenly with the bilateral appeals dyad `{T, O}` (50.00%). Under `MAJ`, the 4-node circuit never forms (`mean Phi_4 = 0.000000` bits), bifurcating into `{T, O}` (57.14%) and `{E, A}` (42.86%):

| Rule | `T` inclusion % | `{T, E, A, O}` unique win % | `mean clamped Phi_4` (bits) | `mean max Phi` (bits) | Unique winners |
|---|---|---|---|---|---|
| `AND` | 100.00% | 0.00% | 0.047140 | 0.208929 | `TO` 50.00% (50.00% ties) |
| `XOR` | 100.00% | 50.00% | 0.436225 | 0.519620 | `TEAO` 50.00%, `TO` 50.00% |
| `MAJ` | 57.14% | 0.00% | 0.000000 | 0.313895 | `TO` 57.14%, `EA` 42.86% |

### H3 — Traditional Baseline & Appeals Triad Without Automation: **REFUTED**
At `(a = 0.0, r = 0.0, eps = 0.05)`, `{T, E}` uniquely wins **100.00%** across all three rules (`A = O = 0.00%`). At `(a = 0.0, r = 1.0, eps = 0.05)`, `AND` and `XOR` both form a **100.00%** unique `{T, E, O}` triad (`A = 0.00%`), **but `MAJ` collapses to 0.00% unique `{T, E, O}` wins**, fracturing symmetrically into the three pairwise dyads `{E, O}` (33.33%), `{T, E}` (33.33%), and `{T, O}` (33.33%).

### H4 — Synergy Ordering & Monotonic Expulsion Along `r = 0`: **SUPPORTED**
- **75-cell main-grid `mean clamped Phi_4` (`eps = 0.05`):** strictly orders `XOR (0.041260) > AND (0.013050) > MAJ (0.000448)` bits.
- **Taxpayer `T` inclusion along `r = 0.0` as `a` sweeps `0.0 -> 0.25 -> 0.50 -> 0.75 -> 1.0`:**
  - `AND`: `100.00% -> 66.67% -> 66.67% -> 33.33% -> 0.00%` (monotonic)
  - `XOR`: `100.00% -> 100.00% -> 100.00% -> 0.00% -> 0.00%` (monotonic sharp cliff between `a = 0.50` and `0.75`)
  - `MAJ`: `100.00% -> 71.43% -> 66.67% -> 42.86% -> 0.00%` (monotonic)

### H5 — Monotonic Noise Decay Across `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`: **REFUTED**
All **12/12** anchor curves collapse to `0.000000` at `eps = 0.50`, and **8/12** decay monotonically across the full range. Four curves fail monotonicity for two distinct physical reasons:
1. **Deterministic state unreachability at `eps = 0.0`** on `(1.0, 1.0)` (`AND`: `0.125 -> 0.241472 -> ... -> 0.0`; `XOR`: `0.500 -> 0.587314 -> ... -> 0.0`; `MAJ`: `0.250 -> 0.362541 -> ... -> 0.0`): at `eps = 0.0`, zero-probability states raise `StateUnreachableError` (`Phi = 0`), depressing the 16-state mean relative to `eps = 0.01` where all 16 states are reachable. For `eps >= 0.01`, all three `(1.0, 1.0)` curves decay monotonically.
2. **Stochastic resonance under `MAJ`** at `(0.0, 1.0)`: `mean max Phi` rises from `0.000000` (`eps = 0.0`) to `0.137861` (`0.01`), `0.144067` (`0.05`), peaking at **`0.147779` bits at `eps = 0.15`**, before falling to `0.110633` (`0.30`) and `0.000000` (`0.50`).

### H6 — Standing PyPhi 4.0 Upstream Audit: **SUPPORTED (8/9 probes reproduced + C2 relabeling bug)**

Full machine-readable reproducers are in `results/pyphi_audit.json`:

| ID | PyPhi 4.0 Location | Reproduced | Evidence from This Study |
|---|---|---|---|
| `PYPHI_TAX_01` | `pyphi/new_big_phi/__init__.py:297-413` | **Yes** | `4,020 / 23,760` sweep `sia()` calls returned negative `sia.phi` (min `-4.153616` bits on `(1, 1, AND, eps=0.01)`, state `(0,1,0,1)`, full 4-node subsystem) |
| `PYPHI_TAX_02` | `pyphi/convert.py:218-391`; `pyphi/tpm.py:478-488` | **Yes** | `sbn2sbs -> sbs2sbn` round-trip float drift (`<= 2.22e-16`) mutated `ExplicitTPM.infer_cm()` on **`60/75`** main-grid networks, injecting **`166`** false edges |
| `PYPHI_TAX_03` | `pyphi/network.py:58-75`; `pyphi/tpm.py:478-488` | **Yes** | Omitting explicit `cm` (`cm=None`) on `(1, 0, XOR, 0.05)` caused a **`13.69x`** slowdown (`0.0126 s -> 0.1720 s`) |
| `PYPHI_TAX_04` | `pyphi/tpm.py:478-488` | No slowdown (edges mutated) | A single `1e-9` perturbation on uncoupled node `T` doubled inferred edges (`4 -> 8`), though 4-node runtime was `0.98x` on this specific decoupled cut |
| `PYPHI_TAX_05` | `pyphi/new_big_phi/__init__.py:519-526` | **Yes** | `maximal_complex()` on zero-`Phi` states returned `NullPhiStructure` lacking `.node_indices` and `.subsystem` on **`16/16`** states (type mismatch with positive `SystemIrreducibilityAnalysis`) |
| `PYPHI_TAX_06` | `pyphi/new_big_phi/__init__.py:578-582` | **Yes** | On the 6 C2 networks (96 states), `maximal_complex()` returned **`74/96`** 1-node singletons and flipped winners under node reversal on **`2/96`** states |
| `PYPHI_TAX_07` | `pyphi/tpm.py:329-347` | **Yes** | `ExplicitTPM(tpm).conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on 2D state-by-node TPMs |
| `PYPHI_TAX_08` | `pyphi/exceptions.py:13-19` | **Yes** | `StateUnreachableError` doubled its error message on pickle round-trip (reproduced both in probe and live across `ProcessPoolExecutor` on `eps = 0.0` corners) |
| `PYPHI_TAX_09` | `pyphi/partition.py:721-745` | **Yes** | `_cut_matrices(4, symmetric=True)` yielded **`32/63`** asymmetric matrices |
| `C2_RELABEL` | `pyphi/new_big_phi/__init__.py:297-413` | **Yes** | Reversing node indices on `(1, 1, MAJ, 0.05)` broke clamped `Phi` invariance on **`6/16`** states (up to `0.869202` bits) and produced `177` raw `sia.phi` asymmetries (up to `0.959215` bits) |

## 4. Reproducibility

```bash
# Fast CI verification (< 20 s)
python -m org_frontier.studies.algorithmic_tax_audit_selection_n4.run --quick

# Full 135-cell exact sweep + controls + PyPhi 4.0 audit (~145 s)
python -m org_frontier.studies.algorithmic_tax_audit_selection_n4.run --full --jobs 2
```
