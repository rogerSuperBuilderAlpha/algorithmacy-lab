# Findings: Peer-to-Peer Community Microgrid Trading Consortium (n = 5)

**Study slug**: `algorithmic_decentralized_energy_microgrid_n5`  
**Branch**: `study/dec18-microgrid-peer-n5`  
**Instrument**: Exact IIT-4.0 via `/workspace/obgs-venv/bin/python`, PyPhi pinned at `b78d0e342` (`pyphi 1.2.1.dev1470+gb78d0e342`), `PRECISION = 13`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PARALLEL = False` (`--jobs 2` cell-level multiprocessing).  
**PyPhi integrity**: Verified unmodified before and after (`77` `pyphi/**/*.py` files, SHA-256 `cefe174c4b2a5828138a52d5a1f3d8bd39575ba248944625003c5bbd7a970b52`). Unused `graphillion` stub in site-packages is disclosed; whole-system `sia` does not call `graphillion`.  
**Scale & runtime**: `39` exact `n = 5` systems (`27` main + `6` C1 `U`-decoupled + `6` C3 `eps = 0.50` collapse), `11,232` exact `sia` calls, `119.24 s` wall time (`--quick` runs `8` systems, `1,824` exact `sia` calls in `19.67 s`).

## 1. Control Verdicts (3/3 PASS)

| Control | Scope | Result | Key Metric |
|---|---|---|---|
| **C1 (`U`-decoupled)** | 6 systems (192 states) | **PASS** | `max_phi5_clamped = 0.0`, `max_U_inclusion = 0.0%` |
| **C2 (`P1 <-> P2` mirror symmetry)** | 27 main systems | **PASS** (model) | `max |TPM - swap(TPM)| = 0.0`, `cm == swap(cm)` on 27/27; `0/1,653` positive `sia.phi` breaks, **`340/1,263` negative `sia.phi` breaks** (up to `1.913824` bits) logged in PyPhi audit |
| **C3 (`eps = 0.50` collapse)** | 6 systems (192 states) | **PASS** | `max_phi5_clamped = 0.0`, `0` positive states |

## 2. Pre-Registered Hypothesis Verdicts (5/6 SUPPORTED, 1/6 REFUTED)

- **H1 (Opaque Market-Storage Capture) — SUPPORTED**: At `(m = 1.0, b = 0.0)`, the algorithmic-storage core `{M, S}` is the unique winning complex on `100.0%` (`32/32`) of positive states across all three rules (`AND`, `XOR`, `MAJ`), while `P1`, `P2`, and `U` each drop to `0.0%` inclusion.
- **H2 (Bilateral Peer-to-Peer Bypass Dyad under Opacity) — SUPPORTED**: At `(m = 1.0, b = 1.0)`, unique 5-node wins are `0.0%` across all three rules; prosumer inclusion recovers to `100.0%` for both `P1` and `P2` via the `{P1, P2}` bypass dyad (exact 2-way tie `{P1, P2} | {M, S}` on `32/32` = `100.0%` of states across all three rules), while `U` stays at `0.0%`.
- **H3 (Intermediate P2P Split vs. Consortium Re-integration) — REFUTED**: At `m = 0.5`, raising `b` from `0.0` to `1.0` collapses clamped `Phi_5` to `0.0` under `AND` (`0.004787 -> 0.000000`) and `XOR` (`0.011383 -> 0.000000`) and produces `0.0%` unique 5-node wins across all three rules (with `{P1, P2}` capturing `100.0%` of states uniquely at `(0.5, 1.0)`), **but** fails the strict-decrease clause under `MAJ` because `MAJ` already has `mean Phi_5 = 0.000000` at `b = 0.0` (and across all 9 `MAJ` main cells).
- **H4 (Logic-Rule Ordering of Whole-System Integration) — SUPPORTED**: Across the 27 main cells (`eps = 0.05`), mean clamped `Phi_5` strictly orders `XOR` (`0.019131`) > `AND` (`0.007374`) > `MAJ` (`0.000000`) bits.
- **H5 (Utility Regulator Exclusion under Opacity) — SUPPORTED**: At the transparent baseline `(m = 0.0, b = 0.0)`, `U` has strictly positive winning-complex inclusion under 2 of 3 rules (`MAJ`: `19.05%`, `AND`: `11.76%`, `XOR`: `0.00%`), and drops to `0.0%` at `m = 1.0` for every `b in {0.0, 0.5, 1.0}` and every rule.
- **H6 (PyPhi 4.0 Upstream Audit) — SUPPORTED**: `6/7` probes empirically reproduced upstream PyPhi 4.0 issues (bar: `>= 4`), logged with `file:line`, metrics, and minimal reproducers in `results/pyphi_audit.json`.

## 3. Main Sweep Summary (27 Systems, `eps = 0.05`)

| Rule | `m` | `b` | Mean `Phi_5` | Pos States | Unique `{M,S}` | `{P1,P2}` Win/Tie | Ties | `P1`% | `P2`% | `M`% | `S`% | `U`% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AND | 0.0 | 0.0 | 0.024402 | 17/32 | 5.9% | 0.0% | 3 | 52.9% | 52.9% | 35.3% | 76.5% | 11.8% |
| AND | 0.0 | 0.5 | 0.030623 | 32/32 | 0.0% | 81.3% | 2 | 90.6% | 90.6% | 12.5% | 15.6% | 3.1% |
| AND | 0.0 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| AND | 0.5 | 0.0 | 0.004787 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| AND | 0.5 | 0.5 | 0.006558 | 32/32 | 34.4% | 65.6% | 9 | 65.6% | 65.6% | 62.5% | 62.5% | 0.0% |
| AND | 0.5 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| AND | 1.0 | 0.0 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| AND | 1.0 | 0.5 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| AND | 1.0 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 32 | 100.0% | 100.0% | 100.0% | 100.0% | 0.0% |
| XOR | 0.0 | 0.0 | 0.104449 | 16/32 | 0.0% | 0.0% | 0 | 100.0% | 100.0% | 100.0% | 100.0% | 0.0% |
| XOR | 0.0 | 0.5 | 0.037482 | 32/32 | 0.0% | 37.5% | 0 | 37.5% | 37.5% | 62.5% | 62.5% | 62.5% |
| XOR | 0.0 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| XOR | 0.5 | 0.0 | 0.011383 | 24/32 | 33.3% | 0.0% | 0 | 16.7% | 16.7% | 83.3% | 50.0% | 50.0% |
| XOR | 0.5 | 0.5 | 0.018860 | 32/32 | 12.5% | 87.5% | 0 | 87.5% | 87.5% | 12.5% | 12.5% | 0.0% |
| XOR | 0.5 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| XOR | 1.0 | 0.0 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| XOR | 1.0 | 0.5 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| XOR | 1.0 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 32 | 100.0% | 100.0% | 100.0% | 100.0% | 0.0% |
| MAJ | 0.0 | 0.0 | 0.000000 | 21/32 | 9.5% | 0.0% | 3 | 52.4% | 52.4% | 57.1% | 66.7% | 19.0% |
| MAJ | 0.0 | 0.5 | 0.000000 | 32/32 | 6.3% | 81.3% | 0 | 81.3% | 81.3% | 18.8% | 6.3% | 12.5% |
| MAJ | 0.0 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| MAJ | 0.5 | 0.0 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| MAJ | 0.5 | 0.5 | 0.000000 | 32/32 | 56.3% | 43.8% | 2 | 43.8% | 43.8% | 62.5% | 62.5% | 0.0% |
| MAJ | 0.5 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 0 | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| MAJ | 1.0 | 0.0 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| MAJ | 1.0 | 0.5 | 0.000000 | 32/32 | 100.0% | 0.0% | 0 | 0.0% | 0.0% | 100.0% | 100.0% | 0.0% |
| MAJ | 1.0 | 1.0 | 0.000000 | 32/32 | 0.0% | 100.0% | 32 | 100.0% | 100.0% | 100.0% | 100.0% | 0.0% |

Note: Unique 5-node winning complexes were `0.0%` across all 27 main cells—even at `(m = 0.0, b = 0.0)`, smaller feedback cores (e.g., `{P1, P2, M, S}` under `XOR`) out-integrate the full 5-node consortium.

## 4. PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`, 6/7 Reproduced)

