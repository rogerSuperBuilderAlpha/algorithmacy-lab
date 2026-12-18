# Findings: Algorithmic Maritime Port Customs Targeting & Physical Inspection Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_maritime_port_customs_inspection_n4/`  
**Branch:** `study/dec18-port-customs-n4`  
**Date:** 2026-12-18  
**Pre-registration commit:** `286d31a9bebbc70d9ae1ed25678967cd65b91bc0` (`hypotheses.md` pushed before any PyPhi execution)  
**Reproducibility key:** `port-customs-inspection-n4-quick` (`python ci/reproduce.py port-customs-inspection-n4-quick`)

---

## 1. Executive Summary

We modeled a four-actor maritime port customs clearance and physical inspection system—Shipper/Broker (`B`), Customs Officer (`O`), Risk-Targeting Scanner AI (`A`), and Port Authority (`P`)—across **135 unique 4-node networks** (**22,972 exact `pyphi.new_big_phi.sia()` calls**, runtime **84.56 s** with `--jobs 2`).

- **Controls:** All three controls passed: **C1** decoupled null (176/176 calls `Phi_clamped = 0.000000`), **C2** node-relabeling invariance (exact TPM isomorphism `max |ΔTPM| = 0.0`, `0/2,112` clamped `Phi` asymmetries, while exposing `55/2,112` raw negative-`Phi` asymmetries up to `1.287972` bits), and **C3** maximum-noise collapse at `eps = 0.50` (12/12 networks, 2,112/2,112 calls `Phi_clamped = 0.000000`).
- **Hypothesis verdicts (3 supported, 3 refuted):**
  - **H1 — SUPPORTED:** Full targeting automation with zero inspection discretion `(a = 1.0, d = 0.0, eps = 0.05)` locks the system into the automated scanner–gate dyad `{A, P}` in **16/16 (100.0%)** states across `AND`, `XOR`, and `MAJ` (`mean max Phi = 1.671429` bits, `mean Phi_4 = 0.000000` bits), expelling both `B` and `O` to **0.00%**. Along `d = 0.0`, expulsion is already complete at `a = 0.75`.
  - **H2 — REFUTED:** Restoring full physical inspection discretion at `(a = 1.0, d = 1.0, eps = 0.05)` restores the 3-input Customs Officer `O` above 50% across all rules (`XOR = 100.00%`, `MAJ = 71.43%`, `AND = 60.00%`), but the 2-input Shipper/Broker `B` only recovers under `XOR` (`100.00%`) and remains **below 50%** under both `AND` (`45.00%`) and `MAJ` (`42.86%`), mirroring Scanner AI `A` (`45.00%` / `42.86%`) while the two 3-input hubs `O` and `P` dominate.
  - **H3 — REFUTED:** At `(a = 1.0, d = 1.0, eps = 0.05)`, `XOR` achieves **100.00%** unique 4-node `{B, O, A, P}` wins over its positive-`Phi` states (`4/4`) vs `0.00%` (`0/10`) for `AND` and `14.29%` (`2/14`) for `MAJ`. However, because `B` and `A` compute identical `XOR(O, P)` parities, only 4/16 states have positive `Phi` under `XOR`, making its all-state `mean Phi_4` (**`0.115397` bits**) lower than both `MAJ` (**`0.119579` bits**) and `AND` (**`0.182093` bits**).
  - **H4 — REFUTED:** Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders **`XOR (0.024985) > AND (0.021819) > MAJ (0.014621)` bits**. However, at the manual-plus-discretion corner `(0.0, 1.0, XOR, eps = 0.05)`, the 3-node triad `{B, O, P}` wins **8/16** states (100.0% of its 8 positive-`Phi` even-parity states, with `A = 0.00%`), missing the pre-registered `16/16` all-states bar.
  - **H5 — SUPPORTED:** All **12/12** anchor noise curves decay monotonically over `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` to `0.000000` bits at `eps = 0.50`.
  - **H6 — SUPPORTED:** **10/10** targeted PyPhi 4.0 upstream probes reproduced on unmodified pinned PyPhi `b78d0e342` (logged in `results/pyphi_audit.json` with exact `file:line` references).

---

## 2. Environment Integrity & Disclosed Stub

