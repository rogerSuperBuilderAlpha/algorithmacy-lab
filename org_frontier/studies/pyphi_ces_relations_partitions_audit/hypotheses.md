# Pre-Registered Hypotheses: PyPhi 4.0 Upstream Audit of `PhiStructure`, `Distinctions`, `Relations`, `compute_phi_structure` & `Partitions`

- **Study**: `org_frontier/studies/pyphi_ces_relations_partitions_audit/`
- **Target PyPhi build**: `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (pinned `b78d0e342`, Python 3.13)
- **Environment disclosure**: `graphillion` cannot be built on Python 3.13 on this box; a minimal stub `graphillion.py` is installed whose `setset` raises `RuntimeError`. This study explicitly audits how PyPhi's `CONCRETE` vs. `ANALYTICAL` relation paths interact with `graphillion` and documents every affected call path.
- **Safety invariant**: Never modify `site-packages/pyphi/` on disk. Every run verifies a full SHA-256 manifest of all `pyphi/**/*.py` files before and after execution; all fix prototypes are strictly reversible in-memory monkey-patches.
- **Status**: Pre-registered BEFORE running any PyPhi probes or audit code.

---

## Canonical Test Corpus

We construct a deterministic, reproducible corpus of `n = 2, 3, 4` organizational coordination networks (diads, triads, and tetrads) spanning:
- **Logic rules**: `AND` (monotone conjunctive), `XOR` (affine parity), `MAJ` (threshold majority)
- **Noise regimes**: deterministic (`ε = 0.0`) and noisy (`ε = 0.05`)
- **Topologies**: symmetric (`K_n` all-to-all, directed rings `C_n`) and asymmetric (hub-and-spoke, star-plus-feedback, absorbing/unreachable-state chains)

---

## Pre-Registered Falsifiable Hypotheses (`H1`–`H6`)

### `H1` — `phi_structure()` / `distinctions()` / `relations()` Permutation Invariance & Default `CONCRETE` Failure
- **Prediction**:
  1. Under `config.RELATION_COMPUTATION = "ANALYTICAL"`, `new_big_phi.phi_structure()` is strictly invariant under node relabeling (`π`-permutations) across **100%** of tested `n = 2, 3, 4` systems with `sia.phi > 0` — matching `sia.phi`, `len(distinctions)`, `sum_phi_distinctions`, `len(relations)`, `sum_phi_relations`, and `big_phi` to within `1e-9` — with **0** negative distinction or relation `phi` values.
  2. Under the default `config.RELATION_COMPUTATION = "CONCRETE"`, `phi_structure()` fails with `RuntimeError` (via the `graphillion.setset` stub) on **100%** of calls, even when `len(distinctions) <= 1` where non-self relations cannot exist and `graphillion` is mathematically unnecessary.
- **Falsification**: Any positive-`sia.phi` system breaking relabeling invariance by `> 1e-9` on any `PhiStructure` metric, any negative distinction/relation `phi`, or any `CONCRETE` call succeeding without `graphillion`.

### `H2` — `SYSTEM_PARTITION_TYPE` & Mechanism `PARTITION_TYPE` Consistency and Dead Branches
- **Prediction**:
  1. Passing `partition_scheme="GENERAL"` to `new_big_phi.sia()` silently skips `is_disconnecting_partition` because of the dead-code check `if partitions == "GENERAL":` inside `if partitions is None:` (`pyphi/new_big_phi/__init__.py:353`), causing unfiltered `GENERAL` partitions to include non-disconnecting cuts and yield a strictly different (or lower) `sia.phi` than properly filtered disconnecting `GENERAL` partitions on at least one `n = 3` or `n = 4` network.
  2. Across all registered `SYSTEM_PARTITION_TYPE` schemes (`SET_UNI/BI`, `DIRECTED_BI`, `DIRECTED_BI_CUT_ONE`, `DIRECTED_BI_SIMPLE`, `TEMPORAL_DIRECTED_BI`, `TEMPORAL_DIRECTED_BI_CUT_ONE`, `GENERAL`, `GENERAL_BIDIRECTIONAL`) and mechanism `PARTITION_TYPE` schemes (`BI`, `TRI`, `ALL`), at least one scheme crashes or exhibits order-dependent tie-breaking / relabeling asymmetry on symmetric `n = 3, 4` systems.
- **Falsification**: `GENERAL` with vs. without `is_disconnecting_partition` produces identical `sia.phi` across all tested `n = 3, 4` systems, AND all registered `SYSTEM_PARTITION_TYPE` and `PARTITION_TYPE` schemes run without crashes or relabeling discrepancies.

### `H3` — `StateUnreachableError` & `VALIDATE_SUBSYSTEM_STATES` Inconsistency
- **Prediction**:
  1. On deterministic networks with unreachable states (zero incoming mass in the TPM), setting `config.VALIDATE_SUBSYSTEM_STATES = False` does **not** consistently suppress `StateUnreachableError`: constructing a proper `Subsystem` with background nodes still raises `StateUnreachableError` inside `ExplicitTPM.condition_tpm()` (`pyphi/tpm.py:699`) on **100%** of unreachable states with non-empty background, whereas full-network `Subsystem` (empty background) succeeds.
  2. Calling `new_big_phi.maximal_complex()` on an unreachable state silently swallows `StateUnreachableError` and returns `NullPhiStructure` (a `PhiStructure` subclass, not `SystemIrreducibilityAnalysis`), whereas `new_big_phi.phi_structure()` on a reducible (`sia.phi <= 0`) reachable subsystem still computes non-empty distinctions/relations with `big_phi > 0` despite `bool(ps) == False`.
- **Falsification**: `VALIDATE_SUBSYSTEM_STATES = False` suppresses `StateUnreachableError` on proper subsystems with background nodes, OR `maximal_complex()` raises `StateUnreachableError`, OR `phi_structure()` short-circuits to empty distinctions/relations when `sia.phi <= 0`.

### `H4` — Object-Model Ergonomics: `==`, `hash()`, `deepcopy()`, `pickle`, `jsonify`, `bool()`/`len()`, Iterability
- **Prediction**:
  Auditing the IIT 4.0 structure classes (`PhiStructure`, `NullPhiStructure`, `AnalyticalRelations`, `ConcreteRelations`, `Relation`, `RelationFace`, `SystemIrreducibilityAnalysis`, `CauseEffectStructure`, `Concept`, `RepertoireIrreducibilityAnalysis`) reveals at least **5 distinct contract bugs** on valid objects:
  1. `ps1 == ps2` is `False` and `hash(ps1) != hash(ps2)` for two identically computed `PhiStructure` instances under `ANALYTICAL` relations (because `AnalyticalRelations` inherits identity `object.__eq__`).
  2. `list(ps.components)` and `jsonify.dumps(ps)` crash with `TypeError: 'AnalyticalRelations' object is not iterable`.
  3. `ConcreteRelations([]).sum_phi()` and `.num_relations()` crash with `AttributeError` because `frozenset` MRO bypasses `Relations.__init__`.
  4. `RelationFace.from_json(RelationFace.to_json())` crashes with `ValueError: phi keyword argument is required`, and `RelationFace`'s `@total_ordering` decorator is misapplied to `__lt__` instead of the class.
  5. `ps == None` raises `AttributeError` instead of returning `False`.
- **Falsification**: Fewer than 5 of these object-model contract bugs reproduce on pinned PyPhi `b78d0e342`.

### `H5` — Scaling & Bottleneck Profiling Across `n = 2, 3, 4`
- **Prediction**:
  Under `RELATION_COMPUTATION = "ANALYTICAL"`, wall-time profiling of `phi_structure()` decomposed into `sia()`, `compute.ces()` (distinctions), and `compute_relations()` (analytical relations) shows:
  1. Mean total `phi_structure()` wall time grows by at least **10×** from `n = 2` to `n = 3` and by at least **5×** from `n = 3` to `n = 4`.
  2. At `n = 4`, `distinctions + relations` accounts for **≥ 85%** of total `phi_structure()` wall time (outpacing `sia()` by **≥ 5×**), with `compute.ces()` and/or `purview_inclusion(max_order=None)` in `models/subsystem.py` identified as the exact top hotspot functions.
- **Falsification**: Scaling from `n = 2 → 3` is `< 10×` OR `n = 3 → 4` is `< 5×`, OR `sia()` takes `> 15%` of total `phi_structure()` wall time at `n = 4`.

### `H6` — Reversible In-Memory Fix Prototypes & Site-Packages Integrity
- **Prediction**:
  For at least **5** distinct newly audited upstream bugs (each with exact `file:line` references and minimal reproducers), clean reversible in-memory monkey-patch prototypes eliminate **100%** of targeted failures/inconsistencies while leaving all `pyphi/**/*.py` files in `site-packages` bit-for-bit identical (SHA-256 manifest match before and after).
- **Falsification**: Fewer than 5 distinct bugs have verified 100%-passing reversible in-memory fix prototypes, OR any `site-packages/pyphi` file changes SHA-256.

---

## Controls

- **C1 (Site-packages integrity)**: SHA-256 digest of every `.py` file under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` matches identically before and after all probes and fix prototypes.
- **C2 (Determinism)**: Re-running the canonical `n = 2, 3` `phi_structure()` probe suite yields bit-for-bit identical numeric outputs (`sia.phi`, `sum_phi_distinctions`, `sum_phi_relations`, `big_phi`).
- **C3 (Analytical vs. brute-force exactness on `n = 2, 3`)**: Independently enumerating all subsets of distinctions with non-empty congruent overlap in pure Python (without `graphillion`) matches `AnalyticalRelations.num_relations()` and `AnalyticalRelations.sum_phi()` exactly (max error `≤ 1e-12`) across all `n = 2, 3` test cases, confirming whether `AnalyticalRelations` itself is mathematically exact or harbors an inclusion-exclusion bug.
