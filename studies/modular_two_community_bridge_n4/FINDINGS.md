# Findings: Two-Community Modular Bridge / Weak-Tie Brokerage (`modular_two_community_bridge_n4`)

- **Study ID:** `modular_two_community_bridge_n4`
- **Branch:** `study/dec18-modular-bridge-n4`
- **Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` and `pyphi.compute.ces()` (pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`).
- **Compute totals:** **204 unique networks** (228 evaluated configs across 3 regimes, 4 rules, 9 primary bridge strengths, and 3 noise levels), **34,058 exact `sia()` calls**, runtime **395.63 s**.
- **Environment disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is a minimal stub on this box (`setset` raises `RuntimeError: graphillion stub: setset is not available`). Whole-system `sia()` and `compute.ces()` do not invoke `graphillion`; `pyphi.relations.relations()` fails on this stub (logged as Defect D8), so pairwise congruent 2-relation counts `|R_2|` were computed directly from PyPhi's exact congruent distinctions.

---

## 1. Headline Summary & Pre-Registered Hypothesis Verdicts

**Verdict tally: 3 supported (H3, H4, H6), 3 refuted (H1, H2, H5). All 3 controls pass (C1, C2, C3).**

| ID | Pre-Registered Hypothesis | Verdict | Exact Observed Result |
|---|---|---|---|
| **H1** | Isolated-silo baseline (`b = 0` gives `Phi_4 = 0` and 100% `n = 2` silo wins) & positive bridge growth (`b = 1 > b = 0.25` in `>= 3/4` rules) | **REFUTED** | `b = 0` gives `max Phi_4 = 1.19e-15` across all 36 `(regime, rule, eps)` configs, and `b = 1.0` is strictly positive and exceeds `b = 0.25` in **4/4 rules**. Refuted strictly because under `AND` and `OR` at `b = 0.0, eps = 0.05`, only **43.75%** (`7/16`) of states have an `n = 2` silo winner while **56.25%** (`9/16`) have zero positive complex (`XOR` and `MAJ` are 100% `n = 2` silos). |
| **H2** | Sharp weak-tie phase transition (`>= 50%` unique `n = 4` wins at `b = 1.0` in `>= 2/4` rules; `XOR` threshold `b* <= 0.6`) | **REFUTED** | Only **1/4 rules** (`XOR`) reaches `>= 50%` unique `n = 4` wins at `b = 1.0` (`100.0%`), and its transition cliff occurs at **`b* = 1.00`** (`6.25%` at `b = 0.90` -> `100.0%` at `b = 1.00`), not `<= 0.6`. `MAJ` reaches `12.5%`; `AND` and `OR` remain at `0.0%`. |
| **H3** | Synergy-to-redundancy rule hierarchy (`XOR > MAJ > max(AND, OR)`, `XOR >= 2.0x` `AND, OR`) | **SUPPORTED** | Pooled `b > 0` (`sym_human_bridge, eps = 0.05`): **`XOR = 0.235229` > `MAJ = 0.086351` > `OR = 0.048210` = `AND = 0.048210`** bits (`XOR / AND = XOR / OR = 4.88x`, exact De Morgan duality). |
| **H4** | One-way algorithmic extraction (`asym_broker_oneway`) yields `Phi_4 = 0` identically and `0%` `n = 4` wins | **SUPPORTED** | Across all 60 `asym_broker_oneway` configs: `max Phi_4 = 1.19e-15` (`0.000000`), `0.0%` `n = 4` wins. |
| **H5** | Budget-matched algorithmic broker (`asym_broker_hub`) captures complex (`P(A) - P(H1) >= +10 pp` pooled) and lowers `Phi_4` in `>= 3/4` rules | **REFUTED** | **Whole-system `Phi_4` collapses in 4/4 rules** (`XOR -91.3%`, `MAJ -97.6%`, `AND/OR -55.5%`; `0.0%` `n = 4` wins everywhere), **but pooled inclusion reverses sign:** `P(H1) = 59.05%` vs `P(A) = 41.79%` (**`-17.27 pp`**). On `XOR`, inclusion undergoes a dramatic regime flip: `H1` dominates at `b <= 0.60` (`81.25%–100%`), then broker `A` captures **`93.75%`** vs `H1 = 6.25%` (**`+87.50 pp`**) at `b = 0.90–1.00`. |
| **H6** | Weak-bridge MIP severs `{H1,O1}|{H2,O2}` (`> 50%` for `b <= 0.4`), shifts at `b = 1.0` in `>= 1` rule, and noise `0.05 -> 0.15` cuts `Phi_4 >= 30%` | **SUPPORTED** | Weak-bridge inter-community MIP = **`100.0%`** across all 4 rules for `0 < b <= 0.4`; at `b = 1.0`, `XOR` shifts completely to intra-community/3-part cuts (`0.0%` inter-community MIP); noise `0.05 -> 0.15` cuts pooled `Phi_4` by **`46.29%`** (`0.122878 -> 0.065993` bits). |

