# Findings: Shadow AI & Unauthorized Bypass Channel (`n = 4`)

**Study ID:** `shadow_ai_bypass_channel_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-shadow-ai-bypass-n4`  
**Pre-registration:** [`hypotheses.md`](hypotheses.md) (pushed as Commit 1 before any PyPhi execution)  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned commit `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`)  
**Compute:** 300 unique 4-node networks (`5 p_shadow x 5 v x 4 rules x 3 eps`), **46,723 exact `sia()` calls** (including controls C2 & C3), completed in **343.14 s**.

---

## Executive Summary

When a human operator `H` inside a formal triad `{H, A_official, O}` adopts an unsanctioned shadow AI tool `A_shadow` that feeds outcomes `O` directly while bypassing `A_official`:

1. **Intermediate shadow adoption creates a deep U-shaped integration valley (H2 supported).** At `v = 0.0` (`eps in {0.05, 0.15}`), a 50/50 split between official and shadow AI (`p_shadow = 0.5`) collapses winning-complex integration `Phi_win` strictly below both pure-official (`p_shadow = 0.0`) and full-shadow (`p_shadow = 1.0`) regimes across all four logic rules: **`-81.6%` on `XOR`** (`0.606935 -> 0.111601`), **`-55.4%` on `OR`** (`0.564628 -> 0.251896`), **`-53.4%` on `AND`** (`0.564628 -> 0.263209`), and **`-11.9%` on `MAJ`** (`0.331453 -> 0.292087`).
2. **Read-only audit visibility (`v`) backfires on `A_official` complex membership (H5 refuted) and cannot restore integration at full bypass (H6 supported).** At `p_shadow = 0.5, eps = 0.05`, raising audit visibility from `v = 0.0` to `v = 1.0` *reduces* `P(A_official in complex)` by **`-17.71 pp`** on average across rules (`XOR: 100.0% -> 62.5%`, `AND: 53.3% -> 33.3%`, `OR: 40.0% -> 26.7%`, `MAJ: 0.0% -> 0.0%`). Adding an incoming audit wire `A_shadow -> A_official` without restoring outgoing authority dilutes `A_official`'s coupling to `{H, O}` and accelerates its expulsion from the winning complex. At full bypass (`p_shadow = 1.0`), `v = 1.0` produces exactly **`0.0`** change in both `Phi_4` (`0.0`) and `P(A_official in complex)` (`0.0%`).
3. **Expulsion thresholds are rule-dependent, and `OR` outperforms `AND` in the interior (H3 & H4 refuted).** Under `MAJ`, `A_official` is expelled immediately at `p_shadow = 0.25` (`75.0% -> 0.0%`); under `XOR`, it holds at `100.0%` through `p_shadow = 0.5` before cliff-edge expulsion to `0.0%` at `p_shadow = 0.75`. Interior mean `Phi_4` follows **`XOR (0.026914) > OR (0.014963) > AND (0.009284) > MAJ (0.006808)`**, reversing the predicted `AND > OR` order because `A_shadow`'s idle-0 bias breaks `0 <-> 1` duality.

---

## Hypothesis Tally (H1–H6)

