# Findings — PyPhi 4.0 Upstream Audit: `network`, `node`, `connectivity`, `convert`, `validate`, `timescale`, and `utils`

**Date:** 2026-12-18
**Study:** `studies/pyphi_network_validate_convert_timescale_audit/`
**Target:** Installed PyPhi 4.0 (`b78d0e342`) at `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (77 `.py` files; **0 modified on disk**, verified by SHA-256 before and after).
**Runtime:** `2.398 s` (deterministic).
**Environment disclosure:** `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` is an unused minimal stub in the virtualenv and is never invoked by any probe or `sia()` evaluation in this study.

---

## Executive Summary

Across 7 previously unaudited core PyPhi 4.0 modules (`network.py`, `node.py`, `connectivity.py`, `convert.py`, `validate.py`, `timescale.py`, and `utils.py`), **11/11 pre-registered upstream defects (`PYPHI-NVCT-01` through `PYPHI-NVCT-11`) reproduced deterministically across 117/117 structured baseline probes**:

- **Baseline reproduction:** `117/117` probes failed as predicted on unmodified PyPhi 4.0 (`11/11` defects).
- **Reversible in-memory patch verification:** `117/117` probes passed under each individual defect patch (`patch_nvct_01`..`patch_nvct_11`) and `117/117` passed under `all_patches()`.
- **Controls (3/3 passed):**
  - **C1 (Disk Immutability):** `0/77` files under `site-packages/pyphi/` modified (exact SHA-256 match before and after).
  - **C2 (Reversible Teardown):** `0/42` patched attributes differed from their original object/descriptor identity after exiting `all_patches()`, and sentinel baseline defects continued to reproduce.
  - **C3 (Canonical Exact `sia()` Invariance):** Across `45` reachable states over 9 canonical 2-node and 3-node networks (deterministic and stochastic, `cm=None` and explicit integer CMs), `pyphi.new_big_phi.sia()` under `all_patches()` matched baseline PyPhi 4.0 with `max |ΔΦ| = 0.000000` bits and `45/45` identical partitions.

---

## Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Empirical Evidence |
|---|---|---|
| **H1 (Full Baseline Reproduction)** | **SUPPORTED** | `11/11` defects and `117/117` (`>= 90`) baseline probes reproduced deterministically. |
| **H2 (Timescale & Overflow Severity)** | **SUPPORTED** | `PYPHI-NVCT-01`: `15/15` probes reproduced; `timescale.sparse()` inverted on `8/8` dense/sparse matrices, warned on `0×0`, dispatched 100%-dense TPM to `sparse_time`, and `run_cm(ones_4x4_int, t)` overflowed `int64` to all zeros at `t = 33, 40, 64, 100`. |
| **H3 (Hash–Equality & Comparison Contracts)** | **SUPPORTED** | `PYPHI-NVCT-02` (`13/13`) and `PYPHI-NVCT-04` (`11/11`): `Network` with `cm=None` vs `int64` ones had `eq=True` and `hash_eq=False` (`set_len=2`); `np_hashable` failed across `int/float/uint8/bool` and `+0.0/-0.0`; `Node.__eq__/__lt__` raised `AttributeError` on non-`Node` comparisons; `generate_nodes` raised `IndexError` on subset labels. |
| **H4 (Validation & Conversion Silent Corruption)** | **SUPPORTED** | `PYPHI-NVCT-06` (`13/13`), `PYPHI-NVCT-07` (`8/8`), `PYPHI-NVCT-08` (`10/10`), `PYPHI-NVCT-09` (`6/6`): `validate.connectivity_matrix` accepted 1D/non-square/3D empty arrays; `validate.time_scale` accepted `True`, `np.bool_(True)`, and `np.float32(1.5)`; `validate.coarse_grain` accepted overlapping, empty, and 3-tuple groupings; `be2le_state_by_state` corrupted `3×3` matrices; `sbs2sbn(sbn2sbs(rect))` failed on `4/4` rectangular TPMs and drifted on `4/4` stochastic 3-node networks. |
| **H5 (Reversible In-Memory Patch Resolution)** | **SUPPORTED** | `117/117` probes passed individually and under `all_patches()`; C2 teardown verified `0/42` descriptor mismatches. |
| **H6 (Exact IIT 4.0 `sia()` Invariance)** | **SUPPORTED** | `45/45` canonical `sia()` evaluations matched with `max |ΔΦ| = 0.000000` bits and `45/45` identical cuts. |

---

## Defect & Patch Verification Matrix

| Defect ID | Severity | Module & Lines | Baseline Fail | Indiv. Patch Pass | `all_patches()` Pass | Root Cause |
|---|---|---|---:|---:|---:|---|
| `PYPHI-NVCT-01` | **Critical** | `pyphi/timescale.py:10-54` | 15/15 | 15/15 | 15/15 | Inverted `>` in `sparse()`, `0/0` warning, `run_tpm` checks SBN instead of SBS and skips `time_scale` validation, `run_cm` overflows `int64` to all zeros at `t >= 33` on `4×4` complete CM. |
| `PYPHI-NVCT-02` | **High** | `pyphi/network.py:98-106,170-185`, `pyphi/utils.py:75-99` | 13/13 | 13/13 | 13/13 | `Network._build_cm(None)` uses `float64` while explicit CMs use `int64`; `np_hash` hashes raw dtype bytes while `__eq__` uses `np.array_equal`, violating `a == b => hash(a) == hash(b)`; `np_hashable.__eq__` lacks `isinstance` guard. |
| `PYPHI-NVCT-03` | **High** | `pyphi/network.py:196-200` | 4/4 | 4/4 | 4/4 | `Network.from_json` mutates caller's dict via `del json_dict["size"]`, fails without `"size"`, and hardcodes `Network(...)` instead of `cls(...)`. |
| `PYPHI-NVCT-04` | **High** | `pyphi/node.py:147-170,181-205` | 11/11 | 11/11 | 11/11 | `Node.__eq__/__lt__` raise `AttributeError` on non-`Node` comparisons; `generate_nodes(..., indices=(1,2), node_labels=None)` raises `IndexError` on `.label`. |
| `PYPHI-NVCT-05` | **High** | `pyphi/connectivity.py:11-238` | 13/13 | 13/13 | 13/13 | `block_cm` falsely marks irreducible `1×k`/`k×1` full matrices as reducible (4/680 mismatches across `1×2..3×3`); 8 `ArrayLike`-typed functions crash on Python list-of-lists. |
| `PYPHI-NVCT-06` | **High** | `pyphi/convert.py:20-39,54-94,146-170` | 13/13 | 13/13 | 13/13 | `state2{be,le}_index(())` raises `ValueError`; `reverse_bits` silently overflows when `i >= 2**n` and gives cryptic `'1b'` error on `i < 0`; `be2le_state_by_state` corrupts non-power-of-2 matrices and crashes on rectangular `2^m × 2^n`. |
| `PYPHI-NVCT-07` | **High** | `pyphi/convert.py:218-275` | 8/8 | 8/8 | 8/8 | `sbs2sbn` assumes square `(2^N, 2^N)` input, crashing/truncating on rectangular `sbn2sbs` outputs, and introduces `~1e-16` drift that mutates `ExplicitTPM.infer_cm()`. |
| `PYPHI-NVCT-08` | **High** | `pyphi/validate.py:54-65,155-158` | 10/10 | 10/10 | 10/10 | `validate.connectivity_matrix` skips `ndim`/square checks when `cm.size == 0`; `validate.time_scale` accepts `bool`/`np.bool_` and `np.float32`, and raises `TypeError` on strings. |
| `PYPHI-NVCT-09` | **High** | `pyphi/validate.py:174-189` | 6/6 | 6/6 | 6/6 | `validate.coarse_grain` silently accepts overlapping OFF/ON state groupings, empty groups, and groupings with `len(group) != 2`. |
| `PYPHI-NVCT-10` | **Medium** | `pyphi/utils.py:111-120,129-183` | 9/9 | 9/9 | 9/9 | `is_nonpositive` ignores `config.PRECISION` (dead zone where both `is_positive` and `is_nonpositive` are `False`); `comb_indices(n, 0)` crashes with `ValueError`; `combs(a, 0)` returns 1D `(0,)` instead of `(1, 0)`. |
| `PYPHI-NVCT-11` | **Medium** | `pyphi/utils.py:186-237,339-350,360-415` | 15/15 | 15/15 | 15/15 | `all_same`/`all_extrema` crash on Python sequences (`list`/`tuple`/`ndarray`); `powerset(min_size=None)` crashes; `assume_integer(np.float32(1.5))` silently truncates; `enforce_integer` accepts `bool` and prints `"positive"` for negative `min`. |

---

## Ranked Upstream PyPhi 4.0 PR Candidates

1. **PR Candidate 1 (Critical) — Fix `pyphi/timescale.py` (`PYPHI-NVCT-01`):** Flip `>` to `<` in `sparse()`, guard empty matrices, pass `sbs_tpm` to `sparse()` in `run_tpm()`, validate `time_scale`, and replace raw integer `matrix_power` in `run_cm()` with boolean binary exponentiation to eliminate silent `int64` overflow.
2. **PR Candidate 2 (High) — Fix `Network` and `utils.np_hash`/`np_hashable` hash–equality & JSON deserialization (`PYPHI-NVCT-02`, `PYPHI-NVCT-03`):** Canonicalize numeric arrays (dtype + `-0.0 -> +0.0` + shape) in `np_hash`, default `_build_cm(None)` to integer ones, guard `np_hashable.__eq__`, and make `Network.from_json` non-mutating and subclass-safe.
3. **PR Candidate 3 (High) — Harden `pyphi/validate.py` (`PYPHI-NVCT-08`, `PYPHI-NVCT-09`):** Check `ndim == 2` and squareness before `cm.size == 0` in `connectivity_matrix`, enforce strict non-bool integer check in `time_scale`, and enforce binary, non-empty, disjoint state groupings in `coarse_grain`.
4. **PR Candidate 4 (High) — Fix `pyphi/convert.py` rectangular & edge-case conversions (`PYPHI-NVCT-06`, `PYPHI-NVCT-07`):** Support empty state `()` in `state2{be,le}_index`, validate bounds in `reverse_bits`, validate power-of-2 shapes and support rectangular `(2^m, 2^n)` matrices in `be2le_state_by_state` and `sbs2sbn`, and eliminate `~1e-16` round-trip drift.
5. **PR Candidate 5 (High) — Fix `pyphi/connectivity.py` and `pyphi/node.py` (`PYPHI-NVCT-04`, `PYPHI-NVCT-05`):** Fix `block_cm` on `1×k`/`k×1` matrices, coerce `ArrayLike` inputs with `np.asarray`, add `isinstance(other, Node)` guards to `Node.__eq__/__lt__`, and size default `NodeLabels` in `generate_nodes` to cover subsystem indices.
6. **PR Candidate 6 (Medium) — Fix `pyphi/utils.py` edge cases (`PYPHI-NVCT-10`, `PYPHI-NVCT-11`):** Align `is_nonpositive` with `is_positive`, return shape `(1, 0)` in `comb_indices(n, 0)` and `combs(a, 0)`, wrap `iter(seq)` in `all_same`/`all_extrema`, handle `min_size=None` in `powerset`, check `np.floating` in `assume_integer`, and reject `bool` / fix error message in `enforce_integer`.

---

## Artifacts

- `hypotheses.md` — Pre-registered hypotheses (H1–H6), controls (C1–C3), and defect catalogue.
- `patches.py` — 11 reversible in-memory context-manager patches and `all_patches()`.
- `study.py` — Deterministic audit harness (`python -m studies.pyphi_network_validate_convert_timescale_audit.study`).
- `results/summary.json`, `results/pyphi_audit.json`, `results/probe_matrix.csv`, `results/patch_verification.csv`, `results/canonical_sia_invariance.csv`.
