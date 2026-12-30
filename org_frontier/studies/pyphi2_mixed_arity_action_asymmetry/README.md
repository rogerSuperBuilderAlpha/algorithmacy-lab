# Mixed-Arity Institutional Action-Space Asymmetry (n = 5, 6)

Uses PR #187's native mixed-arity `FactoredTPM` support to compare high-arity controllers (`(4, 2, 2, 2, 2)` at `n = 5`; `(3, 3, 2, 2, 2, 2)` at `n = 6`) against matched symmetric binary baselines (`(2,)*n`) under both one-way asymmetric leverage and reciprocal cross-arity governance (`IIT_4_0_2023`, `IIT_4_0_2026`, and `pyphi.actual.account()`).

## Key Results (Dual Effect of Controller Action-Space Richness)

1. **Without upward feedback (`one_way_asymmetric_leverage`), richer controller arity deepens controller-only capture:** Whole-system `phi_s = 0.000000` and `AC asymmetry = +1.0000` across all 4 one-way baselines, while controller-only `maximal_complex` `phi` rises **2.66x** at `n = 5` (`0.201093 -> 0.534765`) and **1.35x** at `n = 6` (`0.366237 -> 0.492962`).
2. **With reciprocal cross-arity governance (`reciprocal_cross_arity`), richer controller arity boosts whole-system integration:** Whole-system `phi_s` rises **1.37x** at `n = 5` (`0.718083 -> 0.985786`) and **1.74x** at `n = 6` (`0.404704 -> 0.704171`), with all units unified in the maximal complex.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_mixed_arity_action_asymmetry/study.py
```
