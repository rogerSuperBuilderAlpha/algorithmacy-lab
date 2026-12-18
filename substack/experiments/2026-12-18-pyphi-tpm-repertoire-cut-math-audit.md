# Auditing PyPhi 4.0's Mathematical Primitives: Eight Real Bugs Hiding Below `sia()`

*Date: 2026-12-18*  
*Study*: [`org_frontier/studies/pyphi_tpm_repertoire_cut_math_audit/`](../../org_frontier/studies/pyphi_tpm_repertoire_cut_math_audit/)

When you run Integrated Information Theory (IIT 4.0) experiments on organizational coordination with PyPhi, most of your attention goes to big-picture objects like `sia()` and `maximal_complex()`. In this study, we went one layer deeper and ran a pre-registered, read-only audit of PyPhi 4.0's (`b78d0e342`) core mathematical primitives: TPM formats and conversions, subsystem repertoires, cut algebra, distribution metrics, and `PRECISION` sensitivity.

Across `252` repertoire checks and `1,296` exact `sia()` calls (completed in `59.07 s`, with all `77` `pyphi/**/*.py` files verified bit-for-bit unchanged via SHA-256), **4 of 6 pre-registered hypotheses were supported (`H2, H3, H4, H6`) and 2 were informatively refuted (`H1, H5`)**, yielding **8 distinct, minimal-reproducer upstream PR candidates**.

## 1. The Most Dangerous Bug: `±1.7977e+308` Inside `GID` and `APMI`

In `pyphi/metrics/distribution.py:629-666`, `pointwise_mutual_information_vector(p, q)` computes:

```python
np.nan_to_num(np.log2(p / q), nan=0.0)
```

Because `posinf` and `neginf` are not specified, NumPy's `np.nan_to_num` silently replaces `±inf` with `±np.finfo(np.float64).max` (**`±1.7976931348623157e+308`**). Meanwhile, scalar `pointwise_mutual_information(p, q)` in the very same file returns `0.0` whenever `p == 0` or `q == 0`, and `KLD`/`ID` return `inf`.

When `generalized_intrinsic_difference` multiplies that saturated vector by a selectivity repertoire, you get finite nonsense like **`+8.9885e+307`** (or **`-8.9885e+307`** when `p = 0, q > 0` and selectivity is `0.5`). Fixing this is a one-line upstream PR.

## 2. `SystemPartition` Ignores Its Own Direction

In `pyphi/models/cuts.py:202-225`, `SystemPartition` inherits from `Cut` and adds `self.direction`, but never overrides `__eq__` or `__hash__`. The result:

```python
SystemPartition(Direction.CAUSE, (0,), (1, 2)) == SystemPartition(Direction.EFFECT, (0,), (1, 2))
# True! (and identical hash — a Python set collapses both into 1 element)
```

In the same file, `Cut.from_json(json.loads(json.dumps(cut.to_json())))` leaves `from_nodes` and `to_nodes` as Python `list`s rather than `tuple`s, breaking equality (`False`) and raising `TypeError: unhashable type: 'list'` on `hash()`; and `GeneralKCut.normalization_factor()` divides by zero (`inf`) on an all-zero cut matrix.

## 3. TPM Validation and Ghost Edges

- `ExplicitTPM(tpm_2d_sbn).conditionally_independent()` (`pyphi/tpm.py:329-341`) crashes with `ValueError: operands could not be broadcast together with shapes (8,3) (2,2,2,3)` on valid 2D state-by-node TPMs, while multidimensional SBN and 2D SBS succeed.
- `ExplicitTPM.infer_edge()` (`pyphi/tpm.py:470-476`) uses exact `!=` with no tolerance, turning even a `1e-16` floating-point perturbation into a full connectivity-matrix edge (`7/7` deltas from `1e-16` to `1e-5` flagged), while `infer_cm()` redundantly calls `to_multidimensional_state_by_node()` `n^2 + 1` times (`10` times for `n = 3`).

## 4. Two Informative Refutations

- **`float32` conversions (`H1` refuted)**: `pyphi.convert` upcasts `float32` to `float64`, keeping conversion roundtrip error at `1.19e-8` (well below our `1e-7` bar), though `float32` input quantization still propagates `1.06e-7` L1 drift into `Subsystem` repertoires (`H2` supported).
- **`PRECISION = 6` on symmetric complete graphs (`H5` refuted)**: Across `1,296` `sia()` calls on symmetric `n = 3, 4` `AND`/`XOR`/`MAJ` networks, `PRECISION = 6` had **`0` MIP flips and `0` sign flips** vs `PRECISION = 13` even at `eps = 1e-6`; only `PRECISION = 4` at `eps = 1e-6` flipped (`2/72` MIP flips, `max |ΔΦ| = 4.80e-5` bits). That tells us `PRECISION = 6` failures are specifically triggered by asymmetric near-zero edge competition rather than small uniform noise alone.

All 8 upstream bug/PR specifications with exact `file:line` locations, minimal reproducers, and proposed fixes are packaged in [`results/pyphi_audit.json`](../../org_frontier/studies/pyphi_tpm_repertoire_cut_math_audit/results/pyphi_audit.json).
