# Findings: PyPhi 4.0 Upstream Audit of TPM Formats, Conditional Independence, Repertoires, Cut Algebra & Precision Sensitivity (`b78d0e342`)

**Study**: `org_frontier/studies/pyphi_tpm_repertoire_cut_math_audit/`  
**Branch**: `study/dec18-pyphi-tpm-repertoire-audit`  
**Target**: `pyphi` pinned at `b78d0e342` (Python `3.13.5`, NumPy `2.5.5`; stub `graphillion` disclosed; all audited IIT 4.0 mathematical primitives run exact PyPhi 4.0 code paths).  
**Scale & Wall Time**: 5 audit pillars, `252` subsystem repertoire checks, `1,296` exact `new_big_phi.sia` calls (`216` unique `(n, rule, eps, state)` points × `6` `PRECISION` values), completed in **`59.07 s`** wall time.

## Controls & Hypothesis Verdicts

- **C1 (Site-Packages Immutability)**: **PASS** — all `77` `pyphi/**/*.py` files kept identical SHA-256 manifest `2366fbc64a4ed27670a01ca3a1162c1446c55062acec2ba27c6baa3f25ce8ae3` before and after all runs.
- **C2 (Determinism)**: **PASS** — repeated probe runs produced byte-identical JSON digests.
- **C3 (Valid `float64` Baseline Sanity)**: **PASS** — MD SBN validation, `float64` roundtrip (`0.0` error), repertoire normalization (`<= 4.44e-16`), and identical-distribution metrics (`L1 = KLD = ID = 0.0`) all pass.

| Hypothesis | Verdict | Key Empirical Evidence |
|---|---|---|
| **H1** (TPM format, conversion & CI defects) | **REFUTED** (2/3 sub-defects confirmed) | 2D SBN `conditionally_independent()` raises `ValueError` and `infer_edge()` flags `7/7` deltas down to `1e-16`; however `pyphi.convert` upcasts `float32` to `float64` so roundtrip drift is `1.19e-8 < 1e-7`. |
| **H2** (Repertoire normalization, dtype & edge cases) | **SUPPORTED** | `float64` norm (`4.44e-16`), marg (`2.22e-16`), perm (`1.11e-16`) all `<= 1e-12`; `float32` TPM propagates `1.0588e-7 > 1e-7` L1 drift; empty-purview drops rank to 1D `[1]` (and unreachable state raises `StateUnreachableError`). |
| **H3** (Cut algebra equality, hashing & serialization) | **SUPPORTED** (3/3 confirmed) | `SystemPartition` ignores `direction` in `__eq__`/`__hash__`; `Cut.from_json()` leaves `list` fields (unhashable, `!=`); `GeneralKCut.normalization_factor()` returns `inf` on zero cut matrix. |
| **H4** (Distribution metrics zero-support anomalies) | **SUPPORTED** (2/2 confirmed) | `pointwise_mutual_information_vector()` turns `±inf` into `±1.7976931348623157e+308` (`float64` max), corrupting `GID` (`±8.9885e+307`) and `APMI`; 3-way disagreement across `KLD`/`ID` (`inf`), `PMI_scalar` (`0.0`), and `PMI_vector` (`1.7977e+308`). |
| **H5** (`PRECISION` sweep `{4, 6, 8, 10, 13, 16}`) | **REFUTED** (informatively) | On symmetric complete-graph `n = 3, 4` `AND`/`XOR`/`MAJ` networks, default `PRECISION = 6` had `0` MIP flips and `0` sign flips vs `PRECISION = 13` at `eps = 1e-6`. Only `PRECISION = 4` at `eps = 1e-6` flipped (`2/72` MIP flips, `max |ΔΦ| = 4.80e-5` bits). |
| **H6** (Upstream PR spec yield & immutability) | **SUPPORTED** | **`8`** distinct empirically reproduced upstream bug/PR specs logged in `results/pyphi_audit.json` with `C1 = PASS`. |