---

## 2. Controls (C1-C3)

- **C1 (Disconnected Silos Exact Zero Control) — PASS:** At `b = 0.0`, across all 3 regimes, 4 rules, and 3 noise levels, `max_s Phi_4(s) = 1.19e-15` (`< 1e-12`).
- **C2 (Community-Swap Permutation Invariance `(0,1,2,3) -> (2,3,0,1)`) — PASS:** Across **880 reachable state pairs** (`sym_human_bridge`, 4 rules x 5 `b` x 3 `eps`), clamped `max(0, sia.phi)` had **0 / 880 asymmetries** (`max |Delta Phi_clamped| = 0.000000`). Raw unclamped `sia.phi` exhibited **176 / 880 asymmetries** (`max |Delta Phi_raw| = 0.741726` bits), logged as Defect D2.
- **C3 (PyPhi Integrity Control) — PASS:** SHA-256 checksums of all **77 / 77** `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` before and after the run matched identically (**0 modified**).

---

## 3. Symmetric Weak-Tie Bridge Sweep (`sym_human_bridge`, `eps = 0.05`)

### 3.1 The Weak-Tie Paradox & Razor-Sharp `XOR` Phase Transition

| `b` | `XOR Phi_4` | `XOR WinPhi` | `XOR uN4` | `XOR interMIP` | `MAJ Phi_4` | `MAJ uN4` | `AND/OR Phi_4` | `AND/OR uN4` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.00 | 0.000000 | 1.671429 | 0.00% | 0.00% | 0.000000 | 0.00% | 0.000000 | 0.00% |
| 0.10 | 0.007128 | 0.723745 | 0.00% | 100.0% | 0.008332 | 0.00% | 0.007128 | 0.00% |
| 0.25 | 0.018514 | 0.568914 | 0.00% | 100.0% | 0.024782 | 0.00% | 0.018514 | 0.00% |
| 0.40 | 0.030856 | 0.432394 | 0.00% | 100.0% | 0.046281 | 0.00% | 0.030856 | 0.00% |
| 0.50 | 0.039702 | 0.353486 | 0.00% | 100.0% | 0.063573 | 0.00% | 0.039702 | 0.00% |
| 0.60 | 0.142329 | 0.404640 | 6.25% | 6.25% | 0.083331 | 0.00% | 0.049114 | 0.00% |
| 0.75 | 0.324996 | 0.537972 | 0.00% | 0.00% | 0.117767 | 0.00% | 0.064470 | 0.00% |
| 0.90 | 0.564075 | 0.666238 | 6.25% | 0.00% | 0.158180 | 12.50% | 0.081621 | 0.00% |
| 1.00 | **0.754232** | **0.754232** | **100.0%** | **0.00%** | **0.188558** | **12.50%** | **0.094279** | **0.00%** |

