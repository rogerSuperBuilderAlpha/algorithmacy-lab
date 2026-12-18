# Auditing PyPhi 4.0: Eight Reproduced Bugs, Six In-Memory Fixes, and Zero Files Touched on Disk

**Study:** [`org_frontier/studies/pyphi_validation_partition_audit/`](../../org_frontier/studies/pyphi_validation_partition_audit/)  
**Date:** 2026-12-18

When we ran our reversible-gates study (`reversible_vs_irreversible_gates_n4`), something odd happened: a strictly bijective permutation matrix—where every single full-system state has exact in-degree 1—still raised 32 `StateUnreachableError`s on proper subsets. That single anomaly motivated a systematic audit of four core PyPhi 4.0 modules (`validate.py`, `partition.py`, `subsystem.py` / `exceptions.py`, and `new_big_phi/__init__.py`).

Every hypothesis was pre-registered before executing a single line of PyPhi, and every candidate fix was tested strictly in-memory through a reversible `all_patches()` context manager. SHA-256 verification confirmed `0 / 77` PyPhi files were touched on disk, and canonical controls (including the faithful triad `[x1, x0&x2, x1]` at `Φ = 2.000000`) showed `max |ΔΦ| = 0.000000` under the full patch set.

## What We Found

Across 9 pre-registered defect probes, **8 reproduced** and **6 were fixed cleanly in-memory** (one pre-registered hypothesis—a suspected singleton `IndexError` at `new_big_phi/__init__.py:339`—was honestly falsified by NumPy's 1-tuple indexing rules). We also surfaced one bonus bug during `Subsystem` edge-case testing.

1. **Bijective networks fail `state_reachable()` 39.5% of the time (`validate.py:121-132`):**  
   Across 14 strictly bijective maps at `n = 3, 4, 5` (Toffoli, Fredkin, CNOT chains, cyclic shifts, Feistel XOR), **2,052 / 5,200 (39.5%)** proper-subset `Subsystem` constructions raised spurious `StateUnreachableError`s—peaking at **58.3%** (`560 / 960`) on `cyclic_shift_n5`. The cause is simple: `state_reachable()` tests `subsystem.effect_tpm` (already conditioned on background nodes fixed at their *current* state), not the network TPM. Checking unconditioned reachability in `network.tpm` dropped spurious errors to **0 / 5,200** while still catching **3 / 3 (100%)** genuinely unreachable states on a non-bijective `AND` control.

2. **`_cut_matrices(n, symmetric=True)` is asymmetric for `n >= 4` (`partition.py:721-745`):**  
   PyPhi writes the same bit vector into `np.triu_indices(n, k=1)` and `np.tril_indices(n, k=-1)`. Those two index arrays are transpose-paired by coincidence at `n = 2, 3`, but diverge at `n >= 4`. As a result, `GENERAL_BIDIRECTIONAL` produces **32 / 63 (50.8%)** asymmetric cut matrices at `n = 4` and **992 / 1,023 (97.0%)** asymmetric matrices at `n = 5`. Setting `cm = cm + cm.T` restores 100% symmetry.

3. **`k_partitions(collection, k)` returns empty parts when `k > n` (`partition.py:347-368`):**  
   Missing `if k > n: return []` produced **15 failures** across `n = 0..5, k = -1..n+3` (such as `[[[], [0]]]` for `k_partitions([0], 2)`). A one-line guard fixes all 15 cases.

4. **Dead-code `GENERAL` filter in `sia()` (`new_big_phi/__init__.py:352`):**  
   Inside `if partitions is None:`, PyPhi checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. That branch never runs, so `sia(..., partition_scheme="GENERAL")` evaluates non-disconnecting cuts and can return a still-strongly-connected graph as the MIP.

5. **`maximal_complex()` returns `NullPhiStructure` instead of `NullSystemIrreducibilityAnalysis` (`new_big_phi/__init__.py:581`):**  
   When no irreducible complex exists, `maximal_complex()` returns a `NullPhiStructure` object that lacks `.node_indices`, raising `AttributeError` on code expecting a `SystemIrreducibilityAnalysis`.

6. **`StateUnreachableError` doubles its message on pickle/deepcopy (`exceptions.py:13-19`):**  
   Without `__reduce__`, every pickle or `copy.deepcopy` round-trip wraps the error string inside `"The state ... cannot be reached in the given TPM."` again.

7. **Bonus bug: `copy.deepcopy(Subsystem)` breaks `sia()`:**  
   While `pickle` round-trips `Subsystem` cleanly (`|ΔΦ| < 1e-12`), `copy.deepcopy(sub)` strips `ExplicitTPM` subclassing into a plain `numpy.ndarray`, causing `sia(copy.deepcopy(sub))` to crash with `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'`.

8. **Negative raw `sia.phi` and relabeling asymmetries (`new_big_phi/__init__.py`):**  
   We also reproduced **10 / 428** negative raw `sia.phi` values (min `-0.372084` on `NOISY_MAJ`) and **3 / 226** node-relabeling asymmetries on heterogeneous `n = 4` networks—peaking at `0.805012` bits on `(XOR, MAJ, XOR, MAJ)`, where relabeling toggles `Φ` from `0.805012` to `0.000000`.

## Note on the Local Environment

Our Linux box runs with a minimal `graphillion.py` stub in `site-packages` because `graphillion`'s C-extension could not be built here. `graphillion.setset` is only referenced by `combinatorics.py` and `relations.py` and is never called by any whole-system `sia()`, `maximal_complex()`, `validate`, or `partition` code path tested in this audit.