## Detailed Pillar Findings

### Pillar 1 — TPM Representation, Conversion & Conditional Independence (`pyphi/tpm.py`, `pyphi/convert.py`)
1. **`PYPHI-MATH-01` [High] (`pyphi/tpm.py:329-341`)**: Calling `ExplicitTPM(tpm_2d_sbn).conditionally_independent()` on a valid `(8, 3)` 2D state-by-node TPM raises `ValueError: operands could not be broadcast together with shapes (8,3) (2,2,2,3)`, because `state_by_state2state_by_node(state_by_node2state_by_state(tpm))` returns a multidimensional array while `tpm` remains 2D. Multidimensional SBN (`(2,2,2,3)`) and 2D SBS (`(8,8)`) both return `True`.
2. **`PYPHI-MATH-03` [High] (`pyphi/tpm.py:470-476`)**: `infer_edge()` checks exact inequality `tpm[a_off][b] != tpm[a_on][b]` with no tolerance. Perturbing a single entry of a constant `0.5` TPM by `delta ∈ {1e-16, 1e-15, 1e-12, 1e-9, 1e-7, 1e-6, 1e-5}` causes **`7/7` (100%)** cases to register `cm[0, 1] = 1` (and `3` total inferred edges).
3. **`PYPHI-MATH-04` [Low] (`pyphi/tpm.py:475,482-487`)**: A single `infer_cm()` call on an `n = 3` TPM invokes `to_multidimensional_state_by_node()` **`10` times (`n^2 + 1`)** instead of once.
4. **Informative refutation of H1(c)**: `pyphi.convert` upcasts `float32` inputs to `float64`, so `sbn2sbs`/`sbs2sbn` roundtrip drift vs `float64` is only `1.19209e-8` (pure `float32` input quantization, `< 1e-7`), `self_roundtrip_err = 0.0`, and non-contiguous numpy views roundtrip with `0.0` error and hash cleanly.

### Pillar 2 — Subsystem Repertoires (`pyphi/subsystem.py`)
- Across `252` checked repertoires (`n = 3, 4`; `AND`, `XOR`, `MAJ`), `float64` repertoires pass normalization (`4.44e-16`), expand-then-marginalize consistency (`2.22e-16`), and cyclic node-permutation invariance (`1.11e-16`).
- **`PYPHI-MATH-05` [Medium] (`pyphi/tpm.py:226-235`, `pyphi/subsystem.py:534-628`)**: Quantized `float32` TPM inputs propagate **`1.0588e-7`** L1 drift into `Subsystem` repertoires without warning.
- **Edge-case note**: Empty mechanism (`()`) returns 3D shape `[2, 2, 1]` (sum `1.0`), whereas empty purview (`()`) drops dimensionality to 1D `[1]` (sum `1.0`). Deterministic unreachable state `(1, 1, 0)` cleanly raises `StateUnreachableError` on `Subsystem` construction (we note transparently that our pre-registered `h2_edge_anom` predicate counted this non-`ok` exception alongside the genuine empty-purview rank drop).

