# Findings: PyPhi 4.0 Macro / Coarse-Graining, Partition & API Ergonomics Upstream Audit

**Study**: `org_frontier/studies/pyphi_macro_coarse_graining_audit`  
**Branch**: `study/dec18-pyphi-macro-audit`  
**Date**: 2026-12-18  
**Runtime**: 24.91s full run (`/workspace/obgs-venv/bin/python`, PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed; zero on-disk edits to PyPhi site-packages).

## Verdict Tally

- **Controls**: **C1 PASS** (24 deterministic IIT-4.0 `sia` evaluations, `max |ΔΦ| = 0.0`); **C2 PASS** (77 PyPhi `.py` files checked, 0 modified, `PRECISION = 13` before and after).
- **Hypotheses**: **`H1 S, H2 S, H3 S, H4 S, H5 S, H6 R`** (5 of 6 supported; 1 cleanly falsified).
- **Upstream PyPhi issue/PR candidates logged**: **5** (`results/pyphi_audit.json`).

| ID | Surface | Result | Verdict |
|---|---|---|---|
| **C1** | Baseline `new_big_phi.sia` determinism | 24/24 reachable canonical states finite & deterministic (`max_diff = 0.0`) | **PASS** |
| **C2** | Read-only PyPhi & config hygiene | 77/77 `.py` files unmodified, `PRECISION = 13` start & end, `graphillion` stub disclosed | **PASS** |
| **H1** | `pyphi.macro` IIT-4.0 compatibility | 4/5 high-level entry points failed; 3/3 pure mapping helpers succeeded | **S** |
| **H2** | `compute.network` vs `new_big_phi` & reachability | `NullPhiStructure` on 2/2 reducible states (lacking `.node_indices`/`.subsystem`); 10/10 drift vs `compute.network.major_complex`; 2 validation/reachability defects | **S** |
| **H3** | `config.override` / `config.load_dict` & concurrency | 44.0 disk YAML writes/override (`124.12 ms` real vs `0.857 ms` no-op, **144.75×** slowdown), 1 spurious warning/exit, `load_dict` leaked `PRECISION = 7`, thread test leaked `PRECISION = 11` with 1 in-block mismatch | **S** |
| **H4** | `pickle` & `pyphi.jsonify` serialization | 6/10 core objects failed round-trip fidelity or crashed | **S** |
| **H5** | `KPartition` / `Bipartition` / `partition` contracts | 6/7 contract/API defects reproduced | **S** |
| **H6** | `PRECISION = 13` vs `6` boundary sweep | 64 rows across `Org4_NearDet_WeakEdge` & `Triad_XOR_NearDet`: 0 MIP flips, 0 irreducibility flips, `max |ΔΦ| = 0.000000` | **R** |

---

## Detailed Empirical Findings

### H1 (Supported): `pyphi.macro` Breaks Under IIT 4.0 While Pure Helpers Survive
Testing all 5 high-level `pyphi.macro` entry points on canonical `n = 3` and `n = 4` networks reproduced **4/5 failures**:
1. **`MacroSubsystem` + `new_big_phi.sia` shape-broadcast crash**: Reducing `Org4_Block2x2` (4 micro nodes) to 2 macro nodes via **either** `CoarseGrain(((0, 1), (2, 3)), (((0,), (1, 2)), ((0,), (1, 2))))` or `Blackbox(((0, 1), (2, 3)), (0, 2))` constructs a `MacroSubsystem` whose TPM has 2 macro nodes, but calling `new_big_phi.sia(msub)` crashes at `pyphi/subsystem.py:350` (`_cause_repertoire`) with:
   `ValueError: non-broadcastable output operand with shape (2,2,1,1) doesn't match the broadcast shape (2,2,2,2)`.
   (`Triad_Noisy_Chain + CoarseGrain` also hits `ConditionallyDependentError` at `pyphi/macro.py:641`; `Triad_Noisy_Chain + Blackbox` succeeds with `phi = 0.0`.)
2. **`coarse_graining`, `emergence`, and `phi_by_grain` are hard-wired to legacy IIT-3.0 `compute.phi`**: All three call `compute.phi(subsystem)` (`pyphi/macro.py:936,1021,1047,1058`) and `compute.major_complex` (`macro.py:1009`), which dispatch through `compute/subsystem.py:277 -> _ces -> ces -> parallel/__init__.py:311` and crash with `MissingOptionalDependenciesError: Please re-install PyPhi with pyphi[parallel] to use this feature.` even on 3-node networks where `new_big_phi.sia` runs in milliseconds without Ray.
3. **Pure helpers still work**: `CoarseGrain` (`make_mapping`, `macro_tpm_sbs`, `macro_tpm`, `macro_state`, row sums = 1.0), `Blackbox` (`macro_state`, `hidden_indices`, `outputs_of`, `in_same_box`), `all_coarse_grains` / `all_blackboxes`, and `macro.effective_info` (`Triad_XOR_Ring = 2.0`, `Org4_Block2x2 = 1.190284`) all succeed.

