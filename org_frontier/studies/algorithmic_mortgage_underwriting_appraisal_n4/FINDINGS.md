# Findings: Automated Mortgage Underwriting & AVM Valuation Triad (n = 4)

**Study ID:** `algorithmic_mortgage_underwriting_appraisal_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-mortgage-avm-n4` (off `contrib`)  
**Pre-registration:** `hypotheses.md` (Commit 1: `fc2ed64406c620b56785b9d6205ee738692c9083`)

---

## 1. Environment, Instrument & Integrity Verification

- **Python / PyPhi:** `/workspace/obgs-venv/bin/python`, pinned PyPhi `1.2.1.dev1470+gb78d0e342` (exact `pyphi.new_big_phi.sia()`).
- **Disk integrity (77 PyPhi `.py` files):** Pre-run and post-run combined SHA-256 across all 77 files in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/**/*.py` is identical: `54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471` (zero modifications on disk).
- **Graphillion stub disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal local stub raising `RuntimeError` if `setset` is invoked. Whole-system `pyphi.new_big_phi.sia()` does not call `graphillion`; the stub was never executed during this study.
- **Scale & runtime:** `100` unique sweep cells (`75` main grid + `16` extra noise-sweep cells + `9` deterministic `eps = 0.0` corners) yielding `16,739` sweep `sia` calls + `4,928` control `sia` calls = **`21,667` exact `sia` calls** in `140.53 s` (`--jobs 2`).

---

## 2. Summary of Pre-Registered Verdicts (H1–H6)

| Hypothesis | Verdict | Exact Evidence |
|---|---|---|
| **H1** (AVM/AUS lock-in at `(1.0, 0.0)`) | **SUPPORTED** | `{A, G}` uniquely wins `16/16` (`100.0%`) across `AND`, `XOR`, `MAJ`; `B = 0.0%`, `L = 0.0%`, `mean Φ_4 = 0.0` bits. |
| **H2** (Manual exception recovery at `(1.0, 1.0)`) | **REFUTED** | `XOR` recovers `B = 100.0%`, `L = 100.0%`; `MAJ` recovers `B = 70.0%`, `L = 70.0%`; **`AND` fails** with `B = 33.33%` (`< 50%`), `L = 66.67%` (only `1/16` states positive, producing a tie). |
| **H3** (`a = 0.0` baseline & `(1.0, 1.0)` rule split) | **SUPPORTED** | (a) `{B, L}` uniquely wins `16/16` across all `15/15` `a = 0.0` cells (`A = G = 0.0%`). (b) At `(1.0, 1.0)`, `XOR` achieves `100.0%` unique 4-node wins (`mean Φ_4 = 0.625054` bits) vs `AND` (`0.0%`, `0.094279` bits) and `MAJ` (`10.0%`, `0.039702` bits). |
| **H4** (Rule ordering & monotonic expulsion along `m = 0.0`) | **SUPPORTED** | (a) Main-grid mean clamped `Φ_4` strictly orders `XOR (0.066445) > AND (0.018037) > MAJ (0.005241)` bits. (b) Along `m = 0.0`, `L` inclusion falls monotonically `100.0% -> 100.0% -> 0.0% -> 0.0% -> 0.0%` across all 3 rules. |
| **H5** (Noise decay & `eps = 0.0` corners) | **SUPPORTED** | All 4 noise curves decay strictly monotonically to `0.0` at `eps = 0.50`; `eps = 0.0` preserves `{B, L}` at `(0, 0)` (`16/16` reachable) and `{A, G}` at `(1, 0)` (`8/8` reachable) in all 3 rules. |
| **H6** (PyPhi 4.0 upstream audit) | **SUPPORTED** | `8/8` targeted PyPhi 4.0 probes reproduced (+ sign-flipping relabeling asymmetry caught by C2), logged with `file:line` locations in `results/pyphi_audit.json`; PyPhi SHA-256 unchanged. |

---

## 3. Core Empirical Results

### 3.1 Phase Transition Along Automation Weight `a` (`m = 0.0`, `eps = 0.05`)

With zero manual underwriting exception authority (`m = 0.0`), human origination `{B, L}` holds `100.0%` (`16/16`) at `a = 0.0` and `a = 0.25`, then undergoes a sharp phase transition at `a = 0.50`: from `a = 0.50` through `a = 1.0`, the automated-GSE dyad `{A, G}` uniquely wins `16/16` (`100.0%`) across all three rules (`AND`, `XOR`, `MAJ`), driving both Homebuyer `B` and Loan Officer `L` to `0.0%` inclusion and `mean Φ_4 = 0.0` bits.

### 3.2 Manual Underwriting Exception Recovery at `(a = 1.0, m = 1.0, eps = 0.05)`

| Rule | Positive States | Unique 4-Node `{B,L,A,G}` | `B` Inclusion | `L` Inclusion | `A` Inclusion | `G` Inclusion | Mean Clamped `Φ_4` (bits) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `XOR` | `8/16` | `100.0%` (`8/8`) | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `0.625054` |
| `AND` | `1/16` | `0.0%` (`0/1`, 1 tie) | `33.33%` | `66.67%` | `66.67%` | `33.33%` | `0.094279` |
| `MAJ` | `10/16` | `10.0%` (`1/10`) | `70.0%` | `70.0%` | `60.0%` | `40.0%` | `0.039702` |

Under full automation, adding full manual exception authority does **not** guarantee unified 4-party coordination:
- Under `XOR` (sensitive, non-redundant feedback), every positive state forms a unique 4-node complex `{B, L, A, G}` (`0.625054` bits; `1.500000` bits at deterministic `eps = 0.0`).
- Under `AND` (strict conjunctive gating), `15/16` states collapse to zero `Φ`; only the all-1s state is positive, and it splits into a multi-way tie that leaves Homebuyer `B` at `33.33%`, refuting H2.
- Under `MAJ` (redundant 3-input majority voting), human parties recover to `70.0%`, yet coordination fragments into competing dyads and triads (`BL: 4`, `AG: 3`, `BLA: 2`, `BLAG: 1`), yielding only `10.0%` unique 4-node integration (`0.039702` bits).

### 3.3 Noise Sweep (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`)

