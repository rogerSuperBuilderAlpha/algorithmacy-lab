# Eleven Bugs Hiding in PyPhi 4.0's Core Utilities—and How to Fix Them Without Touching Φ

**Date:** December 18, 2026
**Study:** [`studies/pyphi_network_validate_convert_timescale_audit/`](../../studies/pyphi_network_validate_convert_timescale_audit/)

When you run thousands of Integrated Information Theory (IIT 4.0) experiments through PyPhi, you quickly learn that the sharpest bugs are rarely inside the famous `sia()` solver itself. They hide in the everyday plumbing around it: the functions that build networks, validate inputs, convert transition matrices, step connectivity across timescales, and hash NumPy arrays.

In this study, we audited seven previously untested core modules of PyPhi 4.0 (commit `b78d0e342`): `network.py`, `node.py`, `connectivity.py`, `convert.py`, `validate.py`, `timescale.py`, and `utils.py`. Following a strict pre-registration protocol, we read the source line by line, registered 11 specific defects (`PYPHI-NVCT-01` through `PYPHI-NVCT-11`) before running any code, and tested them with 117 automated probes and 11 reversible in-memory patches—never modifying a single PyPhi file on disk (`0/77` files changed, verified by SHA-256).

## The Headline Bugs

1. **`timescale.py` is upside down and silently overflows to zero (`PYPHI-NVCT-01`, Critical).**
   `timescale.sparse(matrix, threshold=0.1)` checks `nonzero / size > threshold` instead of `<`. It labels dense matrices "sparse" and sparse matrices "dense," warns on empty matrices, and in `run_tpm()` inspects the state-by-node TPM instead of the state-by-state TPM. Worse, `run_cm(cm, time_scale)` raises integer adjacency matrices to `time_scale` with raw `np.linalg.matrix_power`: on a 4-node complete graph at `time_scale = 33`, `4^32 = 2^64` wraps around `int64` to `0`, turning a fully connected network into an all-zero matrix.

2. **Equal `Network` objects have different hashes (`PYPHI-NVCT-02`, High).**
   `Network(tpm)` defaults to a `float64` all-ones connectivity matrix, while `Network(tpm, cm=[[1,1],[1,1]])` builds an `int64` matrix. `Network.__eq__` says they are equal (`True`), but `Network.__hash__` hashes raw dtype bytes via `utils.np_hash`, so `hash(a) != hash(b)` and putting both in a Python `set` yields 2 entries instead of 1. The same bug hits `utils.np_hashable` across `int`/`float` and `+0.0`/`-0.0`, and `Network.from_json()` mutates the caller's dictionary in-place (`PYPHI-NVCT-03`).

3. **Validators silently accept broken inputs (`PYPHI-NVCT-08`, `PYPHI-NVCT-09`, High).**
   `validate.connectivity_matrix` returns `True` for 1D `(0,)`, non-square `(0, 3)`, and 3D `(0, 2, 3)` empty arrays. `validate.time_scale` accepts `True`, `np.bool_(True)`, and `np.float32(1.5)`. `validate.coarse_grain` accepts overlapping OFF/ON state groupings like `((0, 1), (1, 2))`, empty groupings, and 3-tuple groupings.

4. **Conversions and connectivity break on rectangular and boundary cases (`PYPHI-NVCT-05`, `06`, `07`, High).**
   `connectivity.block_cm` classifies irreducible `1×k` and `k×1` full matrices as reducible, and eight `ArrayLike`-typed functions crash on Python lists. `convert.state2be_index(())` and `state2le_index(())` crash even though `index2state(0, 0) == ()`; `be2le_state_by_state` silently corrupts `3×3` matrices; and `sbs2sbn(sbn2sbs(rect))` fails on rectangular TPMs while introducing `~1e-16` drift on stochastic 3-node networks that alters `ExplicitTPM.infer_cm()`.

5. **`Node` comparisons and `utils.py` helpers trip on ordinary Python objects (`PYPHI-NVCT-04`, `10`, `11`).**
   `node == None` and `node == 0` raise `AttributeError`, and `generate_nodes(..., indices=(1, 2), node_labels=None)` raises `IndexError` when reading `.label`. In `utils.py`, `all_are_equal([1.0, 1.0])` and `all_maxima([1, 3, 2, 3])` crash with `TypeError: 'list' object is not an iterator`, `comb_indices(3, 0)` crashes on reshape, `powerset(..., min_size=None)` crashes despite its docstring, `assume_integer(np.float32(1.5))` silently truncates to `1`, and `is_positive(5e-14)` and `is_nonpositive(5e-14)` are both `False`.

## Verification Without Disturbing IIT 4.0

Every single one of the 117 probes failed on baseline PyPhi 4.0 and passed (`117/117`) under both individual patches and `all_patches()`, with `0/42` descriptor mismatches on teardown. Most importantly, across 45 reachable states on 9 canonical 2-node and 3-node networks, exact IIT 4.0 `pyphi.new_big_phi.sia()` under `all_patches()` matched unmodified PyPhi 4.0 with **`max |ΔΦ| = 0.000000` bits** and **`45/45` identical cuts**.

All six pre-registered hypotheses (H1–H6) and all three controls (C1–C3) passed, yielding six clean, self-contained upstream PR candidates for PyPhi 4.0.
