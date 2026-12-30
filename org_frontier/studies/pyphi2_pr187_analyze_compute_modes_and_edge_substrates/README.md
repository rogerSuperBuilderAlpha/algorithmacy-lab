# PR #187 `pyphi.analyze(..., compute=...)` Modes & Edge-Case Substrate Audit

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81`.

## Summary
- **All `pyphi.analyze(..., compute=...)` modes (`n = 3, 4, 5`):** `None`, `"sia"`, `"ces"`, `"distinctions"`, `"all_distinctions"`, and custom callable all agree with full `analyze()` and dense `Substrate` to `0.0e+00`; invalid `compute` raises `ValueError`.
- **Edge-case substrates (9/9 PASS, 0 bugs):** Disconnected components (`2+2`, `3+3`), pure self-loops (`n = 4`), deterministic & noisy absorbing/constant units (`n = 4`), zero-weight Ising (`beta = 0`, `n = 4, 14`), and extreme float-saturated Ising (`beta = 50`, `n = 4, 14`) all return finite values with `0.0` Factored-vs-dense diff and no crashes or `NaN`/`Inf`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