- **Python & PyPhi:** `/workspace/obgs-venv/bin/python` (Python 3.13), pinned PyPhi `1.2.1.dev1470+gb78d0e342` (`b78d0e342`), `--jobs 2`.
- **On-disk integrity:** Combined SHA-256 over all **77** `site-packages/pyphi/**/*.py` files before and after the run was identical: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` (`0/77` files modified).
- **Disclosed unused stub:** The box environment contains a 401-byte `site-packages/graphillion.py` stub (`setset` raises `RuntimeError` if called) because `graphillion` could not be compiled on this Linux box. Whole-system `pyphi.new_big_phi.sia()` never invokes `graphillion`; all 22,972 exact `sia()` calls and all control/audit probes executed without touching the stub.

---

## 3. Core Empirical Results

### 3.1 Key Anchor Corners (`eps = 0.05`)

| Corner `(a, d)` | Rule | Pos-`Phi` States | `mean Phi_4` (bits) | `mean max Phi` (bits) | Unique 4-Node Wins | `B` Inc (%) | `O` Inc (%) | `A` Inc (%) | `P` Inc (%) | Dominant Winner(s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `(0.0, 0.0)` | `AND` | 16/16 | `0.000000` | `1.671429` | 0 | `100.00` | `100.00` | `0.00` | `0.00` | `BO` (16) |
| `(0.0, 0.0)` | `XOR` | 16/16 | `0.000000` | `1.671429` | 0 | `100.00` | `100.00` | `0.00` | `0.00` | `BO` (16) |
| `(0.0, 0.0)` | `MAJ` | 16/16 | `0.000000` | `1.671429` | 0 | `100.00` | `100.00` | `0.00` | `0.00` | `BO` (16) |
| `(1.0, 0.0)` | `AND` | 16/16 | `0.000000` | `1.671429` | 0 | `0.00` | `0.00` | `100.00` | `100.00` | `AP` (16) |
| `(1.0, 0.0)` | `XOR` | 16/16 | `0.000000` | `1.671429` | 0 | `0.00` | `0.00` | `100.00` | `100.00` | `AP` (16) |
| `(1.0, 0.0)` | `MAJ` | 16/16 | `0.000000` | `1.671429` | 0 | `0.00` | `0.00` | `100.00` | `100.00` | `AP` (16) |
| `(0.0, 1.0)` | `AND` | 14/16 | `0.000000` | `0.711553` | 0 | `71.43` | `71.43` | `0.00` | `71.43` | `BO`, `BP`, `OP`, ties (12), `BOP` (2) |
| `(0.0, 1.0)` | `XOR` | 8/16 | `0.000000` | `0.688776` | 0 | `100.00` | `100.00` | `0.00` | `100.00` | `BOP` (8) |
| `(0.0, 1.0)` | `MAJ` | 16/16 | `0.000000` | `0.366019` | 0 | `75.00` | `75.00` | `0.00` | `75.00` | `BOP` (4), `BO` (4), `BP` (4), `OP` (4) |
| `(1.0, 1.0)` | `AND` | 10/16 | `0.182093` | `0.411767` | 0 | `45.00` | `60.00` | `45.00` | `60.00` | Dyads & ties (9), `TIE(BOP|OAP)` (1) |
| `(1.0, 1.0)` | `XOR` | 4/16 | `0.115397` | `0.115397` | 4 | `100.00` | `100.00` | `100.00` | `100.00` | `BOAP` (4) |
| `(1.0, 1.0)` | `MAJ` | 14/16 | `0.119579` | `0.597475` | 2 | `42.86` | `71.43` | `42.86` | `71.43` | `OP` (4), dyad ties (8), `BOAP` (2) |

### 3.2 Automation Expulsion Trajectory Along `d = 0.0` (`eps = 0.05`)

Across all three rules (`AND`, `XOR`, `MAJ`), zero-discretion automation produces an identical sharp handoff from the manual broker–officer dyad `{B, O}` to the automated scanner–gate dyad `{A, P}`:
- `a = 0.00`: `B = 100.0%`, `O = 100.0%`, `A = 0.0%`, `P = 0.0%`
- `a = 0.25`: `B = 100.0%`, `O = 100.0%`, `A = 0.0%`, `P = 0.0%`
- `a = 0.50`: `B = 50.0%`, `O = 50.0%`, `A = 50.0%`, `P = 50.0%` (exact symmetry tie)
- `a = 0.75`: `B = 0.0%`, `O = 0.0%`, `A = 100.0%`, `P = 100.0%`
- `a = 1.00`: `B = 0.0%`, `O = 0.0%`, `A = 100.0%`, `P = 100.0%`

### 3.3 Main-Grid Rule Ordering, Deterministic Corners, and Noise Curves

- **Main-grid `mean Phi_4` (75 cells, `eps = 0.05`):** `XOR = 0.024985` bits `>` `AND = 0.021819` bits `>` `MAJ = 0.014621` bits.
- **Deterministic corners (`eps = 0.0`):**
  - `(0.0, 0.0)` and `(1.0, 0.0)`: 16/16 reachable states, `mean max Phi = 2.000000` bits (`{B, O}` and `{A, P}` respectively).
  - `(0.0, 1.0)`: `XOR` reaches 8/16 states (`{B, O, P}` wins 8/8, `1.500000` bits); `AND` reaches 10/16 states (`{B, O, P}` wins 2/2 positive, `1.200000` bits); `MAJ` reaches 16/16 states (`0.395274` bits).
  - `(1.0, 1.0)`: `XOR` reaches 4/16 states (`{B, O, A, P}` wins 4/4, `0.500000` bits); `AND` reaches 5/16 states (`mean Phi_4 = 0.800000` bits, `TIE(BOP|OAP)` wins 1/1 at `1.200000` bits); `MAJ` reaches 16/16 states (`mean Phi_4 = 0.138346` bits, `mean max Phi = 0.782456` bits, `{B, O, A, P}` wins 2/14).
- **Noise curves (H5):** Every one of the 12 anchor curves over `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` decreases monotonically to `0.000000` bits at `eps = 0.50`. For example, at `(1.0, 1.0)`:
  - `AND`: `0.508547 → 0.411767 → 0.228433 → 0.079470 → 0.000000` bits
  - `XOR`: `0.123175 → 0.115397 → 0.091823 → 0.045245 → 0.000000` bits
  - `MAJ`: `0.743039 → 0.597475 → 0.346818 → 0.157032 → 0.000000` bits

---

## 4. Controls (C1–C3)

- **C1 (Decoupled Null):** **PASS** — `176/176` subsystem-state evaluations yielded `max_clamped_phi = 0.000000` bits (`max_abs_raw_phi = 0.000000`).
- **C2 (Node-Relabeling Invariance):** **PASS on TPM isomorphism & clamped `Phi`** — across 12 anchor networks (`2,112` subsystem pairs) under `(B, O, A, P) → (P, A, O, B)`, `max |ΔTPM| = 0.0` and `clamped_asym_count = 0` (`max_clamped_diff = 0.0`). Raw `sia.phi` exhibited **55/2,112** asymmetries up to `1.287972` bits (logged under `PYPHI-PORT-02`).
- **C3 (Maximum Noise Collapse):** **PASS** — at `eps = 0.50`, all 12 anchor networks (`2,112/2,112` calls) collapsed to `max_clamped_phi = 0.000000` bits.

---

## 5. PyPhi 4.0 Upstream Audit (H6 — 10/10 Reproduced)

Full structured logs live in `results/pyphi_audit.json`. Every defect was observed directly on unmodified PyPhi `b78d0e342`:

| ID | Location | Reproduced Finding |
|---|---|---|
| `PYPHI-PORT-01` | `pyphi/new_big_phi/__init__.py:297-413` | **2,314/22,972** full-sweep `sia()` calls (2,061/13,200 main grid) returned negative raw `sia.phi`, down to **`-4.158639` bits**. |
| `PYPHI-PORT-02` | `pyphi/new_big_phi/__init__.py:297-413` | **55/2,112** C2 node-reversal pairs had raw `sia.phi` asymmetry up to **`1.287972` bits** (`AND (1.0, 1.0)`, state `(1,1,0,1)`, `BOAP`: `0.0` vs `-1.287972` bits), with `0` clamped asymmetries. |
| `PYPHI-PORT-03` | `pyphi/convert.py:218-391`; `pyphi/tpm.py:478-488` | `sbn2sbs → sbs2sbn` float drift (`2.22e-16`) mutated `ExplicitTPM.infer_cm()` on **72/75** main-grid networks (**396 false edges**). |
| `PYPHI-PORT-04` | `pyphi/network.py:58-75` | `Network(tpm, cm=None)` turned a 2-edge sparse network into a 16-edge dense CM, slowing `sia()` by **`3.23×`** (`0.011369 s → 0.036741 s`). |
| `PYPHI-PORT-05` | `pyphi/tpm.py:478-488` | Adding a single `1e-9` ghost perturbation to `tpm[0, 0]` inflated `ExplicitTPM.infer_cm()` from 2 to **6 edges (+4 false edges)** (`1.07×` slowdown). |
| `PYPHI-PORT-06` | `pyphi/new_big_phi/__init__.py:459,519-526` | `NullPhiStructure` lacks `.node_indices` (`hasattr == False`), raising `AttributeError` on **16/16** C1 states and **30/192** C2 states returned by `maximal_complex()`. |
| `PYPHI-PORT-07` | `pyphi/tpm.py:329-347` | `ExplicitTPM.conditionally_independent()` raised `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on a valid 2D SBN TPM. |
| `PYPHI-PORT-08` | `pyphi/exceptions.py:13-19` | `StateUnreachableError` doubled its error string across pickle (`58 → 104` chars), reproduced both synthetically and live inside `ProcessPoolExecutor` on `eps = 0.0` runs. |
| `PYPHI-PORT-09` | `pyphi/partition.py:721` | `_cut_matrices(4, symmetric=True)` returned **32/63** asymmetric cut matrices. |
| `PYPHI-PORT-10` | `pyphi/new_big_phi/__init__.py:578-582` | `maximal_complex()` flipped the winning complex under exact C2 node reversal on **19/192** anchor states (`0` singletons). |
