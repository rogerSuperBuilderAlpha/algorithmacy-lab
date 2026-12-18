# Pre-Registered Hypotheses: PyPhi 4.0 Upstream Audit of TPM Formats, Conditional Independence, Repertoires, Cut Algebra & Precision Sensitivity (`b78d0e342`)

**Study ID**: `pyphi_tpm_repertoire_cut_math_audit`  
**Branch**: `study/dec18-pyphi-tpm-repertoire-audit` (off `contrib`)  
**Target Package**: `pyphi` pinned at `b78d0e342` (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, strictly read-only; SHA-256 manifest of all 77 `pyphi/**/*.py` files verified before and after every run).  
**Environment Disclosure**: Runs under `PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python` (`--jobs 2` max). The environment uses a stub `graphillion` module; all IIT 4.0 primitives audited here (`tpm.py`, `convert.py`, `subsystem.py`, `models/cuts.py`, `metrics/distribution.py`, `new_big_phi/`) run exact PyPhi 4.0 code paths.

## Scope

This pre-registered audit systematically tests five core mathematical and software-engineering layers of PyPhi 4.0 (`b78d0e342`):
1. **TPM representation & conversion** (`pyphi/tpm.py`, `pyphi/convert.py`): `ExplicitTPM`, `state_by_node2state_by_state` (`sbn2sbs`), `state_by_state2state_by_node` (`sbs2sbn`), `to_multidimensional`, `to_2dimensional`, `conditionally_independent`, `is_deterministic`, `infer_edge`, `infer_cm` across 2D SBN, multidimensional SBN, and 2D SBS inputs, `float32` vs `float64` dtypes, non-contiguous numpy views, and near-boundary probabilities (`1e-16` to `1e-5`).
2. **Subsystem repertoires** (`pyphi/subsystem.py`): `cause_repertoire`, `effect_repertoire`, `expand_repertoire`, `unconstrained_cause_repertoire`, `unconstrained_effect_repertoire` — checking normalization, marginalization consistency, `float32` precision drift, empty-mechanism / empty-purview / zero-probability edge cases, and node-permutation invariance.
3. **Cut algebra** (`pyphi/models/cuts.py`, `pyphi/subsystem.py`): `Cut`, `NullCut`, `SystemPartition`, `KCut`, `GeneralKCut`, `Bipartition`, `apply_cut` — checking `splits_mechanism`, `cut_matrix`, equality/hashing, JSON roundtrip, disjoint vs overlapping cuts, zero-cut normalization, and redundant recomputation.
4. **Distribution metrics & intrinsic information** (`pyphi/metrics/distribution.py`, `pyphi/new_big_phi/`): `intrinsic_information`, `information_density`, `intrinsic_difference` (`ID`), `pointwise_mutual_information` (`PMI`), `pointwise_mutual_information_vector`, `generalized_intrinsic_difference` (`GID`), `APMI`, `L1`, `KLD`, `EMD` on zero-probability and near-zero support edge cases (`0 * log(0)`, `p > 0, q = 0`, `p = 0, q > 0`, `-0.0`, `1e-300`, `1e-16`).
5. **`PRECISION` sensitivity sweep** (`PRECISION ∈ {4, 6, 8, 10, 13, 16}`): Quantifying exact MIP flips, `sia.phi` sign flips, and `|ΔΦ|` errors across canonical `n = 3, 4` organizational networks (`AND`, `XOR`, `MAJ`) at `eps ∈ {0.05, 1e-3, 1e-6}`.

## Falsifiable Hypotheses (Pre-Registered Before Running Any Probes)

### H1 — TPM Format, Conversion & Conditional Independence Defects
Auditing `ExplicitTPM` and `pyphi.convert` across 2D SBN, multidimensional SBN, and 2D SBS inputs, `float32`/`float64` dtypes, non-contiguous numpy views, and near-boundary probabilities (`1e-16` to `1e-5`) will expose **at least 3 distinct contract defects**:
- **(a)** `ExplicitTPM(tpm_2d_sbn).conditionally_independent()` raises `ValueError` on valid 2D SBN TPMs (shape mismatch between `(2^n, n)` and multidimensional `(2,)*n + (n,)`), whereas multidimensional SBN and 2D SBS succeed.
- **(b)** `infer_edge()` / `infer_cm()` uses exact floating-point inequality (`!=`) with no `PRECISION` tolerance, causing `100%` of near-boundary perturbations down to `1e-16` to register as full edges (`cm[a,b] == 1`).
- **(c)** `float32` TPM inputs exhibit measurable roundtrip drift (`> 1e-7`) across `sbn2sbs`/`sbs2sbn` or validation inconsistency compared to `float64`.
- **Falsification criterion**: Refuted if fewer than 3 of these defects occur empirically under the probe suite.

### H2 — Subsystem Repertoire Normalization, Marginalization, Dtype & Permutation Consistency
Across canonical `n = 3, 4` organizational networks (`AND`, `XOR`, `MAJ`), `float64` subsystem repertoires (`cause_repertoire`, `effect_repertoire`, `unconstrained_*_repertoire`, `expand_repertoire`) will normalize to `1.0` within `1e-12`, satisfy marginalization consistency, and remain invariant under node permutations; **however**, (a) `float32` TPMs will propagate `> 1e-7` L1 repertoire drift relative to `float64`, and (b) empty-mechanism (`()`), empty-purview (`()`), or impossible-state edge cases will expose at least 1 normalization, shape, or error-handling anomaly.
- **Falsification criterion**: Refuted if `float64` repertoires violate normalization/marginalization/permutation invariance by `> 1e-12`, OR if `float32` drift stays `<= 1e-7` AND all edge cases behave cleanly without anomalies.