### H2 (Supported): `compute.network` vs `new_big_phi` Drift, `NullPhiStructure`, and Reachability
- **Polymorphic return type**: `new_big_phi.maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`) returns `SystemIrreducibilityAnalysis` when an irreducible complex exists, but falls back to `NullPhiStructure()` (a `PhiStructure` subclass lacking `.node_indices` and `.subsystem`) on 100% (2/2) of `Triad_Disconnected` states (and on zero-complex states of `Triad_MAJ_Clique` and `Org4_Hub_MAJ`).
- **100% drift vs `compute.network.major_complex`**: Across 10 canonical `(network, state)` pairs, `compute.network.major_complex` crashed with `MissingOptionalDependenciesError` on 8/10 and returned legacy `models.SystemIrreducibilityAnalysis` (vs `NullPhiStructure`) on 2/10.
- **Reachability & CM defects**:
  1. `new_big_phi.maximal_complex(Triad_Unreachable, (0, 0, 0))` silently swallows `StateUnreachableError` and returns `NullPhiStructure` (`all_complexes` yields 0 subsystems), whereas `Subsystem(Triad_Unreachable, (0, 0, 0))` raises `StateUnreachableError((0, 0, 0))`.
  2. `Network(constant_0.5_tpm, cm=None)` defaults `cm` to all-ones (`sum = 9`) despite zero causal edges.

