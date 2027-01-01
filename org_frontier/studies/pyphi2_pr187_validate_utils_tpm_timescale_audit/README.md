# PR #187 `validate`, `utils`, `convert`/`FactoredTPM`, & `timescale` Audit

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81`.

## Summary (5/5 Checks PASS, 0 Upstream Bugs)
- `pyphi.validate`: all valid/invalid state, label, overlap, connectivity-matrix, and substrate checks behave as documented.
- `pyphi.utils`: `all_states`, `powerset`, `substate`, `positive_part`, `np_immutable`, `np_hash`, `assume_integer` verified.
- `pyphi.convert`: `state_by_unit2state_by_state` ↔ `state_by_state2state_by_unit` (`1.11e-16`), `to_2dimensional` ↔ `to_multidimensional` (`0.0`), `le2be` ↔ `be2le` (`0.0`), `ConditionallyDependentError`, and invalid probability detection (`ValueError`/`InvalidTPM`).
- `pyphi.timescale`: `run_tpm` on binary SBU & `FactoredTPM` matches `P^t` to `<= 1.11e-16` (and cleanly raises `ConditionallyDependentError` for stochastic `t >= 2` and `ValueError` for negative/bool/float `time_scale` or non-binary `FactoredTPM`); `sparse_time` & `dense_time` match `P^t` to `<= 2.78e-17` on both binary and ternary SBS matrices; `run_cm` verified.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
