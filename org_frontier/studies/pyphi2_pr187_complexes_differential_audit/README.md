# PR #187 `maximal_complex()` & `complexes()` Differential Audit

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81`.

## Summary
- Cross-checked `Substrate.maximal_complex(state)` and `Substrate.complexes(state)` against independent exhaustive per-subset `System(sub, state, subset=S).sia()` sweeps across **54 substrates** (20 random asymmetric binary `n = 4..6`, 16 symmetric binary `n = 4..5`, 18 mixed-arity `(3,2,2,2)` at `n = 4`) under both `IIT_4_0_2023` and `IIT_4_0_2026`.
- **108 / 108 PASS | 0 failed | `max_mc_phi_diff = 0.00e+00` | `max_cx_phi_diff = 0.00e+00` | 0 upstream bugs.**

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