| Anchor | `eps = 0.01` | `eps = 0.05` | `eps = 0.15` | `eps = 0.30` | `eps = 0.50` |
|---|---:|---:|---:|---:|---:|
| `XOR (1.0, 1.0) Φ_4` | `0.724343` | `0.625054` | `0.402296` | `0.150712` | `0.000000` |
| `AND (1.0, 1.0) Φ_4` | `0.118333` | `0.094279` | `0.049952` | `0.014569` | `0.000000` |
| `MAJ (1.0, 1.0) Φ_4` | `0.049253` | `0.039702` | `0.021701` | `0.006675` | `0.000000` |
| `XOR (1.0, 0.0) Φ_{AG}` | `1.931778` | `1.671429` | `1.106198` | `0.475718` | `0.000000` |

---

## 4. Controls (C1–C3)

- **C1 (Decoupled / Null Control): PASS** — `176` `sia` calls, `16/16` zero states, `mean Φ_4 = 0.0`, `max raw Φ = 0.0`.
- **C2 (Node-Relabeling Invariance Control): PARTIAL / CAUGHT PYPHI 4.0 BUG** — Across `192` reversed state pairs (`4,224` `sia` calls), 4-node clamped `Φ_4` matched on `192/192` states (`max |ΔΦ_4| = 2.22e-16`). However, raw `sia.phi` differed on `31/192` states (up to `1.377277` bits), and **`2/192` states on `MAJ (1.0, 1.0)` flipped winning complexes under pure node relabeling**:
  - State `(1, 0, 1, 0)` (reversed `(0, 1, 0, 1)`): subsystem `{A, G}` jumps from `-0.023924` bits to `+0.436268` bits (`|ΔΦ| = 0.460192` bits), overturning invariant 4-node `{B, L, A, G}` (`0.317614` bits).
  - Dual state `(0, 1, 0, 1)` (reversed `(1, 0, 1, 0)`): `{A, G}` flips symmetrically from `+0.436268` bits to `-0.023924` bits.
- **C3 (`eps = 0.50` Noise Collapse Control): PASS** — `528` `sia` calls across `AND`, `XOR`, `MAJ`; `16/16` zero states and `mean Φ_4 = 0.0` in all three rules.

---

## 5. Standing PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

All `8/8` targeted probes reproduced (plus the C2 sign-flipping subsystem relabeling defect):

1. **`PYPHI-MORT-01` (`pyphi/new_big_phi/__init__.py:297`):** `2,270` main-grid `sia()` calls returned negative `phi` (min `-1.541562` bits), with `31` raw relabeling asymmetries in C2 up to `1.377277` bits.
2. **`PYPHI-MORT-02` (`pyphi/tpm.py:478` / `pyphi/convert.py:278`):** `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutated `75/75` main-grid networks in `ExplicitTPM.infer_cm()`, injecting `399` false edges.
3. **`PYPHI-MORT-03` (`pyphi/network.py:58`):** Passing `cm=None` on sparse `(1.0, 0.0, XOR)` expanded `4` edges to `16`, causing a `20.99x` slowdown (`0.0098 s -> 0.2060 s`); a single `1e-9` perturbation triggered `7` inferred edges and a `22.06x` slowdown (`0.2166 s`).
4. **`PYPHI-MORT-04` (`pyphi/new_big_phi/__init__.py:578`):** `maximal_complex()` returned `NullPhiStructure` missing `.node_indices` on `16/16` zero-`Φ` states.
5. **`PYPHI-MORT-05` (`pyphi/new_big_phi/__init__.py:578`):** Across `96` tested states, `maximal_complex()` returned `19` 1-node singletons and flipped winning node sets under pure relabeling on `5/96` states.
6. **`PYPHI-MORT-06` (`pyphi/tpm.py:329`):** `ExplicitTPM(tpm).conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on standard 2D state-by-node TPMs accepted by `pyphi.Network()`.
7. **`PYPHI-MORT-07` (`pyphi/exceptions.py:13`):** Unpickling `StateUnreachableError((0, 0, 0, 0))` doubled the error template string.
8. **`PYPHI-MORT-08` (`pyphi/partition.py:721`):** `pyphi.partition._cut_matrices(4, symmetric=True)` yielded `32/63` asymmetric matrices.
9. **`PYPHI-MORT-09` (C2 finding, `pyphi/new_big_phi/__init__.py:297`):** Sign-flipping relabeling non-invariance on `MAJ (1.0, 1.0)` subsystem `{A, G}` (`-0.023924 <-> +0.436268` bits, `|ΔΦ| = 0.460192` bits) that flips the winning maximal complex between `{B, L, A, G}` and `{A, G}`.

---

## 6. Reproducibility

```bash
# Full run (~140 s with --jobs 2)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_mortgage_underwriting_appraisal_n4.study --jobs 2

# Quick CI check (~10 s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_mortgage_underwriting_appraisal_n4.study --quick
```
