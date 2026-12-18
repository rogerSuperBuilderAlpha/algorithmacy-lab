# Findings: Algorithmic Emergency 911 Dispatch & AI Voice Triage Triad (n = 4)

- **Study directory:** `org_frontier/studies/algorithmic_emergency_911_dispatch_triage_n4/`
- **Branch:** `study/dec18-911-dispatch-n4`
- **Date:** 2026-12-18
- **Instrument:** Exact IIT 4.0 whole-system `pyphi.new_big_phi.sia()` on pinned PyPhi 4.0 (`b78d0e342`), Python 3.13.5.
- **Scale:** 135 unique 4-node networks, 22,549 exact sweep `sia()` calls (plus 176 `C1` calls and 4,224 `C2` paired calls), runtime `106.84 s` (`--jobs 2`).
- **PyPhi integrity:** All 77 `site-packages/pyphi/**/*.py` files unmodified on disk before and after runs (combined SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).
- **Environment disclosure (`graphillion` stub):** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub whose `setset` raises `RuntimeError`. Whole-system `pyphi.new_big_phi.sia()` does not invoke `graphillion`, so all 22,549 sweep evaluations and all controls ran without hitting the stub.

## 1. Executive Summary

Automating 911 voice and priority triage without a live responder field-override loop expels both the Caller (`C`) and the Human Dispatcher (`D`) from the system's causal core. At full automation and zero field override (`a = 1.0, o = 0.0, eps = 0.05`), the automated AI–Responder loop `{A, R}` uniquely wins the maximal complex in 16/16 states (`100.0%`) across all three rules (`AND`, `XOR`, `MAJ`), with `mean max Φ = 1.671429` bits and `mean Φ_4 = 0.000000` bits.

Restoring a full responder field-override loop (`a = 1.0, o = 1.0, eps = 0.05`) produces a sharp split by aggregation rule — and **refutes H2**:
- Under **`XOR`**, both Caller `C` and Human Dispatcher `D` recover to `100.00%` inclusion, and the full 4-node complex `{C, D, A, R}` uniquely wins `8/8` (`100.00%`) positive-`Φ` states (`mean clamped Φ_4 = 0.654337` bits).
- Under **`AND`** and **`MAJ`**, field override brings the Human Dispatcher `D` back above `50%` (`66.67%` under `AND`, `71.43%` under `MAJ`), **but fails to recover the Caller `C`** (`44.44%` under `AND`, `28.57%` under `MAJ`), with `0.00%` unique 4-node wins (`mean Φ_4 = 0.182093` bits for `AND`, `0.000000` bits for `MAJ`). In both rules, coordination fractures into 2- and 3-node sub-complexes dominated by `{D, A}`, `{C, D}`, `{A, R}`, and `{C, A, R}` / `{D, A, R}`.

## 2. Pre-Registered Hypothesis Verdicts (5 Supported, 1 Refuted)

