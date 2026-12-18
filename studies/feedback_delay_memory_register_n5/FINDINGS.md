# Findings: Two-Step Delayed Governance Pipeline (`feedback_delay_memory_register_n5`)

- **Study:** `feedback_delay_memory_register_n5` (`n = 5`, nodes `{H, A, M1, M2, O}`)
- **Branch:** `study/dec18-feedback-delay-n5`
- **Date:** 2026-12-18
- **Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (pinned PyPhi commit `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`).
- **Scope:** `60` unique `n = 5` networks (`4 regimes × 3 rules × 5 (c, eps)` conditions), `51,520` total exact `sia()` calls (including controls C2 and C3), completed in `602.12 s`.
- **Pre-registration:** `studies/feedback_delay_memory_register_n5/hypotheses.md` committed alone before any PyPhi execution.

---

## 1. Executive Summary

Inserting 1-step (`M1`) and 2-step (`M2`) audit-log memory registers between an algorithmic intermediary (`A`) and a human governor (`H`) **shrinks pooled winning-complex integration and evicts the human governor from the dominant causal core—not because the memory registers trap the core, but because audit latency leaves the fast operational dyad `{A, O}` unchallenged.**

- **4 of 6 pre-registered hypotheses supported (H1, H2, H4, H5); 2 refuted (H3, H6).**
- **All 3 controls (C1–C3) passed** with `0 / 384` clamped node-relabeling asymmetries and `0 / 77` PyPhi package files modified.
- **Pooled winning integration (`Φ_win`):** `delay_0 (0.280206)` `>` `delay_1 (0.194884, -30.5%)` `>` `delay_2 (0.183818, -34.4%)` `>` `delay_2_leaky (0.152401, -45.6%)`.
- **Human eviction without register-only trapping:** Human inclusion `P(H in W | Φ_win > 0)` drops **-30.99 percentage points** from `82.78%` in `delay_0` to `51.78%` in `delay_2` (and `47.41%` in `delay_2_leaky`), collapsing from `100.0%` to `25.0%` (`15.0%` leaky) under `AND`. Yet `P(M1 or M2 in W, H not in W) = 0.00%` across all 60 networks: the registers never form a standalone buffer complex without `H`.
- **Rule divergence under delay:** Audit latency crushes `AND` winning integration (`0.423727 -> 0.134342`, `-68.3%`) and keeps `MAJ` at exact `Φ_5 = 0.000000`, whereas under `XOR` latency breaks simultaneous 3-node parity lockstep and *expands* winning integration (`0.190071 -> 0.299795` in `delay_1`, `0.284758` in `delay_2`), unlocking `44 / 160` (`27.5%`) full 5-node wins and `mean Φ_5 = 0.256652` bits.

---

## 2. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Pre-Registered Claim | Measured Result | Verdict |
|---|---|---|---|
| **H1** | Pooled `mean Φ_win(delay_0) > delay_1 > delay_2` | `0.280206 > 0.194884 > 0.183818` bits (`delay_2_leaky = 0.152401`) | **SUPPORTED** |
| **H2** | `Φ_5 == 0` in `delay_0, delay_1`; `delay_2 (c=1.0, eps=0.05) mean Φ_5 > 0.01`; full 5-node win rate `< 25%` in `delay_2` | `max Φ_5(delay_0, delay_1) = 0.000000`; `mean Φ_5(delay_2, 1.0, 0.05) = 0.157490` bits; full 5-node win rate `9.375%` (`45 / 480` states) | **SUPPORTED** |
| **H3** | In `delay_2`, `P(M1 or M2 in W) > 30%` AND `P(H in W)` drops `>= 10 pp` vs `delay_0` | `P(H in W)` dropped **-30.99 pp** (`82.78% -> 51.78%`, passed), **but** `P(M1 or M2 in W) = 25.51%` (`< 30%`, failed) | **REFUTED** |
| **H4** | `delay_2_leaky` cuts `mean Φ_5 >= 50%`, lowers `mean Φ_win`, and lowers `P(M1 or M2 in W)` vs `delay_2` | `Φ_5` fell **-60.40%** (`0.103344 -> 0.040920`), `Φ_win` fell `0.183818 -> 0.152401` (`-17.1%`), register inclusion fell `25.51% -> 18.73%` | **SUPPORTED** |
| **H5** | In `delay_2`, `mean Φ_5` obeys `XOR > AND > MAJ` with `XOR >= 2.0x AND` | `XOR (0.256652) > AND (0.053379) > MAJ (0.000000)`; ratio `XOR / AND = 4.81x` | **SUPPORTED** |
| **H6** | At `eps = 0.05`, `c = 0.4 < 0.7 < 1.0` monotonically increases `mean Φ_win` in every regime | Monotone in `delay_1`, `delay_2`, `delay_2_leaky`, **but refuted in `delay_0`**: `0.213352 (c=0.4) -> 0.374292 (c=0.7) -> 0.297565 (c=1.0)` | **REFUTED** |

