# PR #187 `relations`, `System`, `models`, & `visualize` Code-Path Audit

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81`.

## Summary (4/4 PASS, 0 Upstream Bugs)
- `pyphi.relations`: 0 distinctions → 0 relations, 1 distinction → 1 relation, multi-distinction `analytical_relations == concrete_relations` (`phi_diff = 0.0`).
- `pyphi.System`: 1-unit self-loop (`0.152003`), 1-unit constant (`0.0`), 3-background-conditioned 1-unit subsystem (`0.234465`), empty subset `()` (`0.0`).
- `pyphi.models`: equality, `hash()`, `repr()`, and `pickle` round-trip verified on SIA/CES.
- `pyphi.visualize`: non-plotly `DEFAULT_THEME` (`Theme`) and `project_ces` (`CESProjection`) verified cleanly.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
