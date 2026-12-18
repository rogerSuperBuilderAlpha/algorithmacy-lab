# Findings — Human Pair Coalition vs. Competing Dual-AI Ensemble (n = 5)

**Study:** `org_frontier/studies/human_coalition_vs_ai_ensemble_n5/`  
**Branch:** `study/dec18-human-coalition-ai-ensemble-n5`  
**Pre-registration:** `hypotheses.md` (Commit 1, pushed before any PyPhi execution)  
**Runtime:** `485.72 s` (`--jobs 2`, PyPhi 4.0 pinned `b78d0e342`)  
**Scale:** `87` unique `n = 5` networks (`27` main-grid + `60` corner-noise), `63,732` exact main `pyphi.new_big_phi.sia()` calls + `14,976` `C2` node-relabeling checks (`93,684` total `sia()` calls).

---

## 1. Environment & Instrument Disclosure

- **Exact IIT 4.0 engine:** `pyphi.new_big_phi.sia()` on `/workspace/obgs-venv/bin/python`, with `PROGRESS_BARS = False` and `PARALLEL = False` inside workers.
- **Unused `graphillion.py` stub disclosure:** The environment contains a minimal stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (whose `setset` raises `RuntimeError`) because `graphillion` could not be built on this box. Whole-system `sia()` never calls `graphillion`, and this study does not call `compute_relations` or `phi_structure()` on live subsystems; the stub was never invoked during the run.
- **PyPhi immutability (`C3`):** SHA-256 hashes of all `77` `site-packages/pyphi/**/*.py` files matched identically before and after the run (`0/77` files modified).

---

## 2. Controls (C1–C3)

| Control | Check | Result |
|---|---|---|
| **C1** | `eps = 0.50` null noise across all 12 corner-rule networks (4 corners x 3 rules) | **PASS** (`max clamped Phi = 0.000000`) |
| **C2** | Node-relabeling invariance under reversal `(O,A2,A1,H2,H1)` and coalition swap `(A1,A2,H1,H2,O)` across 9 main-grid networks (`14,976` checks) | **Clamped PASS** (`0/14,976` clamped asymmetries, `max |dPhi_c| = 0.0`); **Raw PyPhi defect** (`2,097/14,976` raw asymmetries up to `2.121687` bits) |
| **C3** | Analytic CM exactness across all 87 networks & SHA-256 immutability of all 77 `pyphi/**/*.py` files | **PASS** (`87/87` CMs exact, `0/77` files modified) |

---

## 3. Hypothesis Verdicts (H1–H6)

| ID | Verdict | Summary of Exact Evidence |
|---|---|---|
| **H1** | **REFUTED** | At `(p_H = 1.0, p_A = 0.0, eps = 0.05)`, human solidarity fails the pre-registered criteria on all 3 rules: under **XOR**, `H` inclusion hits `100.0%` (`A = 0.0%`, `O = 0.0%`) as the isolated pair `{H1, H2}` wins `8/8` positive states (`0.229849` bits) and expels `O`, while `{A1, A2, O}` (`0.108197` bits) outscores `{H1, H2, O}` (`0.095290` bits). Under **AND**, `{H1, H2, O}` (`0.143757`) beats `{A1, A2, O}` (`0.047919`) and `H` inclusion (`57.1%`) exceeds `A` (`28.6%`), but stays below `80%`. Under **MAJ**, human solidarity **backfires**: `{H1, H2, O}` collapses to `0.000000` bits (`H = 26.1%`), handing dominance to uncoupled AI-outcome dyads (`A = 47.8%`, `{A1, A2, O} = 0.053235` bits). Exact mirror holds at `(0.0, 1.0)`. |
| **H2** | **REFUTED** | At symmetric dual-coalition coupling `(1.0, 1.0, eps = 0.05)`, **XOR** produces `{H1, H2, A1, A2, O}` as the unique winner in only `4/32` states (`12.5%`, below the `50%` bar; `mean Phi_5 = 0.014464` bits). **AND** (`0/32` full-5 wins, `mean Phi_5 = 0.076422` bits) and **MAJ** (`0/32` wins, `mean Phi_5 = 0.000000` bits) both fracture into competing 2-node blocs `{H1, H2}` and `{A1, A2}`, squeezing `O` down to `14.3%` (`AND`) and `36.4%` (`MAJ`). |
| **H3** | **REFUTED** | At uncoupled `(0.0, 0.0, eps = 0.05)`, **AND** already exceeds `0.05` bits (`mean Phi_5 = 0.055192` bits; `XOR = 0.013745`, `MAJ = 0.000000`), and full dual coupling `(1.0, 1.0)` lifts `XOR` `mean Phi_5` by only `1.0523x` (`0.013745 -> 0.014464` bits). Instead, `XOR` peaks in `Phi_5` at **asymmetric** single-coalition coupling `(1.0, 0.0)` and `(0.0, 1.0)` (`0.054678` bits, `3.98x` baseline). |
| **H4** | **REFUTED** | Across the 27-cell main grid (`eps = 0.05`), grand mean `Phi_5` reverses to **`AND (0.059027) > XOR (0.026400) > MAJ (0.000000)`** bits. |
| **H5** | **REFUTED** | `10/12` corner noise curves decay monotonically to `0.000000` at `eps = 0.50`, but **`2/12` (`MAJ` corners)** show noise-induced jumps: `(0.0, 0.0, MAJ)` jumps from `0.000000` at `eps = 0.0` to `0.150299` bits at `eps = 0.01`; `(1.0, 1.0, MAJ)` shows genuine interior stochastic resonance, peaking at `0.069165` bits at `eps = 0.15` (vs `0.051804` at `0.0` and `0.048060` at `0.01`). |
| **H6** | **SUPPORTED** | **`9/10`** pre-registered PyPhi 4.0 upstream defects reproduced empirically at `n = 5` (exceeding the `>= 7` bar), all logged in `results/pyphi_audit.json` with exact `file:line` references. |