### Why H3 and H6 Failed
- **H3 (Refuted on register-trapping threshold):** We predicted that audit registers would displace `H` by trapping the winning complex (`> 30%` register inclusion). In fact, `H` was displaced even more sharply than predicted (`-30.99 pp`), but the winner was overwhelmingly the fast instantaneous operational dyad `{A, O}` (plus `{H, O}` under some states), NOT a register-dominated complex. Register-only complexes excluding `H` occurred in `0.00%` of states across all 60 networks.
- **H6 (Refuted in `delay_0`):** Under instantaneous feedback (`delay_0`, `eps = 0.05`), `AND` is strictly monotone (`0.155097 -> 0.319081 -> 0.575029`), but both `XOR` (`0.140325 -> 0.306177 -> 0.173600`) and `MAJ` (`0.344634 -> 0.497618 -> 0.144067`) peak at intermediate coupling `c = 0.7` and drop sharply at `c = 1.0`. At `c = 1.0`, all three governance nodes `{H, A, O}` apply the identical symmetric function to the exact same 3-bit state `(s_H, s_A, s_O)`, creating maximum next-state redundancy; partial self-retention at `c = 0.7` differentiates their individual causal trajectories and boosts `Φ_win`.

---

## 3. Detailed Empirical Tables

### 3.1 Pooled Regime Summary (15 networks per regime)

