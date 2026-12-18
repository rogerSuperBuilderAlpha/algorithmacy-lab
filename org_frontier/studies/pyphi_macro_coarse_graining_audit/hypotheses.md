# Pre-Registered Hypotheses: PyPhi 4.0 Macro / Coarse-Graining, Partition & API Ergonomics Upstream Audit

**Study**: `org_frontier/studies/pyphi_macro_coarse_graining_audit`  
**Branch**: `study/dec18-pyphi-macro-audit`  
**Date**: 2026-12-18  
**Runtime environment**: `/workspace/obgs-venv/bin/python` (Python 3.13, PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed; PyPhi site-packages strictly read-only, in-memory probes only).

## Research Scope & Experimental Testbed

This study systematically audits five under-tested PyPhi 4.0 surfaces that automated coding agents typically miss without running real IIT-4.0 experimental workloads:

1. **`pyphi.macro`** (`MacroSubsystem`, `CoarseGrain`, `Blackbox`, `coarse_graining`, `emergence`, `phi_by_grain`, `effective_info`, `all_coarse_grains`, `all_blackboxes`) on canonical triadic (`n = 3`) and organizational (`n = 4`) TPMs.
2. **`compute.network` vs `new_big_phi` API drift**, `NullPhiStructure` attribute inconsistencies, and `Subsystem` vs `Network` state validation & reachability edge cases.
3. **`config.override` / `config.load_dict`** write-amplification overhead, partial-failure state leakage, and thread/process safety under `multiprocessing`.
4. **Serialization & pickling** (`pickle` and `pyphi.jsonify`) of `Network`, `Subsystem`, `new_big_phi.SystemIrreducibilityAnalysis`, `PhiStructure`, `NullPhiStructure`, `CauseEffectStructure`, `StateUnreachableError`, `CoarseGrain`, `Blackbox`, and `KPartition`/`Bipartition`.
5. **Partition / `KPartition` / `Bipartition` / `Direction`** contract edge cases and **`PRECISION`** boundary behavior across deterministic and near-deterministic TPMs.

### Canonical Network Testbed
- **`Triad_XOR_Ring` (`n = 3`)**: Deterministic 3-node XOR ring (each node is XOR of the other two; off-diagonal connectivity matrix).
- **`Triad_MAJ_Clique` (`n = 3`)**: Deterministic 3-node all-to-all majority clique.
- **`Triad_Noisy_Chain` (`n = 3`)**: Probabilistic (`eps = 0.05`) 3-node directed cycle `0 -> 1 -> 2 -> 0` with weak self-retention.
- **`Triad_Unreachable` (`n = 3`)**: 3-node deterministic TPM whose state `(0, 0, 0)` has zero incoming probability (exact `StateUnreachableError` probe).
- **`Org4_XOR_Ring` (`n = 4`)**: Deterministic 4-node directed XOR ring.
- **`Org4_Hub_MAJ` (`n = 4`)**: Probabilistic (`eps = 0.05`) 4-node hub-and-spoke majority network.
- **`Org4_Block2x2` (`n = 4`)**: 4-node two-department block network (`{0, 1}` and `{2, 3}`) structured for 2-macro-node `CoarseGrain` / `Blackbox` reduction.
- **`Org4_NearDet_Boundary` (`n = 4`)**: Near-deterministic 4-node XOR/copy hybrid swept over `eps in {0.0, 1e-14, 1e-13, 1e-12, 1e-9, 1e-7, 1e-6, 1e-5}` at `PRECISION = 13` vs `PRECISION = 6`.

---

## Pre-Registered Controls

- **C1 (Baseline IIT 4.0 determinism & positive-state sanity)**: On all reachable canonical `n = 3` and `n = 4` networks at `PRECISION = 13`, `pyphi.new_big_phi.sia(Subsystem(net, state))` runs without exception, returns finite `sia.phi`, and is deterministic across repeated evaluations (`max |ΔΦ| <= 1e-15`).
- **C2 (Read-only PyPhi & zero residual config leakage)**: PyPhi's installed source files in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` are never modified on disk (verified via mtime/file-hash check before and after the run), `pyphi.config.PRECISION == 13` at start and end of run, and the stub `graphillion` package is explicitly disclosed in output metadata.

---

## Pre-Registered Hypotheses (H1–H6)

