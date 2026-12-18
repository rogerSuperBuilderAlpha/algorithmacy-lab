# Backlog: PyPhi 4.0 Upstream PRs & Follow-Up Audits

## Ready-to-Open Upstream PyPhi PRs (Ranked)

1. **PYPHI-PR-01 (Critical):** Fix `if partitions == "GENERAL":` -> `if partition_scheme == "GENERAL":` in `pyphi/new_big_phi/__init__.py:352` (fixes 100% false zeros under `GENERAL`).
2. **PYPHI-PR-02 (High):** Fix `maximal_complex()` default `NullPhiStructure()` -> `NullSystemIrreducibilityAnalysis()` in `pyphi/new_big_phi/__init__.py:581`.
3. **PYPHI-PR-03 (High):** Fix `NullSystemIrreducibilityAnalysis._repr_columns()` crashes on `node_labels=None` and `columns.append` -> `columns.extend` in `pyphi/new_big_phi/__init__.py:179-191`.
4. **PYPHI-PR-04 (High):** Respect `config.SHORTCIRCUIT_SIA` in `MapReduce(..., shortcircuit_func=...)` in `pyphi/new_big_phi/__init__.py:390` so callers can recover permutation-invariant negative `sia.phi`.
5. **PYPHI-PR-05 (Medium):** Emit `PyPhiWarning` (or expose an explicit tie-resolution policy) when `system_intrinsic_information()` returns multiple tied cause/effect states in `sia()`.
6. **PYPHI-PR-06 (Medium):** Guard `from graphillion import setset` with `try/except ImportError` in `pyphi/combinatorics.py:9` and `pyphi/relations.py:9` for Python 3.13 compatibility.
7. **PYPHI-PR-07 (Medium):** Add exact zero-TV directional-cut pre-ordering before full `SET_UNI/BI` enumeration on strongly-connected subsystems (113x speedup at `n = 5`, 0 false zeros).
8. **PYPHI-PR-08 (Low):** Default `n=None` in `GeneralKCut.cut_matrix(self, n=None)` in `pyphi/models/cuts.py:301`.

## Open Follow-Up Questions

- **Canonical tie-breaking for `system_intrinsic_information()` + `maximal_complex()`:** Test whether maximizing or minimizing `sia.phi` across all tied `(cause, effect)` states restores 100% permutation invariance on the 21 residual `H2b` pairs and eliminates the 11/72 `maximal_complex()` cardinality flips.
- **`GENERAL` cut normalization on the all-zeros cut:** Even after fixing line 352, `GeneralKCut.normalization_factor()` still divides by `np.sum(self._cut_matrix)` without guarding against zero-weight cuts; add an explicit guard or `ValueError` upstream.