| Hypothesis | Verdict | Pre-Registered Prediction | Observed Result |
|---|---|---|---|
| **H1** | **SUPPORTED** | `Phi_4 = 0` & `P(A_shadow) = 0%` at `(0,0)`; `Phi_4 = 0` & `P(A_official) = 0%` at `p_shadow = 1` (all `v`) | Exact `0.0` on all four boundary checks across all rules & noise levels |
| **H2** | **SUPPORTED** | U-shaped valley at `v = 0, eps > 0`: `Phi_win(0.5) < min(Phi_win(0), Phi_win(1))` for all 4 rules | All 4 rules show a strict valley (`XOR -81.6%`, `OR -55.4%`, `AND -53.4%`, `MAJ -11.9%`) |
| **H3** | **REFUTED** | Interior `Phi_4`: `XOR > AND > OR > MAJ` and `XOR >= 2 * MAJ` | Actual order: `XOR (0.026914) > OR (0.014963) > AND (0.009284) > MAJ (0.006808)` (`XOR/MAJ = 3.95x`, but `OR > AND` by `1.61x`) |
| **H4** | **REFUTED** | Interior `v: 0 -> 1` lifts `XOR` `Phi_4` by `>= +20%` and `<= 0%` on `MAJ`, `OR` | `XOR +2.05%` (`0.035801 -> 0.036533`), `OR +11.59%` (`0.014136 -> 0.015774`), `AND +0.93%`, `MAJ -8.53%` |
| **H5** | **REFUTED** | Monotonic drop to `< 50%` by `p = 0.5` for all 4 rules; `v = 1` rescues `P(A_official)` by `>= +10 pp` | `AND` (`53.3%`) & `XOR` (`100.0%`) stay `>= 50%` at `p = 0.5`; `v = 1` **reduces** `P(A_official)` by **`-17.71 pp`** on average |
| **H6** | **SUPPORTED** | At `p = 1`, `v: 0 -> 1` changes `Phi_4` & `P(A_official)` by `0.0`; `eps = 0` has `StateUnreachableError`, `eps = 0.05` has `0` | Exact `0.0` delta at `p = 1`; `6,765` unreachable errors at `eps = 0.0` vs. `0` at `eps = 0.05` |

---

## Controls Verification (C1–C3)

