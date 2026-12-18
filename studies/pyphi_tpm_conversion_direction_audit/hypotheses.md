# Hypotheses & Pre-Registered Defect Probes: PyPhi TPM, Conversion, Direction, Connectivity & Utils Audit

- **Study**: `pyphi_tpm_conversion_direction_audit`
- **Branch**: `study/dec18-pyphi-tpm-dir-audit`
- **Target**: Pinned PyPhi 4.0 installation (`b78d0e342`) at `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (STRICTLY READ-ONLY on disk; zero files modified)
- **Scope**: Strictly distinct from PR #1695 (`actual` / `new_big_phi` cut audit) and PR #1709 (`validate` / `partition` / `exceptions` audit). This audit targets:
  1. `pyphi/convert.py`
  2. `pyphi/tpm.py` (and its `pyphi/data_structures/array_like.py` base class)
  3. `pyphi/direction.py` (and its `pyphi/jsonify.py` round-trip)
  4. `pyphi/connectivity.py` & `pyphi/utils.py`
- **Runtime constraints**: `/workspace/obgs-venv/bin/python`, `pyphi.config.PROGRESS_BARS = False`, `pyphi.config.PARALLEL = False`, max 2 workers.

---

## Pre-Registered Defect Probes (D1–D11)

Each probe is pre-registered before running any audit code and will be scored as **REPRODUCED** (with minimal standalone reproducer and quantitative evidence) or **FALSIFIED** (if PyPhi handles the edge case cleanly). Where confirmed, a reversible in-memory patch (via a Python context manager) will be prototyped and verified without modifying any file on disk.

### 1. `pyphi/convert.py`

- **D1 — State/index & rectangular/non-power-of-two SBS conversion defects (`convert.py:20-31, 54-94, 164-169, 256-275`)**:
  - `state_by_state2state_by_node(tpm)` uses `S = tpm.shape[-1]; N = int(log2(S))`, ignoring `tpm.shape[0]` and non-power-of-two `S`, causing `IndexError` on rectangular SBS TPMs with `n_prev < n_next`, silent row truncation when `n_prev > n_next`, and silent truncation on non-power-of-two sizes.
  - `be2le_state_by_state(tpm)` assumes a square power-of-two matrix (`N = tpm.shape[0]`), failing on rectangular SBS TPMs.
  - `reverse_bits(i, n)` fails with `ValueError` on negative `i` and silently overflows bit-width `n` when `i >= 2**n`.
  - `state2be_index(())` and `state2le_index(())` crash with `ValueError` on the empty 0-node state `()`.

- **D2 — Multidimensional singleton-axis collapse & SBN↔SBS round-trip behavior (`convert.py:175-191, 348-354`)**:
  - `to_multidimensional(tpm)` computes `n_prev = int(log2(np.prod(tpm.shape[:-1])))` and reshapes to `[2]*n_prev + [n_next]`, silently collapsing singleton axes on conditioned/marginalized multidimensional SBN TPMs (e.g., shape `(2, 1, 2, 3)` → `(2, 2, 3)`).
  - Consequently, lines `353-354` of `state_by_node2state_by_state` (`squeeze_axes`) are unreachable dead code for any valid SBN input, and conditioned multidimensional SBNs lose their axis alignment.
  - Probe float64 precision/rounding drift on `sbs -> sbn -> sbs` and `sbn -> sbs -> sbn` round-trips across stochastic, near-boundary (`1e-12`), and zero-probability/degenerate rows.

### 2. `pyphi/tpm.py` & `pyphi/data_structures/array_like.py`

- **D3 — `ExplicitTPM` probability & shape validation loopholes (`tpm.py:248-310, 407-411`)**:
  - `_validate_probabilities()` checks `np.isclose(np.sum(self._tpm, axis=1), 1.0, atol=1e-15)` without setting `rtol=0.0`, so NumPy's default `rtol=1e-5` silently accepts invalid SBS rows summing to `1.0 ± 9e-6`.
  - `_validate_shape()` and `is_state_by_state()` accept non-power-of-two square matrices (e.g., `3×3`), where `number_of_units` silently truncates `int(math.log2(3)) == 1`.

- **D4 — `ExplicitTPM.conditionally_independent()` tolerance & singleton-axis defects (`tpm.py:329-347`)**:
  - Calls `np.allclose((tpm - there_and_back_again), 0.0)` using hardcoded `atol=1e-8` (and inert `rtol=1e-5` against `0.0`) rather than `config.PRECISION`, producing tolerance mismatches on near-boundary stochastic matrices and coarse-grained macro TPMs (e.g., false negatives when `1e-8 < residual < 10**-PRECISION` and false positives when `config.PRECISION > 8`).
  - Crashes with `ValueError` (broadcast shape mismatch) when called on a conditioned or marginalized multidimensional SBN `ExplicitTPM` that has singleton axes.

- **D5 — `ExplicitTPM.marginalize_out`, `condition_tpm`, and `expand_tpm` edge-case crashes (`tpm.py:349-401, 439-444`)**:
  - `marginalize_out(())` crashes with `IndexError` because `np.array(self.shape)[[]]` creates a `float64` empty index array.
  - `condition_tpm` and `expand_tpm` assume multidimensional layout and fail with `IndexError` / `ValueError` on valid 2D SBN `ExplicitTPM` instances.
  - `condition_tpm` silently accepts negative state values (e.g., `-1` indexes state `1`) instead of validating binary states `{0, 1}`.

- **D6 — `ExplicitTPM` subclass stripping under copy/NumPy operations, NumPy 2.x `__array__`, & exact-float `infer_edge` (`tpm.py:157-236, 461-476`; `array_like.py:24-84`)**:
  - `copy.copy(tpm)`, `copy.deepcopy(tpm)`, and `np.copy(tpm)` strip `ExplicitTPM` subclassing and return raw `np.ndarray`.
  - `ArrayLike.__array__(self, dtype=None)` lacks the `copy=None` parameter required by NumPy 2.x `np.asarray(tpm, copy=True)` / `np.array(tpm, copy=True)`.
  - `ExplicitTPM.infer_edge` (`tpm.py:473`) uses exact float `!=` without tolerance, so `1e-16` floating-point perturbation creates phantom causal edges in `infer_cm()`.

### 3. `pyphi/direction.py`

- **D7 — `Direction` enum `flip()`, `__format__`, `order()`, and serialization/comparison edge cases (`direction.py:1-63`)**:
  - `Direction.BIDIRECTIONAL.flip()` silently returns `Direction.CAUSE` instead of raising `ValueError` (or remaining `BIDIRECTIONAL`).
  - `Direction.__format__ = object.__format__` raises `TypeError` on standard format specs (e.g., `f"{Direction.CAUSE:d}"`, `f"{Direction.CAUSE:>10}"`) despite `Direction` inheriting from `IntEnum`.
  - Probe `Direction.order()` on `CAUSE`, `EFFECT`, and `BIDIRECTIONAL`, `pyphi.jsonify.dumps/loads` round-trip, and `IntEnum` hashing/equality collisions with plain integers (`Direction.CAUSE == 0`, `{Direction.CAUSE: "a", 0: "b"}`).

### 4. `pyphi/connectivity.py` & `pyphi/utils.py`

- **D8 — `connectivity.py` `ArrayLike` contract & rectangular CM bugs (`connectivity.py:11-61`)**:
  - `subadjacency`, `apply_boundary_conditions_to_cm`, `get_inputs_from_cm`, `get_outputs_from_cm`, and `causally_significant_nodes` annotate `cm: ArrayLike` but crash with `TypeError`/`AttributeError` when given Python nested lists.
  - `get_outputs_from_cm` (`connectivity.py:52`) loops over `range(cm.shape[0])` instead of `range(cm.shape[1])`, failing or truncating on rectangular CMs.

- **D9 — `block_cm`, `is_strong`, `is_weak`, `causally_significant_nodes`, and `is_full` graph & non-boolean CM defects (`connectivity.py:55-239`)**:
  - `block_cm` returns false positive `True` on irreducible 1-row/1-column matrices (`[[1, 1]]`, `[[1], [1]]`, `[[1]]`) and on non-boolean row-stochastic float CMs (`[[0.5, 0.5], [0.5, 0.5]]`, where `cm.sum(1) == 1` triggers line 120).
  - `is_strong` and `is_weak` return `True` on an empty `0×0` graph (`num_components == 0 < 2`).
  - `causally_significant_nodes` and `is_full` use `cm.sum(...)` instead of `(cm != 0).any(...)`, so signed/non-boolean CMs with cancelling weights (e.g., `[-1.0, +1.0]`) falsely report zero connectivity.

- **D10 — `utils.py` `np_hash`/`np_hashable`, `is_positive`/`is_nonpositive`, `combs`/`comb_indices`, and `all_states` defects (`utils.py:45-183`)**:
  - `np_hash` ignores `shape` and `dtype` and hashes raw IEEE-754 bytes: `np_hashable(np.array([-0.0])) == np_hashable(np.array([0.0]))` is `True` while their hashes differ (violating Python's `a == b => hash(a) == hash(b)` contract), and arrays of different shapes/dtypes with identical byte buffers collide.
  - `is_positive(x)` and `is_nonpositive(x)` both return `False` for `0 < x <= 10**(-config.PRECISION)` (non-complementary predicates).
  - `combs(a, 0)` returns 1D `float64` shape `(0,)` instead of shape `(1, 0)` with `a.dtype`; `comb_indices(n, 0)` crashes with `ValueError`.
  - Probe `all_states(0)` (yields empty iterator vs `()`) and `all_states(-1)`.

- **D11 — `utils.py` `powerset`, `all_same`, and `all_extrema` defects (`utils.py:186-237, 360-411`)**:
  - `powerset(seq, reverse=True)` reverses elements *inside* each tuple (`(3, 2, 1)` instead of `(1, 2, 3)`) and `min_size < 0` raises `ValueError`.
  - `all_same` and `all_extrema` call `next(seq, sentinel)` without `iter(seq)`, crashing with `TypeError` on any non-iterator sequence (`list`, `tuple`).

---

## Controls & Verification Criteria (C1–C3)

- **C1 (3-node IIT 4.0 `sia()` parity)**: Exact `pyphi.new_big_phi.sia()` across all `2^3 = 8` states on canonical 3-node `XOR`, `AND`, and `MAJ` networks (`eps = 0.05`), unpatched vs. with `all_patches()` active. **Pass criterion**: `max |ΔΦ| == 0.0` and 100% identical winning cuts/mechanisms, plus clean unpatch verification after exiting the context manager.
- **C2 (4-node IIT 4.0 `sia()` parity)**: Exact `pyphi.new_big_phi.sia()` across all `2^4 = 16` states on 4-node cyclic feedback `XOR`, `AND`, and `MAJ` networks (`eps = 0.05`), unpatched vs. with `all_patches()` active. **Pass criterion**: `max |ΔΦ| == 0.0` and 100% identical winning cuts/mechanisms.
- **C3 (On-disk read-only integrity)**: SHA-256 checksums of all 77 `pyphi/**/*.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` recorded before and after the audit. **Pass criterion**: `0/77` files modified (and disclose the pre-existing unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub in `FINDINGS.md`).