Key structural findings:
1. **Weak ties erode local silos before unifying the whole:** Under `XOR`, raising `b` from `0.00` to `0.50` slashes winning complex integration by **78.9%** (`1.671429 -> 0.353486` bits) while `Phi_4` reaches only `0.039702` bits (`0%` `n = 4` wins).
2. **Two distinct transitions under `XOR`:** The **MIP cut transition** occurs between `b = 0.50` and `b = 0.60` (`interMIP` plunges `100.0% -> 6.25% -> 0.00%` and `Phi_4` jumps `3.58x`), whereas the **maximal-complex transition** waits until `b* = 1.00` (`6.25%` at `b = 0.90` -> `100.0%` at `b = 1.00`).
3. **Non-synergistic rules resist unification:** Even at full bridge strength `b = 1.00`, `MAJ` unifies only `12.5%` of states, and exact De Morgan duals `AND` and `OR` unify **`0.0%`** of states (staying trapped in `n = 2` silos with `100.0%` inter-community MIP cuts).

---

## 4. Algorithmic Broker vs. Symmetric Human Bridge (`eps = 0.05`)

| Rule | `sym Phi_4` (pooled `b > 0`) | `hub Phi_4` (pooled `b > 0`) | `hub / sym` | `hub Phi_4` at `b = 1.0` | `hub P(H1)` (pooled) | `hub P(A)` (pooled) | `hub P(A) - P(H1)` at `b = 1.0` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `XOR` | 0.235229 | 0.020510 | **0.087x (-91.3%)** | 0.034042 | 64.06% | 35.94% | **+87.50 pp** (`93.75% vs 6.25%`) |
| `MAJ` | 0.086351 | 0.002070 | **0.024x (-97.6%)** | **0.000000** | 57.14% | 46.21% | `0.00 pp` (`57.14% vs 57.14%`) |
| `AND` | 0.048210 | 0.021472 | **0.445x (-55.5%)** | 0.039702 | 57.50% | 42.50% | `-40.00 pp` (`30.00% vs 70.00%`) |
| `OR` | 0.048210 | 0.021472 | **0.445x (-55.5%)** | 0.039702 | 57.50% | 42.50% | `-40.00 pp` (`30.00% vs 70.00%`) |

1. **Algorithmic brokerage destroys macro-integration:** Splitting return influence (`b/2` to `H1`, `b/2` bypassing `H1` onto `O1`) collapses whole-system `Phi_4` across all 4 rules (`-55.5%` to `-97.6%`) and eliminates `n = 4` unification (`0.0%` everywhere). Under `MAJ`, `Phi_4` peaks at `b = 0.60` (`0.003299` bits) and collapses to exact `0.000000` at `b = 1.00`.
2. **Bifurcated capture under `XOR`:** For `b <= 0.60`, `A` absorbs full cross-community variance `b`, eroding its own silo `{A, O2}` faster than `{H1, O1}` so `H1` dominates (`81.25%–100.0%`). Once `b >= 0.75`, `A` locks into near-deterministic 3-input `XOR` while `H1` and `O1` remain stuck in maximally noisy `b/2 = 0.50` mixtures: `SiloC1` crashes `1.671429 -> 0.077784` (`-95.3%`), and broker `A` captures **`93.75%`** of winning complexes at `b = 0.90–1.00`!
3. **One-way extraction (`asym_broker_oneway`):** Exact `Phi_4 = 0.000000` across all 60 configs.

---

## 5. Distinctions, Pairwise Congruent 2-Relations & Noise Sensitivity

Across 4 representative states (`(0,0,0,0), (1,0,1,0), (1,1,0,0), (1,1,1,1)`) at `eps = 0.05`:
- At `b = 0.0`, cross-community distinctions (`xD`) and cross-community 2-relations (`xR2`) are **0.00** in all rules.
- At `b = 1.0` (`sym_human_bridge`):
  - `XOR`: `|D|` rises `4.00 -> 5.00` (**100%** cross-community), `|R_2|` surges **5.21x** (`6.00 -> 31.25`, **100%** cross-community).
  - `MAJ`: `|D|` rises `5.00 -> 7.75` (`xD = 3.75`), `|R_2|` surges **4.14x** (`23.00 -> 95.25`, `xR2 = 64.25`).
  - `AND / OR`: `|D|` rises `4.25 -> 5.50`, `|R_2|` surges **5.7x–5.9x** (`13.50/14.00 -> 79.00/80.00`).
