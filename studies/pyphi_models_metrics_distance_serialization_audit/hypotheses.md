# Pre-Registered Hypotheses: PyPhi 4.0 Models, Metrics, Distribution, Serialization & Compute Audit

**Study**: `studies/pyphi_models_metrics_distance_serialization_audit/`  
**Target PyPhi**: pinned commit `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`)  
**Python interpreter**: `/workspace/obgs-venv/bin/python` (Python 3.13; note: unused `graphillion.py` stub present in site-packages, not invoked by this audit)  
**Pre-registration rule**: This file is committed and pushed as Commit 1 *before* running any experimental probes. All findings are grounded in static inspection of the target PyPhi source files prior to execution. **`site-packages/pyphi/` is never modified on disk**; all fix prototypes live as reversible in-memory context-manager patches in `patches.py`.

---

## Scope: Hitherto-Unaudited PyPhi 4.0 Modules

1. `pyphi/metrics/distribution.py` & `pyphi/metrics/ces.py`
2. `pyphi/distribution.py`
3. `pyphi/models/` (`cmp.py`, `cuts.py`, `subsystem.py`, `mechanism.py`, `fmt.py`)
4. `pyphi/jsonify.py`
5. `pyphi/compute/network.py` & `pyphi/compute/subsystem.py`

---

## Pre-Registered Hypotheses (H1–H6)

### H1 — Distribution Utilities & Distance Metrics Contain Reproducible Runtime Crashes and Mathematical Defects
Static source inspection of `pyphi/distribution.py`, `pyphi/metrics/distribution.py`, and `pyphi/metrics/ces.py` predicts at least 8 distinct, deterministically reproducible defects:
- `distribution.unflatten(repertoire, purview, N)` (`pyphi/distribution.py:165`) passes swapped arguments `(purview, N)` to `repertoire_shape(all_node_indices, purview)`, raising `TypeError` on every call, and omits a `None` guard despite its docstring.
- `distribution.independent()` (`pyphi/distribution.py:72`) uses exact `np.array_equal` instead of `np.allclose`, producing false negatives on floating-point outer products and raising `IndexError` on 0-d arrays.
- `metrics/ces.py:emd()` (`pyphi/metrics/ces.py:209`) calls `distribution.EMD.compute(concepts_only_in_C1, concepts_only_in_C2)` instead of `_emd(...)`, crashing whenever both CESs contain non-shared concepts; and `_emd()` (`pyphi/metrics/ces.py:184`) assigns negative mass to `d2[-1]` when `sum(d2) > sum(d1)`.
- `pointwise_mutual_information_vector()` (`pyphi/metrics/distribution.py:666`) and `absolute_pointwise_mutual_information()` (`APMI`, line `661`) call `np.nan_to_num(np.log2(p / q), nan=0.0)` without `posinf`/`neginf`, converting `±inf` to `±1.7976931348623157e+308` and poisoning `generalized_intrinsic_difference()` (`629-641`) on zero-mass support mismatches.
- `mp2q()` (`pyphi/metrics/distribution.py:345`) returns `NaN` whenever `p` and `q` share a zero-probability state, and both `mp2q()` (`345`) and `psq2()` (`320-321`) use `len(p)` instead of `p.size` on multidimensional repertoires.
- `intrinsic_difference()` (`pyphi/metrics/distribution.py:588`) returns `+inf` when `p_i > 0, q_i == 0`, contradicting its own docstring specification that `p_i log2(p_i / q_i) = 0` when `p_i = 0` or `q_i = 0`.
- `emd()` (`pyphi/metrics/distribution.py:274-282`) raises `UnboundLocalError` when passed `Direction.BIDIRECTIONAL`, and `l1()`/`hamming_emd()` crash on Python `list` inputs despite `ArrayLike` type annotations.

**Pass criterion**: ≥ 8 distinct defects across these three files reproduce deterministically in the probe suite.

### H2 — Model Equality, Hashing, Total Ordering, and Formatting Violate Python Data-Model Contracts
Static inspection of `pyphi/models/` predicts deterministic reproduction of:
- `Orderable` (`pyphi/models/cmp.py:60-76`) violates trichotomy and `<=` totality: distinct equal-`order_by()` objects yield `a < b == False`, `b < a == False`, `a == b == False`, `a <= b == False`, and `b <= a == False`.
- `numpy_aware_eq()` (`pyphi/models/cmp.py:100-115`) ignores dictionary values (`numpy_aware_eq({"a": 1}, {"a": 2}) == True`), mishandles sets, and crashes on unsized iterables (generators).
- Hash–equality contract violations (`a == b` with `hash(a) != hash(b)`) in `RepertoireIrreducibilityAnalysis` (`pyphi/models/mechanism.py:391-413`) and `SystemIrreducibilityAnalysis` (`pyphi/models/subsystem.py:402-420`).
- `SystemPartition` (`pyphi/models/cuts.py:202-225`) inherits `Cut.__eq__`/`__hash__` and silently ignores `.direction`.
- `CauseEffectStructure.__repr__` (`pyphi/models/subsystem.py:128`) raises `AttributeError` (`subsystem` attribute removed on line 106); `Cut.format()` (`pyphi/models/cuts.py:190`) raises `AttributeError` (calls `fmt_part`); `SystemIrreducibilityAnalysis.__bool__` (`pyphi/models/subsystem.py:409`) returns `True` for negative `phi`; `fmt_number()` (`pyphi/models/fmt.py:401`) crashes on `NaN`/`±inf` when `PRINT_FRACTIONS=True`; `fmt_sia_4()` (`pyphi/models/fmt.py:688-735`) crashes with `AttributeError` on real IIT 4.0 `SystemIrreducibilityAnalysis` instances.