---

## 4. Main Grid Results (27 Networks, `eps = 0.05`)

| Rule | `(p_H, p_A)` | `mean Phi_5` | `mean Win Phi` | `Phi(H1,H2,O)` | `Phi(A1,A2,O)` | `inc H` | `inc A` | `inc O` | Top Winning Complex(es) (unique / any) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| AND | `(0.0, 0.0)` | 0.055192 | 0.155185 | 0.042642 | 0.042642 | 40.0% | 40.0% | 100.0% | `H1,O` (2/3), `H2,O` (2/3) |
| AND | `(0.0, 0.5)` | 0.041933 | 0.163592 | 0.046491 | 0.068815 | 27.3% | 36.4% | 90.9% | `H1,O` (2/3), `H2,O` (2/3) |
| AND | `(0.0, 1.0)` | 0.043247 | 0.311295 | 0.047919 | 0.143757 | 28.6% | 57.1% | 57.1% | `A1,A2` (3/3), `H1,O` (1/2) |
| AND | `(0.5, 0.0)` | 0.041933 | 0.163592 | 0.068815 | 0.046491 | 36.4% | 27.3% | 90.9% | `A1,O` (2/3), `A2,O` (2/3) |
| AND | `(0.5, 0.5)` | 0.076422 | 0.162101 | 0.068815 | 0.068815 | 45.5% | 45.5% | 45.5% | `H1,H2` (3/3), `A1,A2` (3/3) |
| AND | `(0.5, 1.0)` | 0.076422 | 0.350829 | 0.068815 | 0.143757 | 50.0% | 40.0% | 40.0% | `A1,A2` (3/3), `H1,H2` (3/3) |
| AND | `(1.0, 0.0)` | 0.043247 | 0.311295 | 0.143757 | 0.047919 | 57.1% | 28.6% | 57.1% | `H1,H2` (3/3), `A2,O` (1/2) |
| AND | `(1.0, 0.5)` | 0.076422 | 0.350829 | 0.143757 | 0.068815 | 40.0% | 50.0% | 40.0% | `H1,H2` (3/3), `A1,A2` (3/3) |
| AND | `(1.0, 1.0)` | 0.076422 | 0.457150 | 0.143757 | 0.143757 | 57.1% | 57.1% | 14.3% | `H1,H2` (3/3), `A1,A2` (3/3) |
| XOR | `(0.0, 0.0)` | 0.013745 | 0.013745 | 0.000000 | 0.000000 | 100.0% | 100.0% | 100.0% | `H1,H2,A1,A2,O` (4/4) |
| XOR | `(0.0, 0.5)` | 0.021514 | 0.247338 | 0.149432 | 0.056211 | 33.3% | 66.7% | 33.3% | `A1,A2` (16/16), `H1,H2,O` (8/8) |
| XOR | `(0.0, 1.0)` | 0.054678 | 0.229849 | 0.108197 | 0.095290 | 0.0% | 100.0% | 0.0% | `A1,A2` (8/8) |
| XOR | `(0.5, 0.0)` | 0.021514 | 0.247338 | 0.056211 | 0.149432 | 66.7% | 33.3% | 33.3% | `H1,H2` (16/16), `A1,A2,O` (8/8) |
| XOR | `(0.5, 0.5)` | 0.012234 | 0.242806 | 0.109598 | 0.109598 | 63.6% | 63.6% | 54.5% | `H1,H2,O` (4/8), `A1,A2,O` (4/8) |
| XOR | `(0.5, 1.0)` | 0.022385 | 0.370541 | 0.059694 | 0.130081 | 33.3% | 66.7% | 0.0% | `A1,A2` (16/16), `H1,H2` (8/8) |
| XOR | `(1.0, 0.0)` | 0.054678 | 0.229849 | 0.095290 | 0.108197 | 100.0% | 0.0% | 0.0% | `H1,H2` (8/8) |
| XOR | `(1.0, 0.5)` | 0.022385 | 0.370541 | 0.130081 | 0.059694 | 66.7% | 33.3% | 0.0% | `H1,H2` (16/16), `A1,A2` (8/8) |
| XOR | `(1.0, 1.0)` | 0.014464 | 0.014464 | 0.000000 | 0.000000 | 100.0% | 100.0% | 100.0% | `H1,H2,A1,A2,O` (4/4) |
| MAJ | `(0.0, 0.0)` | 0.000000 | 0.138178 | 0.015846 | 0.015846 | 60.0% | 60.0% | 100.0% | `H1,O` (0/12), `H2,O` (0/12) |
| MAJ | `(0.0, 0.5)` | 0.000000 | 0.153307 | 0.041481 | 0.010978 | 41.7% | 33.3% | 79.2% | `H1,O` (4/9), `H2,O` (4/9) |
| MAJ | `(0.0, 1.0)` | 0.000000 | 0.225979 | 0.053235 | 0.000000 | 47.8% | 26.1% | 73.9% | `H1,O` (6/11), `H2,O` (6/11) |
| MAJ | `(0.5, 0.0)` | 0.000000 | 0.153307 | 0.010978 | 0.041481 | 33.3% | 41.7% | 79.2% | `A1,O` (4/9), `A2,O` (4/9) |
| MAJ | `(0.5, 0.5)` | 0.000000 | 0.056256 | 0.011599 | 0.011599 | 54.5% | 54.5% | 54.5% | `A1,O` (0/6), `H1,O` (0/6) |
| MAJ | `(0.5, 1.0)` | 0.000000 | 0.112183 | 0.018370 | 0.000000 | 50.0% | 30.8% | 57.7% | `H1,O` (5/10), `H2,O` (5/10) |
| MAJ | `(1.0, 0.0)` | 0.000000 | 0.225979 | 0.000000 | 0.053235 | 26.1% | 47.8% | 73.9% | `A1,O` (6/11), `A2,O` (6/11) |
| MAJ | `(1.0, 0.5)` | 0.000000 | 0.112183 | 0.000000 | 0.018370 | 30.8% | 50.0% | 57.7% | `A2,O` (5/10), `A1,O` (5/10) |
| MAJ | `(1.0, 1.0)` | 0.000000 | 0.055067 | 0.000000 | 0.000000 | 50.0% | 50.0% | 36.4% | `A1,A2` (6/8), `H1,H2` (6/8) |

