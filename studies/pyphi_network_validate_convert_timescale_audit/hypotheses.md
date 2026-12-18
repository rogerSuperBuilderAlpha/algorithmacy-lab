# Pre-registered Hypotheses — PyPhi 4.0 Upstream Audit: `network`, `node`, `connectivity`, `convert`, `validate`, `timescale`, and `utils`

**Date:** 2026-12-18
**Study:** `studies/pyphi_network_validate_convert_timescale_audit/`
**Target:** Installed PyPhi 4.0 (`b78d0e342`) at `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (77 `.py` files; **never modified on disk**).
**Environment disclosure:** The virtualenv contains a minimal unused `graphillion.py` stub (`/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`, exposing only `setset`) that is not invoked by any probe or canonical `sia()` computation in this study.

---

## Target Modules & Pre-registered Defect Catalogue

From direct line-by-line inspection of the 7 target modules before running the audit harness, we pre-register 11 distinct upstream PyPhi 4.0 defects (`PYPHI-NVCT-01` through `PYPHI-NVCT-11`):

1. **`PYPHI-NVCT-01` (Critical) — `pyphi/timescale.py:10–54`**:
   - `sparse(matrix, threshold=0.1)` (line 11) inverts the sparsity inequality (`>` instead of `<`), returning `True` for dense matrices and `False` for sparse matrices, and triggers a divide-by-zero `RuntimeWarning`/`NaN` on empty matrices.
   - `run_tpm(tpm, time_scale)` (line 34) passes the state-by-node `tpm` to `sparse()` instead of the state-by-state `sbs_tpm`, and fails to validate `time_scale`.
   - `run_cm(cm, time_scale)` (lines 51–53) uses raw `np.linalg.matrix_power(cm, time_scale)` without per-step boolean clamping, causing silent `int64` overflow (e.g., `run_cm(np.ones((4, 4), dtype=int), 33)` overflows `4^32 = 2^64 ≡ 0 (mod 2^64)` and returns an all-zero connectivity matrix for a complete graph).

2. **`PYPHI-NVCT-02` (High) — `pyphi/network.py:98–106,170–185` & `pyphi/utils.py:75–99`**:
   - Python hash–equality contract violation: `Network._build_cm(None)` creates `float64` ones while `Network(tpm, cm=[[1,1],[1,1]])` creates `int64` ones. `Network.__eq__` uses `np.array_equal` (`True` across dtypes), while `Network.__hash__` hashes raw dtype-dependent bytes via `utils.np_hash`, so `net_none == net_int` is `True` while `hash(net_none) != hash(net_int)` (`len({net_none, net_int}) == 2`).
   - `utils.np_hashable` exhibits the same hash–equality violation across `int64` vs `float64` and across `+0.0` vs `-0.0`, and `np_hashable.__eq__` raises `AttributeError` when compared to non-`np_hashable` objects (e.g., `None`).

3. **`PYPHI-NVCT-03` (High) — `pyphi/network.py:196–200`**:
   - `Network.from_json(cls, json_dict)` mutates the caller's dict in-place via `del json_dict["size"]` (breaking repeated calls with `KeyError: 'size'`), crashes when `"size"` is absent, and hardcodes `Network(**json_dict)` instead of `cls(**json_dict)`.

4. **`PYPHI-NVCT-04` (High) — `pyphi/node.py:147–170,181–205`**:
   - `Node.__eq__` and `Node.__lt__` lack `isinstance(other, Node)` guards, raising `AttributeError` on `node == None`, `node == 0`, and `node < 0` instead of returning `False` / `NotImplemented`.
   - `generate_nodes(..., indices=(1, 2), node_labels=None)` constructs `NodeLabels(None, indices)` of length `len(indices)`, causing `node.label` (`self.node_labels[self.index]`) to raise `IndexError` whenever any subsystem node index `>= len(indices)`.

5. **`PYPHI-NVCT-05` (High) — `pyphi/connectivity.py:11–61,87–178,216–238`**:
   - `block_cm(cm)` falsely classifies irreducible `1 × k` (`[[1, 1]]`, line 140) and `k × 1` (`[[1], [1]]`, line 120) full binary matrices as block-reducible (`True`).
   - Eight functions annotated `cm: ArrayLike` (`subadjacency`, `apply_boundary_conditions_to_cm`, `get_inputs_from_cm`, `get_outputs_from_cm`, `causally_significant_nodes`, `block_cm`, `block_reducible`, `is_full`) raise `TypeError`/`AttributeError` when given Python list-of-lists inputs instead of converting via `np.asarray(cm)`.

6. **`PYPHI-NVCT-06` (High) — `pyphi/convert.py:20–39,54–94,146–170`**:
   - `state2be_index(())` and `state2le_index(())` raise `ValueError`, breaking the inverse contract with `be_index2state(0, 0) == ()` and `le_index2state(0, 0) == ()`.
   - `reverse_bits(i, n)` silently overflows when `i >= 2**n` and raises a cryptic base-2 parse error on `i < 0`.
   - `be2le_state_by_state(tpm)` silently corrupts non-power-of-2 square matrices (e.g., `3×3`) and raises `IndexError` on rectangular `(2^m, 2^n)` state-by-state matrices.

7. **`PYPHI-NVCT-07` (High) — `pyphi/convert.py:218–275,278–391`**:
   - `state_by_state2state_by_node(tpm)` assumes square `(2^N, 2^N)` inputs, causing `sbs2sbn(sbn2sbs(rect_sbn))` to crash with `IndexError` when `n_prev < n_next` and silently drop rows when `n_prev > n_next`.
   - On stochastic square TPMs, `sbs2sbn(sbn2sbs(sbn))` exhibits `~1e-16` floating-point summation drift that breaks exact equality in `ExplicitTPM.infer_cm()`.

8. **`PYPHI-NVCT-08` (High) — `pyphi/validate.py:54–65,155–158`**:
   - `validate.connectivity_matrix(cm)` returns `True` on `cm.size == 0` before checking `ndim == 2` and squareness, silently accepting invalid 1D `(0,)`, non-square `(0, 3)`, and 3D `(0, 2, 3)` empty arrays.
   - `validate.time_scale(time_scale)` silently accepts `bool` (`True`) and non-Python floats (`np.float32(1.5)`), and raises `TypeError` instead of `ValueError` on strings.

9. **`PYPHI-NVCT-09` (High) — `pyphi/validate.py:174–189`**:
   - `validate.coarse_grain(coarse_grain)` silently accepts overlapping state groupings (`((0, 1), (1, 2))`), empty state groupings (`((), (0, 1, 2))`), and groupings with `len(group) != 2` (`((0,), (1,), (99,))`).

10. **`PYPHI-NVCT-10` (Medium) — `pyphi/utils.py:111–120,129–183`**:
    - `is_nonpositive(x)` uses exact `x <= 0` while `is_positive(x)` uses `config.PRECISION`, creating a trichotomy dead zone (`0 < x <= 10^-PRECISION`, e.g. `5e-14`) where both `is_positive(x)` and `is_nonpositive(x)` return `False`.
    - `comb_indices(n, 0)` crashes with `ValueError: cannot reshape array of size 0 into shape (0)`, and `combs(a, 0)` returns 1D shape `(0,)` instead of 2D shape `(1, 0)`.

11. **`PYPHI-NVCT-11` (Medium) — `pyphi/utils.py:186–237,339–350,360–415`**:
    - `all_same` (`all_are_equal`, `all_are_identical`) and `all_extrema` (`all_maxima`, `all_minima`) call `next(seq, sentinel)` directly without `iter(seq)`, crashing with `TypeError` on all Python sequences (`list`, `tuple`, `np.ndarray`).
    - `powerset(..., min_size=None)` crashes with `TypeError` despite documenting `min_size (int | None)`.
    - `assume_integer(np.float32(1.5))` silently truncates to `1`, and `enforce_integer(True, ...)` silently accepts `bool` while emitting a hardcoded `"must be a positive integer"` error for arbitrary `min`.

---

## Pre-registered Hypotheses (H1–H6)

- **H1 (Full Baseline Reproduction):** All 11 pre-registered defects (`PYPHI-NVCT-01` through `PYPHI-NVCT-11`) reproduce deterministically on unmodified installed PyPhi 4.0 (`b78d0e342`) across `>= 90` structured baseline probes, with 100% of targeted failure probes exhibiting the predicted defective behavior.
- **H2 (Timescale & Overflow Severity):** Under `PYPHI-NVCT-01`, `timescale.sparse()` misclassifies 100% of dense matrices (`density > 0.1`) as sparse and 100% of sparse matrices (`0 < density <= 0.1`) as dense, and `timescale.run_cm(np.ones((4, 4), dtype=int), 33)` suffers complete `int64` overflow to an all-zero matrix.
- **H3 (Hash–Equality & Comparison Contract Violations):** Under `PYPHI-NVCT-02` and `PYPHI-NVCT-04`, equivalent `Network` instances differing only in CM dtype (`cm=None` vs `int64` ones) and equivalent `np_hashable` instances (`int64` vs `float64`, `+0.0` vs `-0.0`) violate Python's `a == b => hash(a) == hash(b)` invariant, and `Node.__eq__`/`__lt__` raise `AttributeError` on non-`Node` comparisons.
- **H4 (Validation & Conversion Silent Corruption):** Under `PYPHI-NVCT-06` through `PYPHI-NVCT-09`, `validate.connectivity_matrix`, `validate.time_scale`, and `validate.coarse_grain` silently accept all tested malformed inputs, `convert.be2le_state_by_state` silently corrupts non-power-of-2 matrices, and `convert.sbs2sbn(convert.sbn2sbs(rect))` fails on 100% of rectangular TPMs (`n_prev != n_next`).
- **H5 (Reversible In-Memory Patch Resolution):** Applying the reversible context-manager patches in `patches.py` (`all_patches()`) resolves 100% of patchable defect probes across all 11 defects without modifying any file in `site-packages/pyphi/`, and exiting every patch context restores the exact original function objects and baseline behaviors.
- **H6 (Exact IIT 4.0 `sia()` Invariance):** Running exact IIT 4.0 `pyphi.new_big_phi.sia()` across canonical 2-node and 3-node networks (deterministic and stochastic, multiple topologies and states, `>= 40` exact `sia()` evaluations) yields `max |ΔΦ| = 0.0` bits and 100% identical system cuts/partitions between baseline PyPhi 4.0 and `all_patches()`.

---

## Pre-registered Controls (C1–C3)

- **C1 (Disk Immutability Control):** SHA-256 checksums of all 77 `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` are computed before and after the full audit run; `0` files may differ.
- **C2 (Reversible Teardown Control):** After exiting `all_patches()`, every patched attribute equals its pre-patch object identity (`is`), and a sentinel subset of baseline defects still reproduces on the restored PyPhi runtime.
- **C3 (Canonical Exact `sia()` Invariance Control):** On canonical 2-node (`COPY`, `XOR`, noisy `AND`) and 3-node (`XOR-ring`, `MAJ-ring`, `AND-chain`) networks across all reachable states, `pyphi.new_big_phi.sia()` under `all_patches()` matches baseline PyPhi 4.0 with `max |ΔΦ| == 0.0` and zero cut/state discrepancies.