### H3 (Supported): `config.override` 44× Disk-Write Amplification, `load_dict` Leakage & Thread Corruption
- **Write amplification**: A single 1-key `with pyphi.config.override(PRECISION=6): pass` triggers **44.0** calls to `conf.write_to_cache` (`atomic_write_yaml` + `shutil.move` to `PYPHI_MANAGED_CONFIG_PATH`): 1 on `__enter__` and 43 on `__exit__` because `_override.__exit__` calls `load_dict(self.initial_values)` over the entire config snapshot (`pyphi/conf.py:336,262-265`).
- **144.75× overhead**: Mean wall-clock cost is **`124.12 ms`** per 1-key override vs **`0.857 ms`** when `write_to_cache` is no-op'd.
- **Spurious warning**: Every `override(PRECISION=6)` exit emits **1** spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` cache invalidation (`pyphi/conf.py:265,376`) even though that option was never modified.
- **Non-atomic `load_dict`**: `config.load_dict({"PRECISION": 7, "NONEXISTENT_OPTION_XYZ": 42})` raises `ConfigurationError` after leaving `pyphi.config.PRECISION == 7` leaked without rollback.
- **Thread unsafety**: Two threads concurrently running `config.override(PRECISION=6)` and `config.override(PRECISION=11)` produced **1** in-block mismatch and left `pyphi.config.PRECISION == 11` permanently corrupted after both context managers exited (because one thread snapshotted `initial_values` while the other held the override). Two spawned `multiprocessing` workers showed 0 errors in 8 iterations each, though they contend on the same `PYPHI_MANAGED_CONFIG_PATH` file.

### H4 (Supported): 6/10 Core Objects Fail `pickle` or `pyphi.jsonify` Round-Trips
| Object | `pickle` round-trip | `pyphi.jsonify` round-trip | Defect |
|---|---|---|---|
| `Network` | PASS (1,385 B) | PASS (489 chars) | None |
| `Subsystem` | PASS (55,924 B) | PASS (745 chars) | None |
| `new_big_phi.SystemIrreducibilityAnalysis` | PASS (2,220 B) | PASS (5,149 chars) | None |
| `CauseEffectStructure` | PASS (15,161 B) | PASS (14,009 chars) | None |
| **`PhiStructure`** | **FAIL** (`restored != orig`) | **CRASH** (`TypeError: 'AnalyticalRelations' object is not iterable` at `pyphi/relations.py:263`) | Both broken |
| **`NullPhiStructure`** | PASS (655 B) | **CRASH** (`KeyError: '_ties'` at `pyphi/new_big_phi/__init__.py:164`) | `to_json` assumes `_ties` exists |
| **`StateUnreachableError`** | PASS (state & msg preserved) | **FAIL** (deserializes as plain `dict` `{"state":[0,0,0]}`) | No `from_json` / class tag |
| **`CoarseGrain`** | PASS (72 B) | **FAIL** (serializes to `"{}"`, losing all fields) | `namedtuple` has empty `__dict__` |
| **`Blackbox`** | PASS (61 B) | **FAIL** (serializes to `"{}"`, losing all fields) | `namedtuple` has empty `__dict__` |
| **`Bipartition`** | PASS (312 B) | **FAIL** (`node_labels` silently dropped to `None`) | `to_json` omits `node_labels` |

### H5 (Supported): 6/7 `KPartition` / `Bipartition` Contract Defects Reproduced
1. `PART-01`: `Bipartition` docstring promises `part0` and `part1` attributes, but `hasattr(bp, "part0") == False` and `hasattr(bp, "part1") == False` (`pyphi/models/cuts.py:532-550`).
2. `PART-02`: `KPartition.mechanism` returns unsorted `(2, 0)` while `KPartition.purview` returns sorted `(0, 2)` (`cuts.py:472-493`).
3. `PART-03`: `KPartition.__eq__` and `__hash__` are order-sensitive (`KPartition(p0, p1) != KPartition(p1, p0)`) even though `.normalize()` yields equal partitions (`cuts.py:457-464`).
4. `PART-04`: `KPartition.to_json()` and `Bipartition.to_json()` silently drop `node_labels` (`cuts.py:524-550`).
5. `PART-05`: `Bipartition.__slots__` duplicates all 4 parent slots from `KPartition.__slots__` (`cuts.py:540`).
6. `PART-06`: `Bipartition` accepts 1 or 3 parts without validation, then `Bipartition(p0).to_json()` crashes with `IndexError`.
7. `PART-07` (not triggered): All 8 registered `system_partition_types` returned without error on `n = 1`.

### H6 (Refuted): `PRECISION = 13` vs `6` on Balanced Weak-Edge & Symmetric Near-Deterministic TPMs
Across all 64 rows in `results/precision_sweep.csv` (`Org4_NearDet_WeakEdge` with `p0 = 0.5 ± eps` and `Triad_XOR_NearDet`, `eps in {0, 1e-14, ..., 1e-5}`), `PRECISION = 13` and `PRECISION = 6` agreed on every MIP (`mip_flips = 0`), every irreducibility classification (`irred_flips = 0`), and every `phi` value (`max |ΔΦ| = 0.000000`). Unlike asymmetric zero-vs-`1e-6` veto edges where `PRECISION = 6` flips MIPs, balanced `0.5 ± eps` perturbations scale quadratically (`~eps^2`) and stay cleanly below the tie boundary.

---

## Ranked Upstream PyPhi 4.0 Issue / PR Candidates

1. **`PYPHI-MACRO-01` (Critical)** — `pyphi/macro.py:176-265,936,1009,1021,1047,1058` & `pyphi/subsystem.py:350`: `MacroSubsystem` fails under `new_big_phi.sia` with a shape-broadcast `ValueError` (`(2,2,1,1)` vs `(2,2,2,2)`), and `coarse_graining`/`emergence`/`phi_by_grain` still call legacy `compute.phi` requiring `pyphi[parallel]`.
2. **`PYPHI-MACRO-02` (High)** — `pyphi/conf.py:150-158,262-265,324-338,376,1004-1025`: Fix `_override.__exit__` to restore only overridden keys (eliminating 44× YAML disk writes, 144.75× slowdown, and spurious `DISTINCTION_PHI_NORMALIZATION` warnings), make `load_dict` transactional (validate all keys before mutating), and guard `override` with a contextvar/lock.
3. **`PYPHI-MACRO-03` (High)** — `pyphi/new_big_phi/__init__.py:519-526,565-582` & `pyphi/compute/network.py:114-140`: Return `NullSystemIrreducibilityAnalysis` (not `NullPhiStructure`) from `maximal_complex()` for type consistency, and document or surface `StateUnreachableError` instead of silently returning empty complexes.
4. **`PYPHI-MACRO-04` (High)** — `pyphi/relations.py:263`, `pyphi/new_big_phi/__init__.py:164`, `pyphi/jsonify.py:102-148`, `pyphi/models/cuts.py:524-550`: Fix `NullSystemIrreducibilityAnalysis.to_json()` (`KeyError: '_ties'`), `AnalyticalRelations.to_json()` (`TypeError`), `PhiStructure` pickle equality, `CoarseGrain`/`Blackbox` `to_json()` returning `"{}"`, and `Bipartition.to_json()` preserving `node_labels`.
5. **`PYPHI-MACRO-05` (Medium)** — `pyphi/models/cuts.py:437-550`: Add `part0`/`part1` properties and arity validation to `Bipartition`, remove duplicate `__slots__`, and make `KPartition.mechanism` sorting and `to_json()` `node_labels` handling consistent.