- Under `asym_broker_hub` at `b = 1.0` on `XOR`, `|D|` drops `5.00 -> 4.00` and `|R_2|` drops `31.25 -> 20.50` (`-34.4%`).
- **Noise attenuation (`sym_human_bridge`, `b in {0.25, 0.5, 0.75, 1.0}`):** Mean `Phi_4` across `eps = 0.00 -> 0.05 -> 0.15`:
  - `XOR`: `0.375444 -> 0.284361 -> 0.152153`
  - `MAJ`: `0.129558 -> 0.098670 -> 0.053494`
  - `AND / OR`: `0.071430 -> 0.054241 -> 0.029162`
  - Pooled `0.05 -> 0.15` attenuation = **`-46.29%`**.

---

## 6. PyPhi 4.0 Upstream Defect Audit (Read-Only, `8 / 8` Reproduced)

All 8 pre-registered upstream PyPhi 4.0 defects were reproduced without modifying any file in `site-packages/pyphi/` (`0 / 77` files modified, C3 PASS):

| Defect | Location | Reproduced | Observed Evidence / Minimal Reproducer |
|---|---|---|---|
| **D1: Negative raw `sia.phi`** | `pyphi/new_big_phi/__init__.py` (`sia`) | **YES** | **5,151** negative raw `sia.phi` values across the live run (min **`-2.000000`** bits). |
| **D2: Raw relabeling asymmetry** | `pyphi/new_big_phi/__init__.py` (short-circuit scan order) | **YES** | **176 / 880** state pairs showed raw `|Delta Phi| > 1e-9` under exact community swap `(0,1,2,3)->(2,3,0,1)` (max **`0.741726`** bits); clamped `max(0, phi)` had **0 / 880** asymmetries. |
| **D3: `StateUnreachableError` pickle message doubling** | `pyphi/exceptions.py:13-19` | **YES** | **3,606** live `StateUnreachableError`s at `eps = 0.0`. `pickle.loads(pickle.dumps(StateUnreachableError((1,0,0,0))))` wraps the message twice: `"The state The state (1, 0, 0, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`. |
| **D4: `_cut_matrices(4, symmetric=True)` asymmetric** | `pyphi/partition.py:721-745` | **YES** | **32 / 63 (50.8%)** returned matrices violate `m == m.T`. |
| **D5: `VALIDATE_SUBSYSTEM_STATES = False` bypassed** | `pyphi/subsystem.py:110-113` & `pyphi/tpm.py` | **YES** | Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError` on `Subsystem(net0, (1,0,0,0), (0,1))` via backward TPM construction. |
| **D6: `NullSystemIrreducibilityAnalysis.to_json()` & `jsonify.dumps`** | `pyphi/new_big_phi/__init__.py:159-168` & `pyphi/jsonify.py` | **YES** | `NullSystemIrreducibilityAnalysis().to_json()` raises `KeyError: '_ties'`; `pyphi.jsonify.dumps(sia)` emits **7** tie-dropping `PyPhiWarning`s. |
| **D7: Dead-code `GENERAL` partition check** | `pyphi/new_big_phi/__init__.py:352` | **YES** | Line 352 checks `partitions == "GENERAL"` after `partitions` has already been resolved to an iterable/generator. |
| **D8: `pyphi.relations` hard `graphillion` dependency** | `pyphi/relations.py` | **YES** | `pyphi.relations.relations(ces)` raises `RuntimeError: graphillion stub: setset is not available` against the unused stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. |