| Hypothesis | Verdict | Key Empirical Evidence (Exact from `results/summary.json`) |
|---|---|---|
| **H1 (Automation Expulsion)** | **SUPPORTED** | At `(1.0, 0.0, eps = 0.05)`, `{A, R}` uniquely wins `16/16` (`100.0%`) across `AND`, `XOR`, and `MAJ`; `C = D = 0.0%`; `mean Φ_4 = 0.000000` bits. Along `o = 0.0`, `C` and `D` inclusion drops monotonically: `100.0% -> 100.0% -> 100.0% (16/16 ties with AR) -> 0.0% -> 0.0%` across `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`. |
| **H2 (Field-Override Human Recovery)** | **REFUTED** | At `(1.0, 1.0, eps = 0.05)`, `XOR` recovers `C = 100.00%`, `D = 100.00%` (`8` positive states), but `AND` yields `C = 44.44%`, `D = 66.67%` (`9` positive states) and `MAJ` yields `C = 28.57%`, `D = 71.43%` (`14` positive states) — failing the `>= 50%` bar for Caller `C` in both `AND` and `MAJ`. |
| **H3 (Rule-Dependent 4-Node Integration)** | **SUPPORTED** | At `(1.0, 1.0, eps = 0.05)`, `XOR` hits `100.00%` (`8/8`) unique `{C, D, A, R}` wins with `mean Φ_4 = 0.654337` bits (`>= 0.30`), whereas `AND` (`0.00%`, `0/9`, `mean Φ_4 = 0.182093` bits) and `MAJ` (`0.00%`, `0/14`, `mean Φ_4 = 0.000000` bits) stay below `25%`. |
| **H4 (Global Rule Ordering & Manual Triad)** | **SUPPORTED** | Across the 75-cell main grid (`eps = 0.05`), mean clamped `Φ_4` strictly orders `XOR (0.054388) > AND (0.021892) > MAJ (0.003302)` bits. At `(0.0, 1.0, eps = 0.05)`, `A = 0.0%` across all rules and `{C, D, R}` uniquely wins `100.00%` (`8/8`) positive-`Φ` states under `XOR`. |
| **H5 (Monotonic Noise Decay)** | **SUPPORTED** | All `12/12` anchor noise curves decay monotonically across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` with `0` non-monotonic curves, collapsing to `0.000000` bits at `eps = 0.50`. |
| **H6 (PyPhi 4.0 Upstream Audit)** | **SUPPORTED** | `8/10` pre-registered PyPhi 4.0 upstream probes reproduced with exact `file:line` references (`>= 6` threshold). |

## 3. Controls (3/3 Passed)

- **C1 (Decoupled Null):** `176/176` subsystem-state evaluations yielded `max clamped Φ = 0.000000` bits (`max |raw Φ| = 0.000000`). **PASS.**
- **C2 (Node-Relabeling Invariance):** Across `12` anchor networks (`2,112` paired evaluations over `192` states), exact node reversal `(C, D, A, R) -> (R, A, D, C)` had `max |ΔTPM| = 0.0`, `0` clamped `Φ` asymmetries (`max clamped diff = 0.000000` bits), and `0/192` maximal-complex winner flips. Raw unclamped `sia.phi` exhibited `45/2,112` asymmetries up to `0.966000` bits (logged as `PYPHI-911-02`). **PASS.**
- **C3 (High-Noise Collapse at `eps = 0.50`):** Across all `12` anchor networks (`2,112` evaluations), `max clamped Φ = 0.000000` bits. **PASS.**

## 4. Detailed Phase Transitions & Anchor Tables

### 4.1 Automation Sweep Without Field Override (`o = 0.0, eps = 0.05`)

All three rules (`AND`, `XOR`, `MAJ`) are identical along `o = 0.0` because every active node has in-degree 1:

| `a` | `mean max Φ` (bits) | `C` inclusion | `D` inclusion | `A` inclusion | `R` inclusion | Unique Winners / Ties |
|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 1.671429 | 100.0% | 100.0% | 0.0% | 0.0% | `CD: 16` |
| 0.25 | 1.043918 | 100.0% | 100.0% | 0.0% | 0.0% | `CD: 16` |
| 0.50 | 0.563526 | 100.0% | 100.0% | 100.0% | 100.0% | `16` exact ties (`CD` = `AR`) |
| 0.75 | 1.043918 | 0.0% | 0.0% | 100.0% | 100.0% | `AR: 16` |
| 1.00 | 1.671429 | 0.0% | 0.0% | 100.0% | 100.0% | `AR: 16` |

### 4.2 Responder Field-Override Sweep Under Full Automation (`a = 1.0, eps = 0.05`)

| Rule | `o` | Pos. States | `C` (pos) | `D` (pos) | Unique 4-Node (pos) | `mean Φ_4` (bits) | `mean max Φ` (bits) | Unique Winners |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `AND` | 0.00 | 16 | 0.00% | 0.00% | 0.00% | 0.000000 | 1.671429 | `AR: 16` |
| `AND` | 0.25 | 16 | 0.00% | 0.00% | 0.00% | 0.009818 | 0.576830 | `AR: 16` |
| `AND` | 0.50 | 16 | 0.00% | 0.00% | 0.00% | 0.030335 | 0.332616 | `AR: 16` |
| `AND` | 0.75 | 15 | 26.67% | 26.67% | 6.67% | 0.068501 | 0.221238 | `AR: 11, CD: 3, CDAR: 1` |
| `AND` | 1.00 | 9 | 44.44% | 66.67% | 0.00% | 0.182093 | 0.418751 | `CD: 3, AR: 2, DA: 1, DR: 1, CAR: 1, DAR: 1` |
| `XOR` | 0.00 | 16 | 0.00% | 0.00% | 0.00% | 0.000000 | 1.671429 | `AR: 16` |
| `XOR` | 0.25 | 16 | 0.00% | 0.00% | 0.00% | 0.007609 | 0.453401 | `AR: 16` |
| `XOR` | 0.50 | 16 | 81.25% | 81.25% | 6.25% | 0.029132 | 0.149190 | `CDA: 12, AR: 3, CDAR: 1` |
| `XOR` | 0.75 | 16 | 93.75% | 100.00% | 43.75% | 0.191965 | 0.274954 | `CDAR: 7, CDR: 4, CDA: 4, DAR: 1` |
| `XOR` | 1.00 | 8 | 100.00% | 100.00% | 100.00% | 0.654337 | 0.654337 | `CDAR: 8` |
| `MAJ` | 0.00 | 16 | 0.00% | 0.00% | 0.00% | 0.000000 | 1.671429 | `AR: 16` |
| `MAJ` | 0.25 | 16 | 0.00% | 0.00% | 0.00% | 0.000000 | 0.593701 | `AR: 16` |
| `MAJ` | 0.50 | 16 | 0.00% | 0.00% | 0.00% | 0.000000 | 0.388929 | `AR: 16` |
| `MAJ` | 0.75 | 16 | 25.00% | 37.50% | 0.00% | 0.000000 | 0.254346 | `AR: 10, CD: 4, DA: 2` |
| `MAJ` | 1.00 | 14 | 28.57% | 71.43% | 0.00% | 0.000000 | 0.350729 | `DA: 6, CAR: 2, DR: 2, AR: 2, CD: 2` |

### 4.3 Noise Sweeps (`eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`)

All 12 anchor curves decay monotonically to `0.000000` bits at `eps = 0.50`:
- `(0.0, 0.0)` and `(1.0, 0.0)` (all 3 rules): `1.931778 -> 1.671429 -> 1.106198 -> 0.475718 -> 0.000000`
- `(0.0, 1.0) AND`: `0.870388 -> 0.711553 -> 0.417703 -> 0.166145 -> 0.000000`
- `(0.0, 1.0) XOR`: `0.738899 -> 0.688776 -> 0.525094 -> 0.234729 -> 0.000000`
- `(0.0, 1.0) MAJ`: `0.389765 -> 0.366019 -> 0.296888 -> 0.164043 -> 0.000000`
- `(1.0, 1.0) AND`: `0.524049 -> 0.418751 -> 0.227643 -> 0.077691 -> 0.000000`
- `(1.0, 1.0) XOR`: `0.731510 -> 0.654337 -> 0.446330 -> 0.164311 -> 0.000000`
- `(1.0, 1.0) MAJ`: `0.459893 -> 0.350729 -> 0.207800 -> 0.096077 -> 0.000000`

### 4.4 Deterministic Corners (`eps = 0.0`)

At `eps = 0.0`, unreachable states shrink the state space sharply (`8–14` unreachable states per corner):
- `(0.0, 0.0)` all rules: `8` reachable, `CD` wins `8/8` (`2.000000` bits).
- `(1.0, 0.0)` all rules: `8` reachable, `AR` wins `8/8` (`2.000000` bits).
- `(0.0, 1.0)`: `AND` (`4` reachable, `CDR` wins `2/2` positive, `3.000000` bits); `XOR` (`8` reachable, `CDR` wins `8/8`, `1.500000` bits); `MAJ` (`4` reachable, `CDR` wins `4/4`, `0.474329` bits).
- `(1.0, 1.0)`: `AND` (`2` reachable, `1` positive state, `DAR` wins `3.000000` bits vs `Φ_4 = 2.000000` bits); `XOR` (`4` reachable, `4` positive states, `Φ_4 = 1.500000` bits tied with sub-complexes at `1.500000` bits); `MAJ` (`2` reachable, `0` positive states, `0.000000` bits).

## 5. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Eight of ten pre-registered PyPhi 4.0 upstream defects reproduced cleanly on pinned PyPhi `b78d0e342`:

| ID | Status | Location | Observed Evidence |
|---|---|---|---|
| `PYPHI-911-01` | **Reproduced** | `pyphi/new_big_phi/__init__.py:297-413` | `2,227 / 22,549` sweep `sia()` calls returned negative raw `sia.phi`, down to `-4.118731` bits on `(1.0, 1.0, AND, eps=0.01)`, state `(0,1,1,1)`, subsystem `CDAR`. |
| `PYPHI-911-02` | **Reproduced** | `pyphi/new_big_phi/__init__.py:297-413` | `45 / 2,112` C2 node-reversal pairs showed raw `sia.phi` asymmetry up to `0.966000` bits (`AND (1.0, 1.0)`, state `(0,1,1,0)`, `CDAR`: `0.0` vs `-0.966000` bits) under `max |ΔTPM| = 0.0`. Clamped `Φ` had `0` asymmetries. |
| `PYPHI-911-03` | **Reproduced** | `pyphi/convert.py:278-391`; `pyphi/convert.py:218-275`; `pyphi/tpm.py:478-488` | `sbn2sbs -> sbs2sbn` round-trip drift (`2.220446e-16`) mutated `ExplicitTPM.infer_cm()` on `72 / 75` main-grid networks, injecting `377` false causal edges. |
| `PYPHI-911-04` | **Reproduced** | `pyphi/network.py:58-75` | `Network(tpm, cm=None)` defaulted to a dense `16`-edge CM instead of the sparse `2`-edge CM on `(1.0, 0.0, XOR, 0.05)`, causing an `8.76×` slowdown (`0.022545 s -> 0.197603 s`). |
| `PYPHI-911-05` | **Reproduced** | `pyphi/tpm.py:478-488` | A single `1e-9` perturbation on `(1.0, 0.0, XOR, 0.05)` caused `ExplicitTPM.infer_cm()` to emit a ghost edge (`2 -> 3` edges; no slowdown at 3 edges: `0.011936 s` vs `0.022545 s`). |
| `PYPHI-911-06` | **Reproduced** | `pyphi/new_big_phi/__init__.py:519-526` | `NullPhiStructure` returned by `maximal_complex()` raised `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'` on `16 / 16` decoupled states. |
| `PYPHI-911-07` | Not reproduced | `pyphi/tpm.py:329-347` | `ExplicitTPM(tpm).conditionally_independent()` did not raise `ValueError` on the `(2, 2, 2, 2, 4)` state-by-node TPM tested here. |
| `PYPHI-911-08` | **Reproduced** | `pyphi/exceptions.py:13-19` | `StateUnreachableError` doubled its error message on pickle round-trip (`58 -> 104` chars), both in direct pickle tests and across `24` live `eps = 0.0` unreachable-state exceptions. |
| `PYPHI-911-09` | **Reproduced** | `pyphi/partition.py:721-745` | `pyphi.partition._cut_matrices(4, symmetric=True)` returned `32 / 63` asymmetric matrices. |
| `PYPHI-911-10` | Not reproduced | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` produced `0 / 48` 1-node singletons and `0 / 48` relabeling flips on the three `(1.0, 1.0, eps = 0.05)` anchor networks. |

## 6. Reproducibility

```bash
python org_frontier/studies/algorithmic_emergency_911_dispatch_triage_n4/run.py --quick
python org_frontier/studies/algorithmic_emergency_911_dispatch_triage_n4/run.py --jobs 2
python ci/reproduce.py emergency-911-dispatch-n4-quick
```