---

## 5. Corner Noise Curves (12 Curves, `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

| Corner & Rule | `0.0` | `0.01` | `0.05` | `0.15` | `0.30` | `0.50` | Monotonic? |
|---|---:|---:|---:|---:|---:|---:|---|
| `(0.0, 0.0, AND)` | 1.006325 | 0.227264 | 0.155185 | 0.060615 | 0.014243 | 0.000000 | Yes |
| `(0.0, 0.0, XOR)` | 0.125000 | 0.015244 | 0.013745 | 0.010157 | 0.005136 | 0.000000 | Yes |
| `(0.0, 0.0, MAJ)` | 0.000000 | 0.150299 | 0.138178 | 0.103501 | 0.049983 | 0.000000 | **No** (unreachable jump) |
| `(1.0, 0.0, AND)` | 1.231564 | 0.373687 | 0.311295 | 0.178746 | 0.051352 | 0.000000 | Yes |
| `(1.0, 0.0, XOR)` | 1.500000 | 0.246313 | 0.229849 | 0.174845 | 0.066459 | 0.000000 | Yes |
| `(1.0, 0.0, MAJ)` | 0.308260 | 0.250338 | 0.225979 | 0.165025 | 0.075156 | 0.000000 | Yes |
| `(0.0, 1.0, AND)` | 1.231564 | 0.373687 | 0.311295 | 0.178746 | 0.051352 | 0.000000 | Yes |
| `(0.0, 1.0, XOR)` | 1.500000 | 0.246313 | 0.229849 | 0.174845 | 0.066459 | 0.000000 | Yes |
| `(0.0, 1.0, MAJ)` | 0.308260 | 0.250338 | 0.225979 | 0.165025 | 0.075156 | 0.000000 | Yes |
| `(1.0, 1.0, AND)` | 1.200000 | 0.540222 | 0.457150 | 0.287269 | 0.105821 | 0.000000 | Yes |
| `(1.0, 1.0, XOR)` | 0.125000 | 0.015398 | 0.014464 | 0.011820 | 0.006368 | 0.000000 | Yes |
| `(1.0, 1.0, MAJ)` | 0.051804 | 0.048060 | 0.055067 | 0.069165 | 0.066236 | 0.000000 | **No** (stochastic resonance) |