### H3 — Cut Algebra Equality, Hashing, Serialization & Zero-Cut Defects
Auditing `Cut`, `NullCut`, `SystemPartition`, `KCut`, `GeneralKCut`, `Bipartition`, and `Subsystem.apply_cut` will expose **at least 3 distinct algebraic or software-engineering defects**:
- **(a)** `SystemPartition(Direction.CAUSE, a, b) == SystemPartition(Direction.EFFECT, a, b)` evaluates to `True` with identical `hash()` because `SystemPartition` inherits `Cut.__eq__` and `Cut.__hash__` without comparing `self.direction`.
- **(b)** JSON roundtrip `Cut.from_json(json.loads(json.dumps(cut.to_json())))` breaks equality (`!=`) and hashability (`TypeError: unhashable type: 'list'`) because `from_json` does not convert JSON lists back to tuples.
- **(c)** `GeneralKCut.normalization_factor()` fails (returns `inf` or raises `ZeroDivisionError`) on an all-zero cut matrix, and `apply_cut` shows measurable redundant recomputation on repeated/overlapping cuts.
- **Falsification criterion**: Refuted if fewer than 3 of these defects occur empirically.

### H4 — Distribution Metrics Zero-Support & Singular-Boundary Anomalies
Auditing `pointwise_mutual_information`, `pointwise_mutual_information_vector`, `generalized_intrinsic_difference` (`GID`), `APMI`, `ID`, `KLD`, `L1`, and `EMD` on zero-probability and near-zero support edge cases (`p > 0, q = 0`; `p = 0, q > 0`; `p = 0, q = 0`; `-0.0`; `1e-300`) will expose **at least 2 distinct numerical/semantic bugs**:
- **(a)** `pointwise_mutual_information_vector(p, q)` (and downstream `GID` and `APMI`) uses `np.nan_to_num(np.log2(p / q), nan=0.0)` without `posinf`/`neginf` bounds, converting `±inf` into finite `±1.7976931348623157e+308` (`float64` max) and disagreeing with scalar `pointwise_mutual_information(p, q) == 0.0`.
- **(b)** At least two registered metrics in `pyphi.metrics.distribution` disagree silently on `p > 0, q = 0` (producing `inf`, `0.0`, `nan`, or `1.7977e+308`) or emit `nan` / overflow in `GID` when `selectivity * (±1.7977e+308)` is evaluated.
- **Falsification criterion**: Refuted if `pointwise_mutual_information_vector` handles `±inf` cleanly without `1.7977e+308` saturation AND all audited distribution metrics behave consistently without `nan`/overflow on zero-support inputs.

### H5 — `PRECISION` Sensitivity Across `{4, 6, 8, 10, 13, 16}` on Canonical `n = 3, 4` Organizational Networks
Sweeping `pyphi.config.PRECISION ∈ {4, 6, 8, 10, 13, 16}` across canonical `n = 3` and `n = 4` `AND`, `XOR`, and `MAJ` organizational networks at `eps ∈ {0.05, 1e-3, 1e-6}` will reveal that default `PRECISION = 6` diverges from high-precision `PRECISION = 13` (and `16`), producing **at least 1 exact MIP partition flip and at least 1 `sia.phi` sign flip** at `eps = 1e-6` (with `max |ΔΦ| > 1e-4` bits), while `PRECISION = 4` produces MIP or sign flips already at `eps = 1e-3`.
- **Falsification criterion**: Refuted if `PRECISION = 6` matches `PRECISION = 13` with zero MIP flips and zero sign flips across all `eps = 1e-6` networks, OR if `max |ΔΦ| <= 1e-4` bits.

### H6 — Upstream PR Spec Yield & Strict Site-Packages Immutability
The complete 5-pillar audit will yield **at least 8 distinct, empirically reproducible PyPhi 4.0 upstream bug / PR candidates** documented in `results/pyphi_audit.json` (each with exact `file:line`, minimal reproducer, observed vs expected output, and upstream fix specification), while keeping all 77 files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/**/*.py` **100% bit-for-bit unchanged** (verified by SHA-256 manifest before and after execution).
- **Falsification criterion**: Refuted if fewer than 8 distinct reproducible upstream bug/PR candidates are verified, OR if any file in `site-packages/pyphi/` changes SHA-256.

## Controls
- **C1 (Site-Packages Immutability)**: SHA-256 manifest of all 77 `pyphi/**/*.py` files before and after all runs must match identically.
- **C2 (Determinism)**: Re-running the quick probe suite twice produces identical JSON digests (excluding wall-clock timings).
- **C3 (Valid Baseline Sanity)**: On well-conditioned `float64` multidimensional SBN TPMs (`eps = 0.05`), `ExplicitTPM.validate()`, `sbn2sbs`/`sbs2sbn` roundtrips, `cause_repertoire`/`effect_repertoire` sums, and `L1`/`KLD`/`ID` on identical distributions (`p == q`) all pass within `1e-12`.
