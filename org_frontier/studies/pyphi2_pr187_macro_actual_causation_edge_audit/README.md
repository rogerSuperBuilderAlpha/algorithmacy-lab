# PR #187 Adversarial Edge-Case Audit of `pyphi.macro` & `pyphi.actual`

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81`.

## Summary (8/8 PASS, 0 Upstream Bugs)
- `pyphi.macro`: clean binary-state `ValueError` on ternary input; degenerate constant `coarse_grain(2, ())`, `coarse_grain(2, (0,1,2))`; combined spatiotemporal `max_update_grain = 2` (80 records, 4 complexes, `max_phi = 0.2863`); `SearchBounds` caps (`max_micro_units=1`, `max_systems=5`).
- `pyphi.actual`: non-binary ternary `Transition` (`k=3, n=3`), multi-step `Transition` via `timescale.run_tpm`, empty `cause_indices`/`effect_indices`, and `Direction.CAUSE`/`Direction.EFFECT` vs `Direction.BIDIRECTIONAL` exact consistency (`0.0` diff).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
