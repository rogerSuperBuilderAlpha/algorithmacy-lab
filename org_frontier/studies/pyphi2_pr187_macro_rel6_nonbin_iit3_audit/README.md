# PyPhi 2.0 PR #187 (`404a74b81`) Round 24 Deep Audit: Macro, `n=6` Relations, and Non-Binary IIT 3.0

Reproducible verification study covering three additional under-tested subsystems on `wmayner/pyphi` PR #187 (`review/option-names`, head `404a74b81`):

1. **Macro analysis under flattened options:** Independent coarse-graining TPM oracle on 10 random `n=4 -> n=2` macro systems (`0 / 10` mismatches, `max_err = 3.33e-16`), `pyphi.macro.complexes` parity vs PR #185, `TransitionUnreachableError` on impossible micro-state history at `update_grain=2`, and depth-2 `is_intrinsic_unit` evaluation.
2. **`IIT_4_0_2026` relations at `n=6`:** `ANALYTICAL` vs `CONCRETE` (`0 / 5` mismatches, `max_err = 0.0`) and `ANALYTICAL` vs an independent zero-PyPhi brute-force IIT 4.0 relation oracle (`0 / 5` mismatches, `max_err = 4.90e-13`), plus analytical scaling up to `139,162,999` relations at `n=6`.
3. **Non-binary mixed-arity IIT 3.0:** 20 random `(3, 2)` and `(3, 2, 2)` `FactoredTPM` substrates under both `ces_measure="EMD"` and `ces_measure="SUM_SMALL_PHI"`, checking unit-permutation invariance, ternary state-relabeling invariance (`0->2, 1->0, 2->1`), and independent `min_cut |Delta|` verification (`0 / 20` failures across all checks).

Run:
```bash
python study.py
```