1. **`PYPHI-MG5-01` (High, `pyphi/new_big_phi/__init__.py:297-413`)**: Across 27 exact `P1 <-> P2` mirror-symmetric `n = 5` networks, positive `sia.phi` was invariant (`0/1,653` breaks), but `sia()` returned **`1,933` negative `sia.phi` values** (down to `-1.913824` bits) with **`340/1,263` mirror-symmetry breaks** (up to `1.913824` bits) caused by early exit on the first non-positive partition in index order.
2. **`PYPHI-MG5-02` (Medium, `pyphi/new_big_phi/__init__.py:578-582`)**: `maximal_complex()` flips winners on **`16/16` (`100%`)** states of `(AND, m = 1.0, b = 1.0)` under node relabeling `[P1, P2, M, S, U] -> [M, S, P1, P2, U]`, displays directional `P1` vs `P2` tie-breaking bias (`1` `P1`-only vs `7` `P2`-only wins across `115` tied states in the main sweep), and returns size-1 singleton complexes on `8` tied states.
3. **`PYPHI-MG5-03` (High, `pyphi/network.py:58-75`)**: Passing `cm=None` on sparse `(XOR, m = 1.0, b = 0.0)` causes a **`50.93x` slowdown** (`0.2752 s` vs `0.0054 s` over 8 states) and a **`0.712035`-bit `|Delta Phi|`** drift.
4. **`PYPHI-MG5-04` (High, `pyphi/tpm.py:478-488`)**: `state_by_node2state_by_state -> state_by_state2state_by_node` round-trip drift (`2.22e-16`) causes `ExplicitTPM.infer_cm()` to mutate **all `27/27` main networks**, injecting **`321` false edges**.
5. **`PYPHI-MG5-06` (High, `pyphi/tpm.py:478-488`)**: A `1e-12` ghost-edge perturbation inflates `infer_cm()` from `7` to `25` edges (complete graph) and causes a **`59.78x` slowdown** (`0.2635 s` vs `0.0044 s` over 6 states).
6. **`PYPHI-MG5-07` (Medium, `pyphi/tpm.py:329-347`)**: `ExplicitTPM(tpm_32x5).conditionally_independent()` raises `ValueError: operands could not be broadcast together with shapes (32,5) (2,2,2,2,2,5)` on valid 2D SBN TPMs.
7. **`PYPHI-MG5-05` (Info, not reproduced)**: `PRECISION = 6` matched `PRECISION = 13` on `32/32` probed states (`0` diffs `> 1e-6`, `0` sign flips) when using clean exact connectivity matrices.

## 5. Reproduction

```bash
python -m org_frontier.studies.algorithmic_decentralized_energy_microgrid_n5.study --quick --jobs 2
python -m org_frontier.studies.algorithmic_decentralized_energy_microgrid_n5.study --jobs 2
```