| Regime | Mean `Φ_5` (bits) | Mean `Φ_win` (bits) | Mean `|W|` (pos) | `P(H)` | `P(A)` | `P(M1)` | `P(M2)` | `P(O)` | `P(M1 or M2)` | `P(reg, no H)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `delay_0` | `0.000000` | `0.280206` | `2.483` | `82.78%` | `82.78%` | `0.00%` | `0.00%` | `82.78%` | `0.00%` | `0.00%` |
| `delay_1` | `0.000000` | `0.194884` | `2.678` | `58.11%` | `83.00%` | `38.33%` | `0.00%` | `88.33%` | `38.33%` | `0.00%` |
| `delay_2` | `0.103344` | `0.183818` | `2.734` | `51.78%` | `83.17%` | `25.51%` | `25.51%` | `87.44%` | `25.51%` | `0.00%` |
| `delay_2_leaky` | `0.040920` | `0.152401` | `2.499` | `47.41%` | `74.65%` | `18.73%` | `18.73%` | `90.38%` | `18.73%` | `0.00%` |

### 3.2 Regime × Rule Breakdown (pooled over 5 `(c, eps)` conditions; 160 states per cell)

| Regime | Rule | Mean `Φ_5` | Mean `Φ_win` | Full-5 Wins | `P(H)` | `P(A)` | `P(M1/M2)` | `P(O)` | Top Winning Complexes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `delay_0` | `AND` | `0.000000` | `0.423727` | `0/160` | `100.0%` | `100.0%` | `0.0% / 0.0%` | `100.0%` | `{H,A,O}:20` |
| `delay_0` | `XOR` | `0.000000` | `0.190071` | `0/160` | `95.0%` | `95.0%` | `0.0% / 0.0%` | `95.0%` | `{H,A,O}:40, {A,O}:8, {H,O}:8` |
| `delay_0` | `MAJ` | `0.000000` | `0.226819` | `0/160` | `53.3%` | `53.3%` | `0.0% / 0.0%` | `53.3%` | `{A,O}:32, {H,O}:32, {H,A}:32` |
| `delay_1` | `AND` | `0.000000` | `0.134764` | `0/160` | `35.0%` | `85.0%` | `20.0% / 0.0%` | `95.0%` | `{A,O}:16, {H,O}:6, {H,A,M1,O}:4` |
| `delay_1` | `XOR` | `0.000000` | `0.299795` | `0/160` | `93.3%` | `85.0%` | `70.0% / 0.0%` | `95.0%` | `{H,A,M1,O}:68, {H,O}:20, {H,A,O}:16` |
| `delay_1` | `MAJ` | `0.000000` | `0.150094` | `0/160` | `46.0%` | `79.0%` | `25.0% / 0.0%` | `75.0%` | `{A,O}:36, {H,A,M1}:24, {H,O}:20` |
| `delay_2` | `AND` | `0.053379` | `0.134342` | `1/160` | `25.0%` | `85.0%` | `10.0% / 10.0%` | `92.5%` | `{A,O}:18, {H,O}:6, {H,A,M1,M2}:2` |
| `delay_2` | `XOR` | `0.256652` | `0.284758` | `44/160` | `86.7%` | `84.7%` | `43.0% / 43.0%` | `93.3%` | `{H,A,M1,M2,O}:44, {H,A,O}:32, {H,O}:20` |
| `delay_2` | `MAJ` | `0.000000` | `0.132352` | `0/160` | `43.7%` | `79.8%` | `23.5% / 23.5%` | `76.5%` | `{A,O}:36, {H,A,M1,M2}:22, {H,O}:18` |
| `delay_2_leaky` | `AND` | `0.022922` | `0.159342` | `0/160` | `15.0%` | `85.0%` | `0.0% / 0.0%` | `100.0%` | `{A,O}:20, {H,O}:6` |
| `delay_2_leaky` | `XOR` | `0.099838` | `0.151562` | `27/160` | `84.7%` | `60.7%` | `35.3% / 35.3%` | `92.0%` | `{H,O}:32, {H,A,M1,M2,O}:27, {H,A,M1,M2}:12` |
| `delay_2_leaky` | `MAJ` | `0.000000` | `0.146299` | `0/160` | `42.6%` | `78.3%` | `20.9% / 20.9%` | `79.1%` | `{A,O}:40, {H,O}:19, {H,A,M1,M2}:19` |

### 3.3 Noise Sweep at `c = 1.0` (pooled across 3 rules)

| Regime | `eps = 0.0` (`Φ_5` / `Φ_win`) | `eps = 0.05` (`Φ_5` / `Φ_win`) | `eps = 0.15` (`Φ_5` / `Φ_win`) |
|---|---|---|---|
| `delay_0` | `0.000000` / `0.312500` | `0.000000` / `0.297565` | `0.000000` / `0.203320` |
| `delay_1` | `0.000000` / `0.231391` | `0.000000` / `0.260872` | `0.000000` / `0.176458` |
| `delay_2` | `0.202240` / `0.231391` | `0.157490` / `0.247559` | `0.088141` / `0.157619` |
| `delay_2_leaky` | `0.047972` / `0.205233` | `0.044241` / `0.163472` | `0.073515` / `0.145091` |

Notably, in `delay_2_leaky`, increasing base noise from `eps = 0.05` to `eps = 0.15` **increases** full 5-node `Φ_5` by **+66.2%** (`0.044241 -> 0.073515` bits), because bringing the core governance noise closer to the leaky register noise (`eps_reg = 0.20`) reduces the fidelity impedance mismatch across the 5-node loop.

---

## 4. Controls (C1–C3)

- **C1 (Decoupled-Register Zero-`Φ_5` & Exclusion): PASS.** `delay_0` had `max Φ_5 = 0.0`, `max inc_M1 = 0.0`, `max inc_M2 = 0.0`. `delay_1` had `max Φ_5 = 0.0`, `max inc_M2 = 0.0`.
- **C2 (Node-Relabeling Invariance): PASS.** Across `384` paired full-system evaluations (`12` networks × `32` states under permutation `(0,1,2,3,4) -> (2,4,0,3,1)`), clamped `Φ_5` had **`0 / 384` asymmetries** (`max_clamped_diff = 0.0`). (Raw `sia.phi` exhibited `90 / 384` asymmetries up to `1.580161` bits; logged in Section 5.)
- **C3 (Independent Null Baseline): PASS.** At `c = 0.0, eps = 0.5`, all `832` subset evaluations (`32` states × `26` subsets) yielded `max Φ = 0.0`.

---

## 5. PyPhi 4.0 Upstream Defect Audit (Read-Only)

- **Package integrity:** `0 / 77` PyPhi `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` were modified (verified by full-tree SHA-256 hashes before and after execution).
- **Environment stub disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (`401` bytes) is a minimal stub present in the box venv because `graphillion` could not be compiled on this machine. Its `setset` class raises `RuntimeError` if invoked; whole-system `pyphi.new_big_phi.sia()` never calls `graphillion`, so it had zero effect on any computation in this study.

### Reproduced Upstream Defects (8 of 9 pre-registered checks; 1 falsified as written)

1. **D1 — Negative raw `sia.phi` values (`new_big_phi/__init__.py:297`): REPRODUCED.** `2,816` negative raw `sia.phi` values occurred during the 60-network sweep (minimum `-1.465910` bits). Clamping `max(0.0, sia.phi)` is required for IIT 4.0 non-negativity.
2. **D2 — Raw `sia.phi` node-relabeling asymmetry: REPRODUCED.** In C2, `90 / 384` (`23.4%`) paired evaluations differed in raw `sia.phi` under node permutation (maximum `1.580161` bits on `delay_2 AND`, state `(0,1,0,1,1)`: `0.0` vs `-1.580161`), while clamped `Φ_5` had `0 / 384` asymmetries.
3. **D3 — Live `StateUnreachableError` & pickle message doubling (`validate.py:132`, `exceptions.py:13`): REPRODUCED.** `6,829` live `StateUnreachableError` exceptions were raised on deterministic `eps = 0.0` networks, and **`6,829 / 6,829` (100%)** doubled their error message string upon `pickle.loads(pickle.dumps(exc))`.
4. **D4 — `_cut_matrices(5, symmetric=True)` returns asymmetric matrices (`partition.py:721`): REPRODUCED.** `992 / 1,023` (`96.97%`) matrices returned by `pyphi.partition._cut_matrices(5, symmetric=True)` fail `np.array_equal(m, m.T)`.
5. **D5 — `VALIDATE_SUBSYSTEM_STATES = False` bypassed by `_backward_tpm` (`subsystem.py:110`, `tpm.py:699`): REPRODUCED.** With `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` on `delay_2 AND (c=1.0, eps=0.0)`, `Subsystem()` still raised `22 / 32` `StateUnreachableError` exceptions inside `tpm.py:699`.
6. **D6 — Dead-code `GENERAL` partition branch (`new_big_phi/__init__.py:352`): REPRODUCED.** Unreachable `if partitions == "GENERAL":` branch confirmed read-only at line 352.
7. **D7 — `NullSystemIrreducibilityAnalysis.to_json()` crash (`new_big_phi/__init__.py:168`): REPRODUCED.** Calling `pyphi.new_big_phi.NullSystemIrreducibilityAnalysis().to_json()` raises `KeyError: '_ties'`.
8. **D8 — `copy.deepcopy(Subsystem)` strips `ExplicitTPM` subclass (`subsystem.py:40`): REPRODUCED (different first attribute).** Calling `sia(copy.deepcopy(sub))` on `delay_2 XOR (1.0, 0.05)` crashed immediately with `AttributeError: 'numpy.ndarray' object has no attribute 'marginalize_out'` (our automated JSON string check looked specifically for `"condition_tpm"`, so `results.json` records `reproduced: false` alongside the exact `marginalize_out` error; the underlying `ExplicitTPM -> numpy.ndarray` stripping bug is 100% reproduced).
9. **D9 — `1e-9` TPM perturbation ghost-edge test (`tpm.py:478`): NOT REPRODUCED via `Network(tpm)` default constructor.** Calling `pyphi.Network(tpm)` without an explicit `cm` defaults to the all-ones `25/25` connectivity matrix even for the clean TPM (rather than calling `infer_cm` automatically), so both clean and perturbed networks had `25` edges (`0` ghost edges added; `1.19x` timing variance; `9.58e-10` raw `Φ` drift). Ghost-edge injection requires calling `tpm.infer_cm()` explicitly.

---

## 6. Reproduction

```bash
# Fast CI check (~22 s):
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/feedback_delay_memory_register_n5/run_study.py --quick

# Full 60-network study (~10 min, --jobs 2):
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/feedback_delay_memory_register_n5/run_study.py --jobs 2
```