- **C1 (TPM, Symmetry, Connectivity Exactness): PASS** — `300/300` valid TPMs (`0` NaN/Inf, `0` out-of-range probabilities), exact boundary triad isomorphism (`max_diff = 0.0`), `0` connectivity matrix mismatches.
- **C2 (Node-Relabeling Invariance): PASS** — `16` coupled networks x `16` states = `256` checks under permutation `(0,1,2,3) -> (2,0,3,1)`: **`0/256`** clamped `max(0, sia.phi)` asymmetries (`max_clamped_diff = 2.14e-16`). Separately logged `128/256` raw unclamped `sia.phi` asymmetries (`max_raw_diff = 1.173857` bits) under PyPhi audit `D2`.
- **C3 (Null Independence & PyPhi Read-Only Integrity): PASS** — Independent 4-node network yields `max_phi = 0.000000` across all `176` state-subset checks. SHA-256 verification before and after execution confirms **`0/77`** files modified in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`.

---

## Detailed Quantitative Results (`eps = 0.05`)

### Winning Integration (`Phi_win`), Full-System Integration (`Phi_4`), and Official AI Inclusion (`P(A_off)`)

| Rule | `p_shadow` | `Phi_4 (v=0)` | `Phi_4 (v=1)` | `Phi_win (v=0)` | `Phi_win (v=1)` | `P(A_off) (v=0)` | `P(A_off) (v=1)` | `P(A_sh) (v=0)` | Top Complex (`v=0`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **XOR** | 0.00 | 0.000000 | 0.000000 | 0.688776 | 0.355148 | 100.0% | 100.0% | 0.0% | `{H,A_official,O}` (8/16) |
| **XOR** | 0.25 | 0.006721 | 0.020698 | 0.309667 | 0.354028 | 100.0% | 37.5% | 0.0% | `{H,A_official,O}` (8/16) |
| **XOR** | 0.50 | **0.089660** | 0.066115 | 0.130789 | 0.209538 | 100.0% | 62.5% | 50.0% | `NONE` (12/16), 4-node (2/16) |
| **XOR** | 0.75 | 0.027154 | 0.048938 | 0.239794 | 0.451871 | 0.0% | 0.0% | 100.0% | `{H,A_shadow,O}` (8/16) |
| **XOR** | 1.00 | 0.000000 | 0.000000 | 0.688776 | 0.827145 | 0.0% | 0.0% | 100.0% | `{H,A_shadow,O}` (8/16) |
| **AND** | 0.00 | 0.000000 | 0.000000 | 0.711553 | 0.498768 | 71.4% | 36.4% | 0.0% | `{H,A_official}` (6/16) |
| **AND** | 0.25 | 0.000000 | 0.000000 | 0.393854 | 0.305109 | 60.0% | 26.7% | 0.0% | `{H,O}` (6/16) |
| **AND** | 0.50 | **0.020896** | 0.020896 | 0.317392 | 0.306491 | 53.3% | 33.3% | 20.0% | `{H,O}` (6/16) |
| **AND** | 0.75 | 0.013612 | 0.014129 | 0.417618 | 0.398048 | 0.0% | 0.0% | 60.0% | `{H,O}` (6/16) |
| **AND** | 1.00 | 0.000000 | 0.000000 | 0.818347 | 0.764411 | 0.0% | 0.0% | 71.4% | `{H,A_shadow}` (5/16) |
| **OR** | 0.00 | 0.000000 | 0.000000 | 0.711553 | 0.498768 | 71.4% | 36.4% | 0.0% | `{H,A_official}` (6/16) |
| **OR** | 0.25 | 0.010507 | 0.014363 | 0.367943 | 0.301444 | 46.7% | 13.3% | 0.0% | `{H,O}` (8/16) |
| **OR** | 0.50 | 0.025317 | **0.030486** | 0.300860 | 0.297515 | 40.0% | 26.7% | 0.0% | `{H,O}` (9/16) |
| **OR** | 0.75 | 0.013590 | 0.014291 | 0.333344 | 0.339182 | 0.0% | 0.0% | 40.0% | `{H,O}` (9/16) |
| **OR** | 1.00 | 0.000000 | 0.000000 | 0.818347 | 0.764411 | 0.0% | 0.0% | 71.4% | `{H,A_shadow}` (5/16) |
| **MAJ** | 0.00 | 0.000000 | 0.000000 | 0.366019 | 0.299540 | 75.0% | 25.0% | 0.0% | `{H,A_official,O}` (4/16) |
| **MAJ** | 0.25 | 0.003201 | 0.003018 | 0.311694 | 0.314235 | 0.0% | 0.0% | 0.0% | `{H,O}` (16/16) |
| **MAJ** | 0.50 | **0.014509** | 0.013217 | 0.333160 | 0.334609 | 0.0% | 0.0% | 0.0% | `{H,O}` (16/16) |
| **MAJ** | 0.75 | 0.007082 | 0.006246 | 0.312997 | 0.326948 | 0.0% | 0.0% | 12.5% | `{H,O}` (14/16) |
| **MAJ** | 1.00 | 0.000000 | 0.000000 | 0.380875 | 0.373062 | 0.0% | 0.0% | 75.0% | `{H,A_shadow}` (6/16) |

### Mechanistic Interpretation
- **Why partial shadow adoption fractures integration:** When `H` and `O` split their reliance 50/50 between `A_official` and `A_shadow`, neither AI channel carries decisive causal weight, while `H` and `O` retain their direct reciprocal link. Consequently, the winning complex collapses onto the human-outcome dyad `{H, O}` (16/16 states under `MAJ`, 9/16 under `OR`, 6/16 under `AND`) or vanishes completely (`12/16` states `NONE` under `XOR`), with full 4-node wins occurring in only `2/16` states at the single peak `(XOR, p=0.5, v=0.0, eps=0.05)` (`mean Phi_4 = 0.089660` bits).
- **Why read-only audit visibility backfires on `A_official`:** Increasing `v` adds an incoming edge `A_shadow -> A_official` into `A_official`'s logic gate. Because `A_official` now conditions its state on three inputs `(H, O, A_shadow)` rather than two `(H, O)`, its sensitivity to `H` and `O` is diluted, lowering the cost of partitioning `A_official` away from the core complex. Audit visibility without restoring `A_official`'s outgoing operational authority (`1 - p_shadow`) therefore weakens rather than strengthens institutional integration.

---

## PyPhi 4.0 Upstream Defect Audit

All findings were verified strictly read-only against `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (`0/77` files modified) and logged in [`pyphi_audit.json`](pyphi_audit.json):

