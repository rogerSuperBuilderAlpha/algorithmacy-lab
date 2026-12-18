# Findings: PyPhi 4.0 TPM, Conversion, Direction, Connectivity & Utils Audit

- **Study**: `pyphi_tpm_conversion_direction_audit`
- **Branch**: `study/dec18-pyphi-tpm-dir-audit`
- **Target**: Pinned PyPhi `1.2.1.dev1470+gb78d0e342` on Python 3.13 / NumPy `2.5.5` (`config.PRECISION = 13`, `PROGRESS_BARS = False`, `PARALLEL = False`)
- **Scope**: Strictly distinct from PR #1695 (`actual` / `new_big_phi` cut audit) and PR #1709 (`validate` / `partition` / `exceptions` audit). Targets `pyphi/convert.py`, `pyphi/tpm.py` (+ `pyphi/data_structures/array_like.py`), `pyphi/direction.py`, `pyphi/connectivity.py`, and `pyphi/utils.py`.
- **Reproducibility**: `/workspace/obgs-venv/bin/python studies/pyphi_tpm_conversion_direction_audit/audit.py --write-results` (full run: `20.75 s`; `--quick`: `5.25 s`). All numbers below trace directly to `results/audit_results.json` and `results/defect_summary.csv`.

---

## Executive Summary

- **Pre-registered defect probes reproduced**: **11 / 11** (`D1–D11`), with honest disclosure of 4 sub-probes that did *not* fail on NumPy 2.5.5 / PyPhi `b78d0e342` (see *Falsified Sub-Probes* below).
- **Reversible in-memory fixes verified**: **11 / 11** resolved under `all_patches()` context manager, with **100% clean restoration** (`UNPATCH RESTORED CLEAN: True`) on context exit.
- **Controls C1–C3 (all PASS)**:
  - **C1 (`n = 3` exact `sia()` parity)**: `24` state evaluations (`XOR`, `AND`, `MAJ` × 8 states, `eps = 0.05`), unpatched vs. `all_patches()` → `max |ΔΦ| = 0.0`, `0` partition mismatches.
  - **C2 (`n = 4` exact `sia()` parity)**: `48` state evaluations (`XOR`, `AND`, `MAJ` × 16 states, `eps = 0.05`), unpatched vs. `all_patches()` → `max |ΔΦ| = 0.0`, `0` partition mismatches (total `144` exact `sia()` calls: 72 unpatched + 72 patched).
  - **C3 (On-disk read-only integrity)**: SHA-256 checksums of all **77 / 77** `pyphi/**/*.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` matched bit-for-bit before and after the audit (**0 / 77 modified**; manifest saved in `results/pyphi_sha256_manifest.json`).
- **Environment disclosure (`graphillion.py` stub)**: The box's virtual environment contains a pre-existing, unused 401-byte stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` (raising `RuntimeError` if `setset` is instantiated because `graphillion` could not be built on this Linux box). Neither whole-system `sia()` nor any code path in this audit imports or invokes `graphillion`.

---

## Defect-by-Defect Results (D1–D11)

