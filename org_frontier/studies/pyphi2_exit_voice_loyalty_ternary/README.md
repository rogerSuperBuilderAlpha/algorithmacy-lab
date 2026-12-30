# Hirschman's Exit-Voice-Loyalty as Ternary Governance (n = 4, 6)

Models Hirschman's Exit-Voice-Loyalty framework using PR #187's native ternary `FactoredTPM` (`state_space = (3,)*n`, with states `0 = Exit`, `1 = Voice`, `2 = Loyalty`) across `n = 4` (2 controllers, 2 workers; including full `pyphi.analyze()`) and `n = 6` (2 controllers, 2 intermediaries, 2 workers), under both `IIT_4_0_2023` and `IIT_4_0_2026`.

## Key Results

1. **Coercive lock-in (`coercive_lockin`) collapses whole-system `phi_s = 0.000000` everywhere:** Across all states, sizes (`n = 4, 6`), and formalisms, suppressing Exit and Voice leaves whole-system integration strictly zero and confines `maximal_complex()` to controllers `[0, 1]` (or a single controller).
2. **Exit-only market competition (`exit_only_market`) restores modest integration but collapses on active Exit:** At `n = 4`, mean `phi_s = 0.015668` (3/4 states positive: `all_loyalty = 0.041778` with `big_phi = 121.01`, `D = 15`; `one_voice = 0.013285`, `mixed = 0.007607`, `one_exit = 0.0`); at `n = 6`, mean `phi_s = 0.002772`.
3. **Reciprocal Voice (`voice_enabled`) outperforms Exit-only competition:** Mean `phi_s` rises 2.3x at `n = 4` (`0.036022`, peaking on `mixed_voice_loyalty = 0.086363`) and 1.3x at `n = 6` (`0.003700`).
4. **Full Exit + Voice + Loyalty (`full_evl_equilibrium`) dominates both `n = 4` and `n = 6`:** Mean `phi_s` reaches `0.405808` at `n = 4` (**11.3x `voice_enabled`, 25.9x `exit_only_market`**; `one_exit = 0.811616`, `big_phi = 13.25`; `mixed_voice_loyalty = 0.811616`, `big_phi = 21.47`, whole-system `maximal_complex = [0,1,2,3]`) and `0.069763` at `n = 6` (**18.9x `voice_enabled`, 25.2x `exit_only_market`**; `all_loyalty = 0.279052`). States outside the ternary `GF(3)` image yield `0.0`, matching the Round 40 algebraic image-membership law.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_exit_voice_loyalty_ternary/study.py
```