**Pass criterion**: ≥ 8 distinct data-model / formatting defects reproduce deterministically.

### H3 — `pyphi.jsonify` Round-Trip Serialization Fails Across Core IIT 3.0 & IIT 4.0 Models and NumPy Scalars
Static inspection of `pyphi/jsonify.py` and model `to_json`/`from_json` methods predicts:
- `_loadable_models()` (`pyphi/jsonify.py:86, 90, 98`) has a class-name collision where `pyphi.new_big_phi.SystemIrreducibilityAnalysis` silently overwrites `pyphi.models.SystemIrreducibilityAnalysis`.
- Core IIT 4.0 classes (`SystemPartition`, `NullPhiStructure`, `NullSystemIrreducibilityAnalysis`, `CompleteSystemPartition`, `CompleteGeneralKCut`, `CompleteGeneralSetPartition`) are omitted from `_loadable_models()`, breaking `loads(dumps(...))` round-trips.
- `pyphi.models.SystemIrreducibilityAnalysis.to_json()` (`pyphi/models/subsystem.py:425`) always raises `AttributeError` on nonexistent `small_phi_time`.
- `jsonify()` (`pyphi/jsonify.py:141-144`) omits `np.int8`/`int16`/`uint8`/`float32`/`bool_`, raising `TypeError`.
- `GeneralKCut.from_json()` (`pyphi/models/cuts.py:327-332`) and `RepertoireIrreducibilityAnalysis.from_json()` (`pyphi/models/mechanism.py:503-509`) leave array fields as nested Python tuples after `PyPhiJSONDecoder` list→tuple coercion, causing `hash()` crashes on deserialized instances, while `to_json()` emits `PyPhiWarning` tie-loss warnings.

**Pass criterion**: ≥ 6 distinct serialization / round-trip defects reproduce deterministically.

### H4 — `pyphi.compute` Exhibits Runtime Crashes and Legacy-vs-IIT-4.0 API Friction
Static inspection of `pyphi/compute/network.py` and `pyphi/compute/subsystem.py` predicts:
- `config.SYSTEM_CUTS = "CONCEPT_STYLE"` crashes in `compute.subsystem.sia()` (`pyphi/compute/subsystem.py:313, 360, 435`) because `sia_concept_style()` rejects `**kwargs` and `ConceptStyleSystem.concept()` rejects `directions`/`progress` passed by `ces()`.
- `compute.subsystem.sia()` / `compute.network.major_complex()` with `CES_DISTANCE = "EMD"` crash via `metrics/ces.py:209` whenever both `concepts_only_in_C1` and `concepts_only_in_C2` are non-empty.
- `compute.network.major_complex()` (`pyphi/compute/network.py:126-138`) fails to forward `**kwargs` to `possible_complexes()`, and `all_complexes()`/`major_complex()` (`93, 135`) compute `total = 2 ** len(network) - 1` instead of `2 ** len(network.causally_significant_nodes) - 1`.
- `compute.subsystem.sia_partitions()` (`183-189`) rejects non-3.0 partition schemes such as `"GENERAL"` / `"SET_UNI/BI"` while `compute.network` defaults to IIT 3.0 `sia`, creating silent/explicit legacy-vs-4.0 friction.

**Pass criterion**: All 4 compute-layer failure / friction classes reproduce deterministically.

### H5 — Reversible In-Memory Patches Eliminate Targeted Failures with Zero Canonical IIT 4.0 Drift
All critical, high, and medium defects reproduced in H1–H4 can be resolved by modular, reversible in-memory context-manager patches in `patches.py` such that:
- 100% of targeted failing probes pass while the corresponding patch is active;
- 100% of original behavior is restored upon exiting each context manager;
- Canonical exact IIT 4.0 `pyphi.new_big_phi.sia()` outputs across benchmark 2-node and 3-node networks show `max |ΔΦ| = 0.0` bits under all patches combined.

**Pass criterion**: 100% patch pass rate, 100% clean teardown, and `max |ΔΦ| == 0.0` across all canonical `sia()` calls.

### H6 — Disk Immutability & Fast CI Reproducibility
No file under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` is altered on disk (100% SHA-256 identity before and after execution), and the full audit + patch verification suite runs deterministically in `< 45 s` under `ci/reproduce.py`.

**Pass criterion**: 0 modified `pyphi/**/*.py` files and total local `ci/reproduce.py` runtime `< 45 s`.

---

## Controls (C1–C3)

- **C1 (Canonical IIT 4.0 `sia()` Invariance)**: Exact `pyphi.new_big_phi.sia()` on canonical 2-node and 3-node networks (deterministic copy loop, XOR, AND, noisy majority) across reachable states produces bit-identical `phi`, `system_state`, and `partition` before patching, during patching, and after teardown (`max |ΔΦ| = 0.0`).
- **C2 (Well-Formed Baseline Inputs Control)**: Standard NumPy probability distributions with full support, valid `Network`/`Subsystem`/`Cut`/`Part` objects, and standard IIT 4.0 `sia()` calls succeed cleanly under unpatched PyPhi, confirming the harness isolates genuine PyPhi defects.
- **C3 (On-Disk PyPhi SHA-256 & Patch Teardown Control)**: SHA-256 digests of every `pyphi/**/*.py` file match before and after the run, and every patched symbol restores exact object identity (`is`) upon context exit.