---

## 6. PyPhi 4.0 Upstream Defect Audit (`9/10` Reproduced)

Full structured output is in `results/pyphi_audit.json`:

1. **`PYPHI-N5-01` (Reproduced):** `6,784 / 63,732` (`10.64%`) negative raw `sia.phi` values, minimum `-4.562211` bits (`pyphi/new_big_phi/__init__.py:369-413`).
2. **`PYPHI-N5-02` (Reproduced):** `2,097 / 14,976` (`14.00%`) raw `C2` node-relabeling asymmetries up to `2.121687` bits; `0 / 14,976` clamped asymmetries (`pyphi/subsystem.py:977-1056; pyphi/new_big_phi/__init__.py:369-413`).
3. **`PYPHI-N5-03` (Not reproduced on probe):** `Network(tpm, cm=None)` inflated `(0.0, 0.0, AND, 0.05)` from `8` to `25` edges (`pyphi/network.py:58-75`), but early short-circuiting on the 8 probed states yielded `0.92x` runtime and `0.0` drift.
4. **`PYPHI-N5-04` (Reproduced):** `ExplicitTPM.infer_cm()` added `4` spurious ghost edges (`8 -> 12`) from a single `1e-9` perturbation (`pyphi/tpm.py:478-488`).
5. **`PYPHI-N5-05` (Reproduced):** `partition._cut_matrices(5, symmetric=True)` emitted `992 / 1,023` (`96.97%`) asymmetric cut matrices (`pyphi/partition.py:721-745`).
6. **`PYPHI-N5-06` (Reproduced):** `8,652` live `StateUnreachableError`s at `eps = 0.0`, with `8,652 / 8,652` (`100%`) exhibiting pickle message doubling (`pyphi/exceptions.py:13-19`).
7. **`PYPHI-N5-07` (Reproduced):** `NullPhiStructure().subsystem` raises `AttributeError`, and `maximal_complex()` returned `2` live `NullPhiStructure` instances raising `AttributeError` on `.node_indices` (`pyphi/new_big_phi/__init__.py:519-526`).
8. **`PYPHI-N5-08` (Reproduced):** `ExplicitTPM(tpm).conditionally_independent()` crashed with `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)` on a valid 2D TPM (`pyphi/tpm.py:329-347`).
9. **`PYPHI-N5-09` (Reproduced):** `tpm.backward_tpm()` raised `StateUnreachableError` even with `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` (`pyphi/tpm.py:675-709`).
10. **`PYPHI-N5-10` (Reproduced):** `maximal_complex()` flipped its winning complex under node reversal on `7 / 16` (`43.75%`) states of symmetric `(1.0, 1.0, MAJ, 0.05)` (`pyphi/new_big_phi/__init__.py:578-582`).
