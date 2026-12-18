# Findings: Delayed Feedback & 1-Step Audit Memory Buffer (n = 4)

**Study:** `org_frontier/studies/delayed_feedback_audit_memory_n4/`  
**Branch:** `study/dec18-delayed-feedback-memory-n4`  
**Date:** 2026-12-18  
**Environment:** `/workspace/obgs-venv/bin/python` (PyPhi 4.0 pinned `b78d0e342`; `--jobs 2`).  
**Environment disclosure:** An unused `graphillion` stub is present in the environment at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`. All 77 `site-packages/pyphi/**/*.py` files were verified unmodified before and after execution (combined SHA-256: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).

---

## 1. Executive Summary

We tested whether routing feedback in a human–algorithm coordination loop `(H, A, O)` through a **1-step lagged audit log / memory buffer `L`** expands the IIT 4.0 winning complex to 4 nodes `{H, A, O, L}` or fractures it into smaller sub-complexes.

Across **105 unique 4-node networks** and **19,888 exact `pyphi.new_big_phi.sia()` calls** (runtime: **99.88 s**; `--quick --jobs 2`: **12.11 s**), all **3/3 controls passed** (`C1`, `C2`, `C3`), **4 hypotheses were supported** (`H2`, `H3`, `H4`, `H6`), and **2 hypotheses were refuted** (`H1`, `H5`):

1. **Pure 1-step delayed feedback expands integration to 4 nodes under `XOR`, but fractures under `AND` and `MAJ` (H2 supported):** At `(f = 1.0, s = 0.0, eps = 0.05)`, `XOR` expands the winning complex to the full 4-node `{H, A, O, L}` on **100% (8/8)** of positive-`Phi` states (`mean clamped Phi_4 = 0.436225` bits; `H = A = O = L = 100.0%` inclusion). By contrast, `AND` wins 4-node `{H, A, O, L}` on **0.0% (0/14)** of states (`mean clamped Phi_4 = 0.124833` bits), fracturing into `{H, A}` (8/14 = 57.1%), `{A, O, L}` (2/14), `{H, O, L}` (2/14), and 2 ties; `MAJ` achieves **0.0% (0/12)** 4-node wins (`mean clamped Phi_4 = 0.000000` bits), splitting evenly across `{H, A}`, `{A, O, L}`, and `{H, O, L}` (4/12 each).
2. **Buffer self-inertia collapses 4-node integration immediately:** Even under `XOR` at `f = 1.0`, raising audit buffer inertia from `s = 0.0` (fresh 1-step delay line) to `s = 0.50` (sticky 50/50 buffer) drops unique 4-node `{H, A, O, L}` wins from **8/8 (100%) to 0/16 (0%)**, reduces `mean clamped Phi_4` from `0.436225` to `0.068887` bits, and snaps the winning complex completely into the 2-node `{H, A}` dyad (16/16; `O = L = 0.0%`). At `s = 1.0` (frozen archive), `{H, A}` uniquely wins **100%** of positive-`Phi` states across all three rules (`H3` supported).
3. **Surprise discovery — the "passive witness" effect of a read-only audit log (H1 refuted):** At `(f = 0.0, s = 0.0, eps = 0.05)`, `L` is a pure sink (`mean clamped Phi_4 = 0.000000` bits, `L = 0.0%` inclusion across all rules), **yet `{H, A, O}` did not win 100% of states**. Under `XOR`, `{H, A}` uniquely won **16/16 (100%)** (`1.402154` bits vs `1.377551` bits for `{H, A, O}`). Why? Because in IIT 4.0, evaluating the cause repertoire of `{H, A}` conditions on background nodes `{O(t), L(t)}`. When `L(t)` faithfully copies `O(t-1)` (`s = 0.0`), fixing `L(t)` reveals `O(t-1)` with probability `0.95`, sharpening `cause_tpm({H, A})` enough for `{H, A}` to beat `{H, A, O}`. Severing `O -> L` (`s = 1.0`) removes this retrospective witness, dropping `Phi({H, A})` to `0.000000` bits and restoring `{H, A, O}` to **8/8 (100%)** unique wins.
4. **Deterministic unreachability causes a `0.0 -> 0.01` noise jump (H5 refuted):** All **12/12** `mean clamped Phi_4` noise curves decay monotonically to `0.0`, and all **12/12** `mean winning Phi` curves decay monotonically from `eps = 0.01` to `0.50`. However, **9/12** `mean winning Phi` curves jump upward between `eps = 0.0` and `eps = 0.01` because at `eps = 0.0` (deterministic), PyPhi raises `StateUnreachableError` **1,168 times**, forcing unreachable states to score `0.0` until small noise (`eps = 0.01`) makes all 16 states reachable.
5. **PyPhi 4.0 upstream software-engineering audit (H6 supported):** **8/10** pre-registered PyPhi 4.0 defects reproduced with exact `file:line` locations, including **1,398/18,480** negative raw `sia.phi` calls (min `-2.002515` bits), **40/704** C2 raw relabeling asymmetries (max `0.760672` bits; `0/704` clamped), **1,168/1,168** live `StateUnreachableError` pickle-doubling events, `ExplicitTPM(tpm).conditionally_independent()` crashing with `ValueError` on 2D state-by-node TPMs, `maximal_complex()` returning 24/48 singletons, 6/48 `NullPhiStructure` (`AttributeError` on `.node_indices`), and 4/48 relabeling flips, `1e-9` ghost-edge sensitivity (+2 false edges), and `_cut_matrices(4, symmetric=True)` returning 32/63 asymmetric matrices.

---

## 2. Scale & Control Results

- **Unique 4-node networks:** `105` (`45` main-grid cells at `eps = 0.05` + `60` additional noise-sweep cells across 4 corners x 3 rules x 5 additional `eps` values).
- **Exact `sia()` calls:** `19,888` (`18,480` sweep calls + `1,408` C2 paired relabeling calls).
- **Runtime:** `99.88 s` full (`--jobs 2`); `12.11 s` quick (`--quick --jobs 2`, 15 networks, 2,992 `sia()` calls).

| Control | Status | Exact Measurement |
|---|---|---|
| **C1** (Null & sink bounds) | **PASS** | `max clamped Phi = 0.000000` across all 12 `eps = 0.50` networks (2,112 `sia()` calls); `max mean Phi_4 = 0.000000` across all 9 `f = 0.0, eps = 0.05` networks. |
| **C2** (Node-relabeling invariance) | **PASS** (clamped) | 704 paired `(H,A,O,L) <-> (L,O,A,H)` checks: **0/704** clamped asymmetries (`max |ΔΦ_clamped| = 0.000000`); **40/704** raw asymmetries (`max |ΔΦ_raw| = 0.760672` bits, logged under `PYPHI-02`). |
| **C3** (TPM integrity & PyPhi SHA-256) | **PASS** | 105/105 TPMs valid `(16, 4)` in `[0, 1]`; 77/77 `site-packages/pyphi/**/*.py` files unchanged (SHA-256 `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`). |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Verdict | Exact Quantitative Summary |
|---|---|---|
| **H1** | **REFUTED** | At `(f=0.0, s=0.0, eps=0.05)`, `mean Phi_4 = 0.0` and `L = 0.0%` across all 3 rules, **but** `{H,A,O}` unique-win share was `0.0%` (`0/16`, `HA: 16`) under `XOR`, `14.29%` (`2/14`, `HA: 4, AO: 3, HO: 3, HAO: 2`) under `AND`, and `0.0%` (`0/12`, `AO: 4, HO: 4, HA: 4`) under `MAJ`. Driven by IIT 4.0's retrospective background conditioning through the passive witness `O -> L`. |
| **H2** | **SUPPORTED** | At `(f=1.0, s=0.0, eps=0.05)`, `XOR` achieved **100.0% (8/8)** unique 4-node `{H,A,O,L}` wins (`mean Phi_4 = 0.436225` bits), strictly above `AND` (**0.0%**, `0/14`, `mean Phi_4 = 0.124833` bits, `HA: 8, AOL: 2, HOL: 2`) and `MAJ` (**0.0%**, `0/12`, `mean Phi_4 = 0.000000` bits, `HA: 4, AOL: 4, HOL: 4`). |
| **H3** | **SUPPORTED** | At `(f=1.0, s=1.0, eps=0.05)`, `mean Phi_4 = 0.000000` bits, `O = L = 0.0%` inclusion, and `{H,A}` uniquely won **100%** of positive-`Phi` states across `AND` (`8/8`), `XOR` (`16/16`), and `MAJ` (`4/4`). |
| **H4** | **SUPPORTED** | Main-grid (15 `(f, s)` cells at `eps = 0.05`) `mean clamped Phi_4` strictly ordered **`XOR (0.070781) > AND (0.025397) > MAJ (0.000000)`** bits. Mean `L`-inclusion at `s = 0.0` (`XOR 25.00%`, `MAJ 21.90%`, `AND 19.24%`) strictly exceeded `s = 1.0` (`0.00%` for all 3 rules). |
| **H5** | **REFUTED** | **12/12** `mean clamped Phi_4` curves decayed monotonically to `0.0`, but only **3/12** `mean winning Phi` curves were monotonic from `eps = 0.0` to `0.50`. All 9 violations occurred solely on `eps = 0.0 -> 0.01` due to `1,168` `StateUnreachableError` exceptions at `eps = 0.0` (12/12 curves decayed monotonically on `eps in [0.01, 0.50]`). |
| **H6** | **SUPPORTED** | **8/10** PyPhi 4.0 upstream defects reproduced with verified `file:line` references; 0/77 `site-packages/pyphi` files modified. |

---

## 4. Main-Grid Phase Transitions (`eps = 0.05`)

### `XOR` Rule (15 cells)
| `f` | `s` | `mean Phi_4` (bits) | `mean win Phi` (bits) | Pos States | `H`% | `A`% | `O`% | `L`% | Unique Winners |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.00 | 0.00 | 0.000000 | 1.402154 | 16/16 | 100.0 | 100.0 | 0.0 | 0.0 | `HA:16` |
| 0.00 | 0.50 | 0.000000 | 0.930875 | 16/16 | 100.0 | 100.0 | 50.0 | 0.0 | `HAO:8, HA:8` |
| 0.00 | 1.00 | 0.000000 | 0.688776 | 8/16 | 100.0 | 100.0 | 100.0 | 0.0 | `HAO:8` |
| 0.25 | 0.00 | 0.050875 | 0.692350 | 16/16 | 100.0 | 100.0 | 0.0 | 0.0 | `HA:16` |
| 0.25 | 0.50 | 0.050875 | 0.463572 | 16/16 | 100.0 | 100.0 | 25.0 | 0.0 | `HA:12, HAO:4` |
| 0.25 | 1.00 | 0.000000 | 0.439564 | 16/16 | 100.0 | 100.0 | 50.0 | 0.0 | `HAO:8, HA:8` |
| 0.50 | 0.00 | 0.138188 | 0.242650 | 16/16 | 75.0 | 75.0 | 50.0 | 0.0 | `HA:8` (8 ties) |
| 0.50 | 0.50 | 0.058192 | 0.286425 | 16/16 | 75.0 | 75.0 | 75.0 | 0.0 | `HAO:4, HA:4` (8 ties) |
| 0.50 | 1.00 | 0.000000 | 0.242650 | 16/16 | 75.0 | 75.0 | 50.0 | 0.0 | `HA:8` (8 ties) |
| 0.75 | 0.00 | 0.189995 | 0.258332 | 16/16 | 100.0 | 100.0 | 25.0 | 25.0 | `HA:12, HAOL:4` |
| 0.75 | 0.50 | 0.068477 | 0.391896 | 16/16 | 100.0 | 100.0 | 0.0 | 0.0 | `HA:16` |
| 0.75 | 1.00 | 0.000000 | 0.692350 | 16/16 | 100.0 | 100.0 | 0.0 | 0.0 | `HA:16` |
| **1.00** | **0.00** | **0.436225** | **0.436225** | **8/16** | **100.0** | **100.0** | **100.0** | **100.0** | **`HAOL:8`** |
| 1.00 | 0.50 | 0.068887 | 0.484199 | 16/16 | 100.0 | 100.0 | 0.0 | 0.0 | `HA:16` |
| 1.00 | 1.00 | 0.000000 | 1.402154 | 16/16 | 100.0 | 100.0 | 0.0 | 0.0 | `HA:16` |

### Key Takeaways Across `AND` and `MAJ`
- **`AND`:** Reaches its maximum `mean Phi_4 = 0.124833` bits at `(f = 1.0, s = 0.0)`, but 4-node `{H, A, O, L}` **never** uniquely wins a single state anywhere on the 15-cell grid. Instead, `L` enters the winning complex only through 3-node sub-triads `{A, O, L}` and `{H, O, L}` at `f >= 0.75, s <= 0.50` (peak `L`-inclusion `53.3%` at `f = 0.75, s = 0.0`, `42.9%` at `f = 1.0, s = 0.0`).
- **`MAJ`:** `mean clamped Phi_4 = 0.000000` bits across **all 15 cells** of the main grid. Like `AND`, `L` enters the winning complex at `f >= 0.75, s <= 0.50` solely via fractured 3-node sub-triads `{A, O, L}` and `{H, O, L}` (peak `L`-inclusion `66.7%` at `f = 1.0, s = 0.0`, where `HA`, `AOL`, and `HOL` each win 4/12 states).

---

## 5. PyPhi 4.0 Upstream Software-Engineering Audit (`results/pyphi_audit.json`)

| Probe ID | Location (`site-packages/pyphi/`) | Reproduced? | Empirical Observation |
|---|---|---|---|
| `PYPHI-01` | `new_big_phi/__init__.py:297-413` | **YES** | **1,398 / 18,480** sweep `sia()` calls returned negative raw `sia.phi` (minimum `-2.002515` bits). |
| `PYPHI-02` | `new_big_phi/__init__.py:297-413` | **YES** | **40 / 704** C2 paired relabelings `(H,A,O,L) <-> (L,O,A,H)` had raw `sia.phi` asymmetry up to `0.760672` bits (`0/704` clamped asymmetries). |
| `PYPHI-03` | `tpm.py:478` | No | `0 / 45` main-grid networks mutated by `ExplicitTPM(tpm).infer_cm()` (exact minimal structural `cm` matched `infer_cm()`). |
| `PYPHI-04` | `network.py:58-75` | No | `Network(tpm, cm=None)` runtime ratio `0.971x` (`3.2588 s` vs `3.3547 s`), `0` clamped drift on 3 probed corners. |
| `PYPHI-05` | `tpm.py:478` | **YES** | Adding `1e-9` to a single TPM entry caused `ExplicitTPM.infer_cm()` to hallucinate **+2 false edges**. |
| `PYPHI-06` | `new_big_phi/__init__.py:578` | **YES** | `maximal_complex()` across 48 probed states returned **24/48** 1-node singletons, **6/48** `NullPhiStructure`, and **4/48** node-relabeling winner flips. |
| `PYPHI-07` | `new_big_phi/__init__.py:519` | **YES** | `NullPhiStructure` lacks `.node_indices` and raises `AttributeError` on access (6 live occurrences from `maximal_complex()`). |
| `PYPHI-08` | `tpm.py:329` | **YES** | `ExplicitTPM(tpm).conditionally_independent()` crashed with `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D state-by-node TPM. |
| `PYPHI-09` | `exceptions.py:13` | **YES** | `StateUnreachableError` fired **1,168 times** live at `eps = 0.0`; **1,168/1,168** pickle round-trips doubled the error message (`58 -> 104` chars on direct probe). |
| `PYPHI-10` | `partition.py:721` | **YES** | `_cut_matrices(4, symmetric=True)` returned **32 / 63** asymmetric matrices. |

---

## 6. Reproducibility

```bash
# Fast CI check (< 25 s)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.delayed_feedback_audit_memory_n4.study --quick --jobs 2

# Full study (~100 s, writes results/summary.json and results/pyphi_audit.json)
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.delayed_feedback_audit_memory_n4.study --jobs 2
```