| ID | Module & Exact Lines | Unpatched Behavior (Empirical) | In-Memory Fix (`all_patches()`) | Status |
|---|---|---|---|---|
| **D1** | `convert.py:20-31, 54-94, 164-169, 256-275` | `state_by_state2state_by_node` crashes with `IndexError` on `(2, 4)` rectangular SBS and silently truncates `(4, 2)` to shape `(2, 1)`; `be2le_state_by_state` crashes with `IndexError` on `(4, 2)`; `reverse_bits(4, 2)` silently overflows returning `1`; `state2le_index(())` / `state2be_index(())` raise `ValueError`. | Power-of-2 rectangular SBS support, bounds-checked `reverse_bits`, and empty-tuple `0` return. | **Reproduced & Fixed** |
| **D2** | `convert.py:175-191, 348-354` | `to_multidimensional` collapses conditioned/marginalized multidimensional SBN shape `(2, 1, 2, 3)` → `(2, 2, 3)`, dropping the singleton axis and making `state_by_node2state_by_state:353-354` dead code. SBN↔SBS round-trip float64 drift is `1.39e-17`; conditionally dependent SBS loses `0.25` max error. | Preserve existing multidimensional SBN arrays with singleton axes `{1, 2}`. | **Reproduced & Fixed** |
| **D3** | `tpm.py:248-310, 407-411` | `_validate_probabilities()` calls `np.isclose(..., 1.0, atol=1e-15)` with default `rtol=1e-5`, silently accepting non-stochastic SBS rows summing to `1.0 ± 9e-6`. `is_state_by_state()` returns `True` on a `3×3` matrix, `number_of_units` silently truncates `int(log2(3)) = 1`, and `validate=True` crashes with a broadcast `ValueError` instead of a shape error. | Pass `rtol=0.0, atol=1e-12` in `_validate_probabilities`; require power-of-2 square shape in `is_state_by_state` & `_validate_shape`. | **Reproduced & Fixed** |
| **D4** | `tpm.py:329-347` | `conditionally_independent()` hardcodes `np.allclose(..., 0.0)` (`atol=1e-8`, inert `rtol`), ignoring `config.PRECISION`: at default `PRECISION=13` (`1e-13`), a `5e-9` conditionally dependent perturbation is **falsely accepted**; at `PRECISION=6` (`1e-6`), a `5e-8` coarse-grained/near-boundary drift is **falsely rejected**; on conditioned multidimensional SBN `(1, 2, 2, 3)`, it crashes with `IndexError`. | Use `atol = 10**(-config.PRECISION), rtol = 0.0` and squeeze singleton axes before SBN↔SBS comparison. | **Reproduced & Fixed** |
| **D5** | `tpm.py:349-401, 439-444` | `condition_tpm({1: 0})` on valid 2D SBN `(4, 2)` crashes with `IndexError`; `condition_tpm({0: -1})` silently accepts negative state `-1` (indexing state `1`); `expand_tpm()` on 2D SBN `(4, 2)` crashes with broadcast `ValueError`. | Auto-convert 2D SBN to multidimensional in `condition_tpm`/`expand_tpm`; validate binary state `{0, 1}`. | **Reproduced & Fixed** |
| **D6** | `tpm.py:157-236, 461-476`; `data_structures/array_like.py:14-84` | `copy.deepcopy(ExplicitTPM)` strips subclassing and returns raw `np.ndarray`; `np.copy(ExplicitTPM)` crashes with `TypeError: no implementation found for 'numpy.copy' on types that implement __array_function__`; `infer_edge` (`tpm.py:473`) uses exact `!=` so a `1e-16` float perturbation creates **2 phantom causal edges** in `infer_cm()`. | Implement `ExplicitTPM.__copy__`/`__deepcopy__`, add `np.copy` to `ArrayLike._TYPE_CLOSED_FUNCTIONS`, and use `math.isclose(..., abs_tol=10**(-config.PRECISION))` in `infer_edge`. | **Reproduced & Fixed** |
| **D7** | `direction.py:1-63` | `Direction.BIDIRECTIONAL.flip()` (`direction.py:58-63`) silently returns `Direction.CAUSE` instead of raising `ValueError`; `Direction.__format__ = object.__format__` (`direction.py:25`) raises `TypeError` on `f"{Direction.CAUSE:d}"` and `f"{Direction.CAUSE:>8}"`. | Raise `ValueError` on `BIDIRECTIONAL.flip()`; delegate numeric specs to `int.__format__` and string specs to `str.__format__(self.name, spec)`. | **Reproduced & Fixed** |
| **D8** | `connectivity.py:11-61` | All 5 functions annotated `cm: ArrayLike` (`subadjacency`, `apply_boundary_conditions_to_cm`, `get_inputs_from_cm`, `get_outputs_from_cm`, `causally_significant_nodes`) crash with `TypeError`/`AttributeError` on Python nested lists; `get_outputs_from_cm` (`connectivity.py:52`) loops over `range(cm.shape[0])` instead of `range(cm.shape[1])`, silently dropping node `2` on a `2×3` CM. | Coerce `np.asarray(cm)` across `connectivity.py`; iterate `range(cm.shape[1])` in `get_outputs_from_cm`. | **Reproduced & Fixed** |
| **D9** | `connectivity.py:55-239` | `block_cm` returns false positive `True` on irreducible `[[1, 1]]`, `[[1], [1]]`, `[[1]]`, and non-boolean row-stochastic `[[0.5, 0.5], [0.5, 0.5]]`; `is_strong` & `is_weak` return `True` on empty `0×0` graph (`0 < 2`); `causally_significant_nodes` returns `[]` and `is_full` returns `False` on signed CM `[[1, -1], [-1, 1]]` because `cm.sum()` cancels. | Binarize `cm != 0`, use bipartite BFS in `block_cm`, return `False` for `0×0` in `_connected`, and use `(cm != 0).any(...)` in `causally_significant_nodes`/`is_full`. | **Reproduced & Fixed** |
| **D10** | `utils.py:75-183` | `np_hashable(np.array([-0.0])) == np_hashable(np.array([0.0]))` is `True` while `hash(...)` differs (violating Python's hash contract); `np_hash` collides on `(2, 2)` vs `(4,)` `int32` and `(1,)` `float64` vs `(2,)` `int32`; at `PRECISION=13`, `is_positive(1e-14)` and `is_nonpositive(1e-14)` are BOTH `False`; `combs(a, 0)` returns `float64` shape `(0,)` instead of `(1, 0)`; `comb_indices(3, 0)` crashes with `ValueError`. | Canonicalize `-0.0 -> +0.0` and include `shape`+`dtype` in `np_hash`; define `is_nonpositive(x) = not is_positive(x)`; return shape `(1, 0)` for `r=0`/`k=0`. | **Reproduced & Fixed** |
| **D11** | `utils.py:186-237, 360-411` | `powerset([1, 2, 3], reverse=True)` yields `(3, 2, 1)` first (reversing elements *inside* tuples); `all_same` and `all_extrema` (`all_maxima`, `all_minima`) crash with `TypeError: 'list' object is not an iterator` when passed a `list` or `tuple`. | Reverse combination order without reversing `iterable`; call `iter(seq)` in `all_same` and `all_extrema`. | **Reproduced & Fixed** |

---

## Falsified / Non-Reproducing Sub-Probes (Honest Reporting)

Four sub-probes pre-registered in `hypotheses.md` did **not** fail on pinned PyPhi `b78d0e342` + NumPy `2.5.5`:
1. **D5 (`marginalize_out(())`)**: On NumPy `2.5.5`, `np.array(self.shape)[[]]` did not raise `IndexError`, and `marginalize_out(())` returned shape `(2, 2, 2)` cleanly.
2. **D6 (`copy.copy(ExplicitTPM)` and `np.array(t_ex, copy=True)`)**: Shallow `copy.copy` preserved `ExplicitTPM` and `np.array(t_ex, copy=True)` succeeded on NumPy `2.5.5` (the confirmed D6 failures were `copy.deepcopy`, `np.copy`, and `infer_edge`).
3. **D7 (`Direction.order` and `jsonify` round-trip)**: `Direction.BIDIRECTIONAL.order((0,), (1,))` properly raised `ValueError` via `validate.direction()`, and `jsonify.loads(jsonify.dumps(Direction.CAUSE)) is Direction.CAUSE` succeeded (`True`). Note that `Direction.CAUSE == 0` and `hash(Direction.CAUSE) == hash(0)` hold by design of Python's `IntEnum`.
4. **D10 (`all_states(0)`)**: Returns an empty generator `[]`, which is intentional in `utils.py:59-60`.

---

## Ready-to-File Upstream Issue / PR Summaries for `wmayner/pyphi`

1. **PR 1 (`pyphi/convert.py` — D1, D2)**: Validate power-of-2 shapes and support rectangular `(2^n_prev, 2^n_next)` SBS TPMs in `state_by_state2state_by_node` and `be2le_state_by_state`; bounds-check `reverse_bits`; handle `()` in `state2le_index`/`state2be_index`; preserve singleton axes in `to_multidimensional`.
2. **PR 2 (`pyphi/tpm.py` & `pyphi/data_structures/array_like.py` — D3, D4, D5, D6)**: Add `rtol=0.0` to `_validate_probabilities`; enforce power-of-2 square shapes in `is_state_by_state`/`_validate_shape`; align `conditionally_independent` and `infer_edge` tolerances with `config.PRECISION` and handle singleton axes; add `__copy__`/`__deepcopy__` to `ExplicitTPM` and `np.copy` to `ArrayLike._TYPE_CLOSED_FUNCTIONS`; validate binary states in `condition_tpm`.
3. **PR 3 (`pyphi/direction.py` — D7)**: Raise `ValueError` in `Direction.BIDIRECTIONAL.flip()` and implement `Direction.__format__` to support both string and integer format specs.
4. **PR 4 (`pyphi/connectivity.py` — D8, D9)**: Coerce `np.asarray(cm)` for `ArrayLike` compliance; fix `cm.shape[1]` in `get_outputs_from_cm`; fix `block_cm` on 1-row/1-col and float CMs via binarized bipartite BFS; return `False` for `0×0` graphs in `_connected`; use `(cm != 0).any(...)` in `causally_significant_nodes` and `is_full`.
5. **PR 5 (`pyphi/utils.py` — D10, D11)**: Include `shape`, `dtype`, and `-0.0 -> +0.0` canonicalization in `np_hash`; make `is_nonpositive` the exact complement of `is_positive`; fix `r=0`/`k=0` in `combs`/`comb_indices`; preserve tuple element order in `powerset(..., reverse=True)`; call `iter(seq)` in `all_same` and `all_extrema`.
