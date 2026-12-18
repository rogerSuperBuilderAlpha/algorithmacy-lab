# Findings: PyPhi 4.0 Validation, Partition, and Subsystem Upstream Audit

**Study:** `pyphi_validation_partition_audit`  
**Date:** 2026-12-18  
**Target Package:** PyPhi 4.0 (installed at `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, pinned commit `b78d0e342`, 77 `.py` files)  
**Audit Script:** `org_frontier/studies/pyphi_validation_partition_audit/run_audit.py`  
**Data Artifacts:** `results/summary.json`, `results/pyphi_audit.json`  
**Full Run Runtime:** `131.89 s` (`--quick` CI mode: `34.56 s`)

---

## Executive Summary

We audited four core PyPhi 4.0 modules—`validate.py`, `partition.py`, `subsystem.py` / `exceptions.py`, and `new_big_phi/__init__.py`—and verified reversible, in-memory candidate fixes via an `all_patches()` context manager with **zero on-disk edits** to PyPhi (`0/77` `.py` files modified, verified by SHA-256).

- **Pre-registered defects:** **8 / 9 reproduced** (`D1–D4, D6–D9`), **6 / 9 fixed cleanly in-memory** (`D1–D4, D6–D7`), **1 / 9 honestly falsified** (`D5`: NumPy 1-tuple indexing does not crash on singleton `node_indices >= 1`), and **2 / 9 logged as upstream IIT 4.0 / GID & tie-breaking design issues** (`D8, D9`) rather than silently altering GID semantics.
- **Bonus empirical discovery (`D10`):** `copy.deepcopy(subsystem)` silently corrupts `subsystem.network.tpm` from `ExplicitTPM` into a raw `numpy.ndarray`, causing subsequent `sia(copy.deepcopy(subsystem))` to crash with `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'` (whereas `pickle.loads(pickle.dumps(subsystem))` succeeds and preserves `Φ` to `< 1e-12`).
- **Controls (C1–C3):**
  - **C1 (Canonical unaffected control invariance):** Faithful triad `[x1, x0&x2, x1]` achieves `max_phi = 2.000000` and `max |ΔΦ| = 0.000000` across all 10 control evaluations (unpatched vs `all_patches()`) -> **PASS**.
  - **C2 (Strict patch reversibility):** Every monkey-patched symbol restores to its exact original object identity on `all_patches()` exit -> **PASS**.
  - **C3 (On-disk immutability):** `0 / 77` files under `site-packages/pyphi/**/*.py` modified -> **PASS**.

### Environment Disclosure: Unused `graphillion.py` Stub
The Python environment (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`) contains a minimal stub for `graphillion.setset` because the C-extension `graphillion` could not be built on this Linux box. `graphillion.setset` is imported only by `pyphi/combinatorics.py:9` and `pyphi/relations.py:9` (relations/combinatorics code paths); none of the whole-system `sia()`, `maximal_complex()`, `Subsystem`, `validate`, or `partition` code paths audited here invoke `setset`.

---

## Hypothesis Verdicts

| Hypothesis | Verdict | Empirical Evidence (`results/pyphi_audit.json`) |
|---|---|---|
| **H1** (`validate.py:121-132` false-unreachable on bijective TPMs) | **PARTIALLY SUPPORTED** (spurious errors strongly confirmed; MC distortion depends on proper-subset dominance) | **2,052 / 5,200 (39.5%)** proper-subset evaluations across 14 strictly bijective maps (`n = 3, 4, 5`) spuriously raised `StateUnreachableError` (up to **58.3%** on `cyclic_shift_n5`). In-memory fix reduced spurious errors to **0 / 5,200** while still catching **3 / 3 (100%)** genuinely unreachable states on the non-bijective `AND` control. On these 14 full-CM bijective maps, `maximal_complex()` `Φ` distortion was `0 / 128` because full systems dominated or reachable subsets tied; distortion occurs specifically when a rejected proper subset has strictly higher `Φ` than the full system (as in PR #1694). |
| **H2** (`partition.py` `_cut_matrices(symmetric=True)` & `k_partitions`) | **SUPPORTED** | `_cut_matrices(n, symmetric=True)` produced **0%** asymmetric matrices at `n = 2, 3`, but **32 / 63 (50.8%)** asymmetric at `n = 4` and **992 / 1,023 (97.0%)** asymmetric at `n = 5` (identical asymmetry rates in `general_bidirectional`). `k_partitions` failed **15 / 36** `(n, k)` test cases for `k > n`, yielding bogus empty-part partitions. In-memory patch reduced both to **0** failures. |
| **H3** (`exceptions.py:13-19` & `subsystem.py` edge cases) | **SUPPORTED** (+ bonus `D10`) | `StateUnreachableError((0, 1, 0))` doubled its formatted message on every `pickle` and `copy.deepcopy` round-trip (note: `e.state` stayed `tuple` in Python 3.13 only because `BaseException.__setstate__` restored `__dict__`, while `args[0]` and `str(e)` doubled recursively!). Adding `__reduce__` made pickle & deepcopy idempotent. Bonus bug `D10`: `sia(copy.deepcopy(sub))` crashed with `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'`. |
| **H4** (`new_big_phi/__init__.py` bugs, negative `sia.phi`, relabeling) | **3/4 SUPPORTED, 1/4 REFUTED** | **H4.1 (D5) REFUTED:** `0 / 6` singleton subsystems crashed at line 339 (NumPy 1-tuple indexing `cm[(i,)][(i,)]` evaluates to `cm[i, i]`). **H4.2 (D6) SUPPORTED:** `sia(..., partition_scheme="GENERAL")` dead-code `if partitions == "GENERAL":` evaluated non-disconnecting cuts and returned a still-strongly-connected MIP (`unpatched_mip_is_still_strongly_connected = True` -> `False` patched). **H4.3 (D7) SUPPORTED:** `maximal_complex()` returned `NullPhiStructure` lacking `.node_indices` (`AttributeError`) -> patched returns `NullSystemIrreducibilityAnalysis`. **H4.4 (D8 & D9) SUPPORTED:** **10 / 428** negative raw `sia.phi` values (min `-0.372084` on `NOISY_MAJ`); **3 / 226** relabeling asymmetries (max `0.805012` bits raw and clamped on heterogeneous `XOR,MAJ,XOR,MAJ` `n = 4`, toggling `Φ = 0.805012` to `0.000000`). |
| **H5** (Controls C1–C3) | **SUPPORTED** | C1 `max |ΔΦ| = 0.0`, C2 exact object restoration, C3 `0 / 77` on-disk files modified. |

---

## Detailed Module Findings

### 1. `pyphi/validate.py:121-132` (`state_reachable`) — Defect D1

**Root cause:** `validate.state_reachable(subsystem)` inspects `subsystem.effect_tpm.tpm[..., subsystem.node_indices]`, which has already been conditioned on background (external) nodes fixed at their *current* state `subsystem.state`. On a strictly bijective permutation TPM (every full-system state has in-degree 1), a proper subset whose unique full-system predecessor has different background node values has no predecessor row in the conditioned `effect_tpm`, triggering a spurious `StateUnreachableError`.

| Map | `n` | Proper Subset Evals | Spurious Unpatched | Spurious Rate | Spurious Patched |
|---|---:|---:|---:|---:|---:|
| `toffoli_n3` | 3 | 48 | 0 | 0.0% | 0 |
| `fredkin_n3` | 3 | 48 | 8 | 16.7% | 0 |
| `cnot_chain_n3` | 3 | 48 | 0 | 0.0% | 0 |
| `cyclic_shift_n3` | 3 | 48 | 24 | 50.0% | 0 |
| `xor_rot_n3` | 3 | 48 | 0 | 0.0% | 0 |
| `toffoli_shift_n4` | 4 | 224 | 110 | 49.1% | 0 |
| `fredkin_shift_n4` | 4 | 224 | 98 | 43.8% | 0 |
| `cnot_chain_n4` | 4 | 224 | 0 | 0.0% | 0 |
| `cyclic_shift_n4` | 4 | 224 | 120 | 53.6% | 0 |
| `feistel_xor_n4` | 4 | 224 | 100 | 44.6% | 0 |
| `toffoli_shift_n5` | 5 | 960 | 536 | 55.8% | 0 |
| `fredkin_shift_n5` | 5 | 960 | 496 | 51.7% | 0 |
| `cnot_chain_n5` | 5 | 960 | 0 | 0.0% | 0 |
| `cyclic_shift_n5` | 5 | 960 | 560 | 58.3% | 0 |
| **Total** | **3–5** | **5,200** | **2,052** | **39.5%** | **0** |

**Negative control:** On a non-bijective 3-node `AND` network with 3 genuinely unreachable full states (in-degree 0 in `network.tpm`), the patched `state_reachable` (checking `subsystem.network.tpm.tpm` against `subsystem.state`) still caught **3 / 3 (100%)** unreachable states.

---

### 2. `pyphi/partition.py` — Defects D2 & D3

**D2 (`_cut_matrices(n, symmetric=True)`, lines 721–745):**
PyPhi sets both `cm[np.triu_indices(n, k=1)] = combination` and `cm[np.tril_indices(n, k=-1)] = combination`. Because `triu_indices` and `tril_indices` enumerate entries in row-major order rather than transpose-paired order for `n >= 4`, the resulting matrices are asymmetric (`cm != cm.T`), directly corrupting `general_bidirectional()`:

| `n` | Total Matrices | Unpatched Asymmetric | Unpatched Rate | Patched Asymmetric (`cm = cm + cm.T`) |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0.0% | 0 |
| 2 | 1 | 0 | 0.0% | 0 |
| 3 | 7 | 0 | 0.0% | 0 |
| 4 | 63 | **32** | **50.8%** | **0** |
| 5 | 1,023 | **992** | **97.0%** | **0** |

**D3 (`k_partitions(collection, k)`, lines 347–368):**
Missing `if k > n: return []` guard causes **15 failures** across `n = 0..5, k = -1..n+3` (e.g., `k_partitions([0], 2)` yields `[[[], [0]]]` with an empty part instead of `[]`). Adding `if k > n: return []` eliminates all **15 / 15** failures and matches Stirling numbers `S(n, k)` across all tested pairs.

`bipartition`, `directed_bipartition`, and `mip_partitions` passed all count and uniqueness checks across `n = 0..5`.

---

### 3. `pyphi/exceptions.py:13-19` & `pyphi/subsystem.py` — Defects D4 & Bonus D10

- **D4 (`StateUnreachableError` pickle/deepcopy doubling):**
  - Unpatched 1x pickle: `"The state The state (0, 1, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`
  - Unpatched 2x pickle: triple-wrapped message.
  - Unpatched 1x `copy.deepcopy`: identical double-wrapped message.
  - Patched (`__reduce__ = lambda self: (self.__class__, (self.state,))`): **100% invariant** across repeated pickle and deepcopy round-trips.
- **Bonus D10 (`copy.deepcopy(Subsystem)` corruption):**
  - `pickle.loads(pickle.dumps(sub))` succeeded and matched `sia(sub).phi` to `< 1e-12`.
  - `copy.deepcopy(sub)` succeeded silently, but calling `sia(copy.deepcopy(sub))` crashed with `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'` because `ExplicitTPM` metadata/subclassing is lost during deepcopy.
- **Clean `Subsystem` edge cases:** Empty subsystem (`nodes=()`) returned `phi = 0.0` (`NO_SUBSYSTEM`); disconnected subsystem returned `phi = 0.0` (`NO_STRONG_CONNECTIVITY`); non-binary state `(2, 0, 0)` and out-of-range TPM (`1.2`) raised `ValueError`; constant-0 TPM accepted `(0, 0, 0)` (`NO_CAUSE, NO_EFFECT`) and rejected `(1, 0, 0)` with `StateUnreachableError`.

---

### 4. `pyphi/new_big_phi/__init__.py` — Defects D5 (Refuted), D6, D7, D8, D9

- **D5 (line 339, REFUTED):** `subsystem.cm[subsystem.node_indices][subsystem.node_indices]` did not crash on any of the 6 singleton cases (`nodes=(0,), (1,), (2,)` with/without self-loops) because NumPy interprets a 1-tuple index `(i,)` as row `i` (1D array), so chained `[(i,)]` returns scalar `cm[i, i]`. Still, `cm[idx, idx]` is cleaner and avoids accidental broadcasting if `node_indices` changes type.
- **D6 (line 352, dead-code `GENERAL` filter):** Inside `if partitions is None:`, line 352 checks `if partitions == "GENERAL":` (always `False`) instead of `if partition_scheme == "GENERAL":`. On a 3-node strongly connected network (`0.1 + 0.8 * eye(8, 3)`, `K_3+`), unpatched `sia(..., partition_scheme="GENERAL")` evaluated a non-disconnecting cut and returned a **still-strongly-connected** partition as the MIP (`unpatched_mip_is_still_strongly_connected = True`); the 1-line patch filtered all 17 non-disconnecting partitions and returned a disconnecting MIP (`patched_mip_is_still_strongly_connected = False`).
- **D7 (line 581, `maximal_complex()` return type mismatch):** On a disconnected 3-node network with no irreducible complexes, `maximal_complex()` returned `NullPhiStructure()` instead of `NullSystemIrreducibilityAnalysis`, raising `AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'`. Patched `maximal_complex()` returned `NullSystemIrreducibilityAnalysis(node_indices=(), ...)` cleanly.
- **D8 (negative raw `sia.phi` under GID):** Across 428 `sia()` evaluations, **10 / 428** returned strictly negative raw `sia.phi`, with minimum `-0.372084` bits on `NOISY_MAJ` (`n = 4`, state `(0, 0, 1, 0)`).
- **D9 (relabeling invariance failure):** Across 226 isomorphic node-relabeling pairs (`n = 3, 4, 5`), homogeneous symmetric rings showed `0` asymmetries, while heterogeneous mixed-gate `n = 4` networks produced **3 / 226** asymmetries (both raw and clamped), with max `|ΔΦ| = 0.805012` bits on `(XOR, MAJ, XOR, MAJ)` at state `(1, 0, 1, 0)` under permutation `(2, 0, 3, 1)` (`phi_base = 0.805012` vs `phi_perm = 0.000000`).

---

## Top Upstream PR Candidates for `wmayner/pyphi`

1. **PR 1 (High impact, 2-line fix): Fix `_cut_matrices(n, symmetric=True)` asymmetry for `n >= 4` (`pyphi/partition.py:738-745`)**  
   Replace `triu = tril = combination` + separate `triu_indices`/`tril_indices` writes with `cm[np.triu_indices(n, k=1)] = combination; cm = cm + cm.T`. Fixes 50.8% (`n=4`) and 97.0% (`n=5`) broken `GENERAL_BIDIRECTIONAL` cut matrices.
2. **PR 2 (High impact, 1-line fix): Fix dead-code `if partitions == "GENERAL":` in `sia()` (`pyphi/new_big_phi/__init__.py:352`)**  
   Change `if partitions == "GENERAL":` to `if partition_scheme == "GENERAL":`. Prevents `sia(..., partition_scheme="GENERAL")` from evaluating and returning non-disconnecting cuts as MIPs.
3. **PR 3 (High impact, 2-line fix): Fix `maximal_complex()` empty default (`pyphi/new_big_phi/__init__.py:581`)**  
   Return `NullSystemIrreducibilityAnalysis(node_indices=(), node_labels=network.node_labels)` instead of `NullPhiStructure()` so callers can reliably access `.node_indices` and receive a consistent `SystemIrreducibilityAnalysis` type.
4. **PR 4 (High impact, design discussion + patch): Fix `validate.state_reachable()` false-unreachable rejections on bijective TPMs (`pyphi/validate.py:121-132`)**  
   Check reachability against unconditioned `subsystem.network.tpm.tpm` (or document explicitly whether conditioned-background reachability is intended); eliminates 39.5% spurious `StateUnreachableError`s on strictly bijective networks while retaining 100% rejection of genuinely unreachable states.
5. **PR 5 (Cleanliness/reliability, 2-line fix each): Fix `StateUnreachableError.__reduce__` (`pyphi/exceptions.py:13-19`) & `k_partitions` `k > n` guard (`pyphi/partition.py:358`)**  
   Prevents message doubling across `multiprocessing`/pickle/deepcopy and eliminates bogus empty-part partitions when `k > n`.
6. **Issue 6 (Upstream bug report): `copy.deepcopy(Subsystem)` loses `ExplicitTPM` subclassing**  
   File a minimal reproducer showing `sia(copy.deepcopy(sub))` raising `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'`.
