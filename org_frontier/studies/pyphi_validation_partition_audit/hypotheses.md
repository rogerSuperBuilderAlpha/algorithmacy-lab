# Pre-Registered Hypotheses: PyPhi 4.0 Validation, Partition, and Subsystem Audit

**Study:** `pyphi_validation_partition_audit`  
**Date:** 2026-12-18  
**Target Package:** PyPhi 4.0 (pinned commit `b78d0e342`, 77 `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`)  
**Status:** Pre-registered BEFORE executing any PyPhi code.

## Motivation

During `reversible_vs_irreversible_gates_n4` (PR #1694), a strictly bijective permutation TPM (in-degree 1 for every full-system state) unexpectedly raised 32 subset `StateUnreachableError`s via `validate.py:121-132` (invoked from `subsystem.py:110-111`), distorting mean winning `Φ` from `1.239380` to `0.978759` bits. Simultaneously, live runs logged `StateUnreachableError` pickle message doubling, negative raw `sia.phi` values, and node-relabeling asymmetries.

This study performs a systematic, empirically grounded upstream bug audit and reversible in-memory patch verification across four core PyPhi 4.0 modules:
1. `pyphi/validate.py` (`state_reachable`, lines 121–132)
2. `pyphi/partition.py` (`_cut_matrices`, `k_partitions`, `bipartition`, `mip_partitions`, `general_bidirectional`)
3. `pyphi/subsystem.py` & `pyphi/exceptions.py` (`Subsystem.__init__`, `proper_state`, `effect_tpm`, `cause_tpm`, `cut_matrix`, pickle/deepcopy, `StateUnreachableError`)
4. `pyphi/new_big_phi/__init__.py` (`sia`, `maximal_complex`, `NullPhiStructure`, negative raw `sia.phi`, relabeling invariance)

## Pre-Registered Hypotheses

### H1 — `validate.py:121-132` (`state_reachable`) False-Unreachable Bug on Bijective TPMs
- **Prediction:** Across strictly bijective permutation TPMs at `n = 3, 4, 5` (Toffoli, Fredkin, CNOT-chain, cyclic bit-shift, XOR-rotation), where every full-system state has exact in-degree 1 in `network.tpm`, `validate.state_reachable(subsystem)` checks `subsystem.effect_tpm` (conditioned on background nodes fixed at `subsystem.state`) rather than unconditioned reachability in `network.tpm`. Consequently:
  1. `Subsystem` construction with `VALIDATE_SUBSYSTEM_STATES = True` will spuriously raise `StateUnreachableError` on **> 20%** of proper-subset `(subset, state)` evaluations across these bijective maps.
  2. `maximal_complex()` will suffer non-zero `Φ` and winning-subset distortion between `VALIDATE_SUBSYSTEM_STATES = True` and `False`.
  3. A reversible in-memory fix checking reachability of `subsystem.state` in `subsystem.network.tpm` (or verifying existence of any predecessor state reaching `subsystem.proper_state`) will eliminate **100%** of false-unreachable errors on bijective maps while still rejecting genuinely unreachable states (in-degree 0 in `network.tpm`).

### H2 — `partition.py` Symmetry Violation in `_cut_matrices(n, symmetric=True)` and `k_partitions` Edge-Case Bug
- **Prediction:**
  1. Because `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)` are row-major rather than transpose-paired for `n >= 4`, `_cut_matrices(n, symmetric=True)` will produce **0%** asymmetric matrices at `n = 2, 3`, but **> 50%** asymmetric cut matrices (`cm != cm.T`) at `n = 4` and `n = 5`, directly corrupting `GENERAL_BIDIRECTIONAL` partitions.
  2. `k_partitions(collection, k)` lacks a `k > n` guard and will yield invalid empty-part partitions at `k = n + 1` and raise `IndexError` (or corrupt output) for `k > n + 1`.
  3. A reversible in-memory fix constructing `cm = cm + cm.T` from `triu_indices` and guarding `if k > n: return []` will yield **100%** symmetric matrices across `n = 1..5` and exact Stirling-number counts `S(n, k)` with `0` partitions for `k > n`.

### H3 — `exceptions.py:13-19` Pickle/Deepcopy Message Doubling & `subsystem.py` Edge Cases
- **Prediction:**
  1. `pickle.loads(pickle.dumps(StateUnreachableError(state)))` and `copy.deepcopy(StateUnreachableError(state))` will double the formatted error message on every round-trip and corrupt `.state` from `tuple` to `str`.
  2. Defining `__reduce__` on `StateUnreachableError` in-memory will preserve `e.state` as a tuple and keep `str(e)` invariant across repeated pickle/deepcopy round-trips.
  3. Auditing `Subsystem` construction on empty, singleton, disconnected, and degenerate/non-binary TPMs will characterize exact validation and pickle/deepcopy behavior without mutating on-disk PyPhi.

### H4 — `new_big_phi/__init__.py` Structural Bugs, Negative Raw `sia.phi`, and Relabeling Asymmetry
- **Prediction:**
  1. **Singleton `IndexError` (`new_big_phi/__init__.py:339`):** Calling `sia()` on any singleton subsystem with node index `>= 1` (e.g., `nodes=(1,)`) will raise `IndexError` due to chained indexing `subsystem.cm[subsystem.node_indices][subsystem.node_indices]`.
  2. **Dead-code `GENERAL` filter (`new_big_phi/__init__.py:352`):** Because `if partitions == "GENERAL":` sits inside `if partitions is None:`, `sia(..., partition_scheme="GENERAL")` will fail to filter non-disconnecting cuts.
  3. **`NullPhiStructure.node_indices` `AttributeError` (`new_big_phi/__init__.py:581`):** On networks with no irreducible complexes, `maximal_complex()` returns `NullPhiStructure()` (which lacks `.node_indices`), raising `AttributeError` on `.node_indices` access, whereas non-empty results return `SystemIrreducibilityAnalysis`.
  4. **Negative raw `sia.phi` & relabeling asymmetry:** Across `n = 3, 4, 5` networks (`MAJ`, `AND`, `XOR`), GID evaluation will produce strictly negative raw `sia.phi < 0` values and measurable node-relabeling asymmetries (`|ΔΦ| > 1e-9`) under permutation of node indices.

### H5 — Controls, Reversibility, and Zero On-Disk Modification
- **C1 (Unaffected Canonical Control Invariance):** Applying the full `all_patches()` context manager must produce `max |ΔΦ| = 0.0` on canonical unaffected controls (faithful triad `[x1, x0&x2, x1]` and standard reachable 3-node IIT networks).
- **C2 (Strict Reversibility):** Exiting `all_patches()` must restore every patched symbol to its exact original object identity.
- **C3 (`0/77` On-Disk Immutability):** SHA-256 digests of all 77 `.py` files in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` must remain identical before and after the audit (`0/77` files modified).