| ID | Defect | Source Location | Study / Reproducer Observation |
|---|---|---|---|
| **D1** | Negative raw `sia.phi` returned unclamped | `pyphi/new_big_phi/__init__.py` | **`7,470`** negative raw `sia.phi` values across the 300-network sweep; minimum **`-3.228819`** bits. |
| **D2** | Raw `sia.phi` node-relabeling asymmetry | `pyphi/new_big_phi/__init__.py` | **`128 / 256` (50.0%)** state checks in C2 differ on raw `sia.phi` (max **`1.173857`** bits) vs. `0 / 256` on clamped `max(0, sia.phi)` (max `2.14e-16`). |
| **D3** | `StateUnreachableError` message doubling on `pickle` | `pyphi/exceptions.py:13-19` | `__init__(self, state)` formats `state` into `super().__init__(msg)`, so unpickling passes the already-formatted string back as `state`, yielding `"The state The state (0, 0, 1, 0) cannot be reached... cannot be reached..."`. `6,765` live `StateUnreachableError`s raised at `eps = 0.0`. |
| **D4** | `VALIDATE_SUBSYSTEM_STATES = False` bypassed by `_backward_tpm` | `pyphi/subsystem.py:110-113`, `pyphi/tpm.py:698-699` | Even with `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False`, `Subsystem()` calls `_backward_tpm()`, which unconditionally raises `StateUnreachableError` when `normalization == 0.0`. |
| **D5** | `_cut_matrices(4, symmetric=True)` returns asymmetric matrices | `pyphi/partition.py:721-745` | **`32 / 63` (50.8%)** returned matrices satisfy `m != m.T` because `np.triu_indices` and `np.tril_indices` enumerate off-diagonal entries in different transpose orders. |
| **D6** | `NullSystemIrreducibilityAnalysis().to_json()` crashes | `pyphi/new_big_phi/__init__.py:159-165` | Raises `KeyError: '_ties'` because `NullSystemIrreducibilityAnalysis` does not set `_ties` before `del dct["_ties"]`. |
| **D7** | `jsonify.dumps(sia)` emits tie-serialization warnings | `pyphi/jsonify.py:186-188` | Emits **`7`** `PyPhiWarning` tie-dropping warnings on a single `sia` serialization. |
| **D8** | `copy.deepcopy(Subsystem)` strips `ExplicitTPM` | `pyphi/subsystem.py`, `pyphi/tpm.py` | `sia(copy.deepcopy(sub))` crashes with `AttributeError: 'numpy.ndarray' object has no attribute 'marginalize_out'`. |
| **D9** | Dead-code `GENERAL` partition filter | `pyphi/new_big_phi/__init__.py:350-352` | `if partitions == "GENERAL":` sits inside `if partitions is None:`, making `is_disconnecting_partition` unreachable dead code. |

### Environment Disclosure
- `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is an unused compatibility stub present in the shared virtual environment; it is not imported or invoked by any computation in this study.

---

## Artifacts
- `studies/shadow_ai_bypass_channel_n4/hypotheses.md` — Pre-registered hypotheses (Commit 1)
- `studies/shadow_ai_bypass_channel_n4/study.py` — Reproducible exact IIT 4.0 study & `--quick` CI script
- `studies/shadow_ai_bypass_channel_n4/results.json` — Full 300-network JSON results & hypothesis scores
- `studies/shadow_ai_bypass_channel_n4/results.csv` — Tabular 300-row summary
- `studies/shadow_ai_bypass_channel_n4/pyphi_audit.json` — Upstream PyPhi 4.0 defect audit log
- `substack/experiments/shadow-ai-bypass-channel-n4.md` — Plain-language Substack write-up
