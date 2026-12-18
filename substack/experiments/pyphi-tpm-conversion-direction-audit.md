# Auditing PyPhi's Foundation Layer: 11 Confirmed Bugs Across TPM Conversion, Direction, Connectivity, and Utilities

*Study: `studies/pyphi_tpm_conversion_direction_audit/` | Pinned PyPhi `1.2.1.dev1470+gb78d0e342` | Controls C1–C3 PASS (`max |ΔΦ| = 0.0`, `0/77` files modified on disk)*

When you run thousands of Integrated Information Theory (IIT 4.0) experiments in PyPhi, most bugs that bite you are not deep in the partition solver—they sit quietly in the plumbing underneath it: TPM format conversions, stochastic matrix validation, graph connectivity helpers, and array hashing.

Following our earlier upstream audits of PyPhi's cut/repertoire layer (PR #1695) and validation/partition layer (PR #1709), we pre-registered **11 defect probes (D1–D11)** across five core utility modules—`convert.py`, `tpm.py` (with `data_structures/array_like.py`), `direction.py`, `connectivity.py`, and `utils.py`—and tested every single one on pinned PyPhi `b78d0e342` without touching a single file on disk.

## What We Found: 11 / 11 Probes Reproduced, 11 / 11 Fixed In Memory

Every pre-registered probe reproduced concrete defects:

1. **Rectangular & degenerate TPM conversions (`convert.py`, D1–D2)**: `state_by_state2state_by_node` crashes with `IndexError` on a `(2, 4)` rectangular TPM and silently truncates a `(4, 2)` TPM to `(2, 1)`. `be2le_state_by_state` crashes on `(4, 2)`. `reverse_bits(4, 2)` silently overflows and returns `1`. `to_multidimensional` silently collapses singleton axes on conditioned multidimensional SBN TPMs (`(2, 1, 2, 3)` → `(2, 2, 3)`), turning lines `353–354` of `state_by_node2state_by_state` into unreachable dead code.
2. **Validation loopholes & tolerance drift (`tpm.py`, D3–D5)**: `_validate_probabilities` calls `np.isclose(..., 1.0, atol=1e-15)` without setting `rtol=0.0`, so NumPy's default `rtol=1e-5` silently accepts invalid rows summing to `1.000009`. `is_state_by_state` accepts a `3×3` matrix and silently reports `number_of_units == 1`. `conditionally_independent` hardcodes `atol=1e-8` instead of `config.PRECISION` (default `13`), falsely accepting a `5e-9` conditionally dependent perturbation at `PRECISION=13` and falsely rejecting a `5e-8` drift at `PRECISION=6`, while crashing on conditioned multidimensional SBNs. `condition_tpm` and `expand_tpm` fail on valid 2D SBN `ExplicitTPM`s, and `condition_tpm({0: -1})` silently accepts `-1` as state `1`.
3. **Broken copies & phantom causal edges (`tpm.py` & `array_like.py`, D6)**: `copy.deepcopy(ExplicitTPM)` strips the wrapper and returns a raw `np.ndarray`; `np.copy(ExplicitTPM)` crashes with `TypeError` because `np.copy` is missing from `ArrayLike._TYPE_CLOSED_FUNCTIONS`; and `infer_edge` uses exact `!=`, so a `1e-16` floating-point perturbation injects **2 phantom causal edges** into `infer_cm()`.
4. **Silent `Direction.BIDIRECTIONAL.flip()` (`direction.py`, D7)**: Calling `Direction.BIDIRECTIONAL.flip()` silently returns `Direction.CAUSE` instead of raising `ValueError`, and `Direction.__format__ = object.__format__` crashes on `f"{Direction.CAUSE:d}"` and `f"{Direction.CAUSE:>8}"`.
5. **Graph connectivity & non-boolean CMs (`connectivity.py`, D8–D9)**: Five functions annotated `cm: ArrayLike` crash on nested Python lists; `get_outputs_from_cm` loops over `cm.shape[0]` instead of `cm.shape[1]`; `block_cm` returns false positives on irreducible `[[1, 1]]`, `[[1], [1]]`, `[[1]]`, and row-stochastic `[[0.5, 0.5], [0.5, 0.5]]`; `is_strong`/`is_weak` return `True` on an empty `0×0` graph; and `causally_significant_nodes`/`is_full` cancel out signed weights `[[1, -1], [-1, 1]]`.
6. **Hash contract & combinatorics (`utils.py`, D10–D11)**: `np_hashable(np.array([-0.0])) == np_hashable(np.array([0.0]))` is `True` while their hashes differ (breaking Python dicts/sets), and `np_hash` ignores `shape` and `dtype`. At default `PRECISION=13`, `is_positive(1e-14)` and `is_nonpositive(1e-14)` are both `False`. `combs(a, 0)` returns `float64` shape `(0,)` and `comb_indices(3, 0)` crashes. `powerset([1, 2, 3], reverse=True)` reverses the elements *inside* tuples (`(3, 2, 1)`), and `all_same`/`all_extrema` crash on plain lists.

## Zero Regressions on IIT 4.0

We prototyped reversible in-memory fixes for all **11 / 11** defect classes inside a Python context manager (`all_patches()`) and ran **144 exact `sia()` evaluations** (72 unpatched + 72 patched) across 3-node (`n = 3`, 24 states) and 4-node (`n = 4`, 48 states) `XOR`, `AND`, and `MAJ` networks:
- **C1 (`n = 3`)**: `max |ΔΦ| = 0.0`, `0` partition mismatches.
- **C2 (`n = 4`)**: `max |ΔΦ| = 0.0`, `0` partition mismatches.
- **C3 (Disk integrity)**: `0 / 77` `pyphi/**/*.py` files modified (SHA-256 verified before and after).

Full reproducers, JSON/CSV artifacts, and five ready-to-file upstream PR summaries for `wmayner/pyphi` live in `studies/pyphi_tpm_conversion_direction_audit/`.