### H1: `pyphi.macro` IIT 4.0 compatibility and coarse-graining / black-boxing breakage
- **Claim**: In PyPhi 4.0 (`b78d0e342`), high-level `pyphi.macro` entry points (`MacroSubsystem`, `coarse_graining`, `emergence`, `phi_by_grain`, `effective_info`) have drifted from PyPhi 4.0's refactored `Subsystem`/`ExplicitTPM`/`new_big_phi` internals such that **at least 3 of 5** high-level entry points raise unhandled internal exceptions or return legacy IIT-3.0 outputs incompatible with `new_big_phi.sia` on canonical `n = 3` and `n = 4` TPMs, while **at least 1** pure mapping helper (`CoarseGrain`, `Blackbox`, `all_coarse_grains`, `all_blackboxes`) succeeds on valid inputs.
- **Falsification criterion**: Refuted if fewer than 3 of the 5 high-level entry points fail/diverge, or if 0 pure mapping helpers succeed.

### H2: `compute.network` vs `new_big_phi` API drift, `NullPhiStructure` contract violations, and reachability edge cases
- **Claim**: Across canonical `n = 3` and `n = 4` networks:
  1. `new_big_phi.maximal_complex()` returns `NullPhiStructure` (a `PhiStructure` subclass lacking `.node_indices` and `.subsystem`, incompatible with `SystemIrreducibilityAnalysis`) on **100%** of tested reducible-only / zero-complex cases (`>= 1` case tested).
  2. `compute.network.major_complex` diverges in return type or `phi` value from `new_big_phi.maximal_complex` (or raises an exception) on **>= 50%** of tested canonical states.
  3. `Subsystem` vs `Network` state validation and reachability probes expose **>= 1** concrete edge-case inconsistency.
- **Falsification criterion**: Refuted if any of the three conditions fails.

### H3: `config.override` / `config.load_dict` write amplification, partial-failure leakage, and concurrency unsafety
- **Claim**:
  1. A single 1-key `with pyphi.config.override(PRECISION=6): pass` triggers **>= 20** `write_to_cache` / `atomic_write_yaml` calls (measured via in-memory hook) and incurs **>= 5 ms** mean wall-clock overhead per context exit.
  2. Calling `config.load_dict` with a valid option followed by an invalid option leaks the first option's mutation without rollback when `ConfigurationError` is raised.
  3. Concurrent `config.override` across threads or `multiprocessing` workers causes observable state leakage or cross-worker interference.
- **Falsification criterion**: Refuted if write count `< 20`, mean overhead `< 5 ms`, `load_dict` is atomic/rolls back, or concurrent workers show zero interference.

### H4: Serialization & pickling defects across core PyPhi 4.0 objects
- **Claim**: Round-trip testing of `pickle.dumps`/`pickle.loads` and `pyphi.jsonify.dumps`/`pyphi.jsonify.loads` across 10 core objects (`Network`, `Subsystem`, `new_big_phi.SystemIrreducibilityAnalysis`, `PhiStructure`, `NullPhiStructure`, `CauseEffectStructure`, `StateUnreachableError`, `CoarseGrain`, `Blackbox`, `KPartition`/`Bipartition`) exposes **>= 3** distinct serialization defects (exception on dump/load, silent attribute corruption such as `StateUnreachableError.state` becoming a message string, or round-trip inequality).
- **Falsification criterion**: Refuted if fewer than 3 distinct objects exhibit serialization defects.

### H5: Partition / `KPartition` / `Bipartition` / `Direction` contract & edge-case bugs
- **Claim**: Systematic testing of `KPartition`, `Bipartition`, `GeneralSetPartition`, `Direction`, and `partition.system_partitions` reproduces **>= 3** distinct API/invariant defects (e.g., `Bipartition` missing documented `part0`/`part1` attributes, asymmetric sorting between `KPartition.mechanism` and `KPartition.purview`, `KPartition.to_json()` dropping `node_labels`, order-sensitive `__eq__` vs `.normalize()`, or empty/degenerate partition edge cases).
- **Falsification criterion**: Refuted if fewer than 3 distinct defects are reproduced.

### H6: `PRECISION` boundary instability across deterministic and near-deterministic TPMs
- **Claim**: Sweeping `eps in {0.0, 1e-14, 1e-13, 1e-12, 1e-9, 1e-7, 1e-6, 1e-5}` on `Org4_NearDet_Boundary` and `Triad_XOR_Ring` under `PRECISION = 13` vs `PRECISION = 6` reproduces **>= 1** `PRECISION`-dependent MIP flip, boolean irreducibility flip, or `|ΔΦ| > 1e-4` discrepancy near the `10**(-PRECISION)` boundary.
- **Falsification criterion**: Refuted if `PRECISION = 13` and `PRECISION = 6` agree on all MIPs, irreducibility classifications, and `|ΔΦ| <= 1e-4` across all swept `eps` values and states.