### Pillar 3 — Cut Algebra (`pyphi/models/cuts.py`, `pyphi/subsystem.py`)
1. **`PYPHI-MATH-06` [High] (`pyphi/models/cuts.py:171-176, 202-225`)**: `SystemPartition` subclasses `Cut` without overriding `__eq__` or `__hash__`. Consequently, `SystemPartition(Direction.CAUSE, (0,), (1, 2)) == SystemPartition(Direction.EFFECT, (0,), (1, 2))` evaluates to **`True`** with identical hashes, silently collapsing `{sp_cause, sp_effect}` to a 1-element set.
2. **`PYPHI-MATH-07` [Medium] (`pyphi/models/cuts.py:192-199`)**: `Cut.from_json(json.loads(json.dumps(cut.to_json())))` preserves JSON `list` objects instead of converting to `tuple`, breaking `cut == cut_rt` (`False`) and raising `TypeError: unhashable type: 'list'` on `hash(cut_rt)`.
3. **`PYPHI-MATH-08` [Low] (`pyphi/models/cuts.py:293-295`)**: `GeneralKCut((0, 1, 2), np.zeros((3, 3), dtype=int)).normalization_factor()` performs `1 / 0` and returns `inf` with a numpy `RuntimeWarning`.
4. **Additional algebraic observations**: `KCut` equality is part-order-sensitive (`KCut(CAUSE, KPartition(pA, pB)) != KCut(CAUSE, KPartition(pB, pA))` even though their `cut_matrix(3)` arrays are identical); overlapping `Cut((0, 1), (1, 2)).splits_mechanism((1,))` returns `True` because `cut_matrix[1, 1] == 1.0`; and repeated `apply_cut()` calls construct fresh `Subsystem` instances each time (`0.7288 ms` for two identical calls on `n = 3`).

### Pillar 4 — Distribution Metrics & Intrinsic Information (`pyphi/metrics/distribution.py`)
- **`PYPHI-MATH-09` [Critical] (`pyphi/metrics/distribution.py:629-666`)**: `pointwise_mutual_information_vector(p, q)` executes `np.nan_to_num(np.log2(p / q), nan=0.0)` without setting `posinf` or `neginf`. In NumPy, bare `np.nan_to_num` replaces `+inf` with `np.finfo(np.float64).max = +1.7976931348623157e+308` and `-inf` with `-1.7976931348623157e+308`.
  - Downstream `generalized_intrinsic_difference([0.5, 0.5], [0.0, 1.0], [0.5, 0.5])` returns **`+8.988465674311579e+307`**, and with distinct selectivity `generalized_intrinsic_difference([0.0, 1.0], [0.5, 0.5], [0.5, 0.5])` (the IIT 4.0 cause-GID pattern) returns **`-8.988465674311579e+307`**.
  - On `p = [1, 0], q = [0, 1]`, the module exhibits a 3-way semantic split: `KLD = inf`, `ID = inf`, `PMI_scalar = 0.0`, `PMI_vector = 1.7976931348623157e+308`, `APMI = 1.7976931348623157e+308`.

### Pillar 5 — `PRECISION` Sensitivity Sweep (`{4, 6, 8, 10, 13, 16}`)
- Across `1,296` exact `new_big_phi.sia` calls (`216` unique `(n, rule, eps, state)` points):
  - `PRECISION ∈ {6, 8, 10, 13}` agreed identically (**`0` MIP flips, `0` sign flips, `0.0` `max |ΔΦ|`**) across `eps ∈ {0.05, 1e-3, 1e-6}`.
  - `PRECISION = 4` at `eps = 1e-6` produced **`2/72` MIP flips** (`0` sign flips, `max |ΔΦ| = 4.80e-5` bits), e.g., `n = 4, MAJ, state = 1100`: partition `{n0n2, n1n3}` (`Φ = 1.660148`) vs `{n1n2, n0n3}` (`Φ = 1.660141`).
  - `PRECISION = 16` agreed with `PRECISION = 13` to machine precision (`max |ΔΦ| = 8.88e-16` bits at `eps = 0.05`, `4.44e-16` at `eps = 1e-6`).
  - **Bonus ergonomics finding**: Exiting `pyphi.config.override(PRECISION=prec)` emits a spurious `PyPhiWarning` about `DISTINCTION_PHI_NORMALIZATION` (`pyphi/conf.py:265`) because `override()` restores the entire config snapshot and fires every `on_change` hook.

## Reproduction
```bash
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.pyphi_tpm_repertoire_cut_math_audit.study --jobs 2
PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.pyphi_tpm_repertoire_cut_math_audit.study --quick --jobs 2
```
Artifacts: `results/audit_summary.json`, `results/pyphi_audit.json`, `results/precision_sweep.csv`.
