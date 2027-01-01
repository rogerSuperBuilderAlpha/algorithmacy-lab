# Iterated Prisoner's Dilemma Governance Strategies (PyPhi 2.0)

## Question

Do non-monotone, error-correcting governance strategies sustain whole-system integrated information under single-agent defection shocks where monotone reciprocity fails? Specifically, on an `n`-agent Iterated Prisoner's Dilemma (IPD) ring (`1 = Cooperate`, `0 = Defect`, noise `eps = 0.10`), does Nowak and Sigmund's (1993) Pavlov (Win-Stay-Lose-Shift, algebraically non-monotone XNOR) outperform Always Defect, Grim Trigger, and Tit-for-Tat in whole-system `phi_s` and `d = 1` defection-shock resilience?

## Strategies

1. `always_defect_coercive`: Enforcers `0 .. n/2 - 1` are locked in mutual defection, and subordinates `n/2 .. n - 1` are forced to defect whenever their paired enforcer defects (one-way coercive lock-in).
2. `grim_trigger_fragile`: Each agent cooperates if and only if itself and both ring neighbors cooperated (3-input monotone AND; unanimity-like fragile cooperation).
3. `tit_for_tat_reciprocal`: Spatial reciprocal Tit-for-Tat over ring neighbors `{(u - 1) % n, (u + 1) % n}`, where cooperation probability scales linearly with the fraction of cooperating neighbors.
4. `win_stay_lose_shift_pavlov`: Spatial Pavlov over `{u, (u - 1) % n, (u + 1) % n}`, where an agent cooperates if and only if the number of defections in its neighborhood is even (non-monotone XNOR parity rule: `3C -> C`, `2C 1D -> D`, `1C 2D -> C` mutual-defection recovery, `3D -> D`).

## Method

- Exact evaluation at `n = 4` and `n = 6` under both `IIT_4_0_2023` and `IIT_4_0_2026` (`mip_search = "EXACT"`): whole-system `sia()` at unanimous cooperation (`all_C`), single-agent defection (`d = 1`), and unanimous defection (`all_D`), `maximal_complex()`, macro complexes (`macro.complexes`), actual causation directional asymmetry across halves, and full `analyze()` (`big_phi`, distinctions, relation phi sum) at `n = 4`.
- Large-scale evaluation at `n = 16` and `n = 20` under `IIT_4_0_2026` (`mip_search = "UPPER_BOUND"`), checking `specified_state_certified` on every run.
- Diagnostic check at `n = 6` breaking the `3 | n` circulant singularity by shifting the second neighbor to `(u + 2) % 6`.

## Headline Findings (PR #187, `IIT_4_0_2026`)

- Coercive lock-in collapses everywhere: `always_defect_coercive` yields `phi_s = 0.0000` at every size (`n = 4, 6, 16, 20`) and every state, with directional actual-causation asymmetry `+1.0000` (enforcers drive subordinates with zero reverse causation) and an enforcer-only maximal complex.
- Pavlov leads at every scale under `IIT_4_0_2026`: At unanimous cooperation, `win_stay_lose_shift_pavlov` achieves `0.6080` (`n = 4`), `0.4044` (`n = 6`; `0.9120` non-resonant), `0.3140` (`n = 16`, 19.1x Tit-for-Tat and 8.7x Grim Trigger), and `0.2060` (`n = 20`, 32.3x Tit-for-Tat and 4.6x Grim Trigger). All 16 large-`n` evaluations are certified (`specified_state_certified = True`).
- Pavlov is the only strategy surviving a single defection shock (`d = 1`): At `n = 4, 16, 20`, `always_defect_coercive`, `grim_trigger_fragile`, and `tit_for_tat_reciprocal` all collapse to exact `phi_s = 0.0000` under a single defection, whereas Pavlov retains 100% of its whole-system `phi_s` (`0.6080`, `0.3140`, `0.2060`) and 100% of its `n = 4` `big_phi` (`22.5021`). Under `tit_for_tat_reciprocal`, a single defection pushes adjacent agents to maximal uncertainty (`P(C) = 0.50`), admitting a zero-cost partition.
- Exact `3 | n` algebraic singularity at `n = 6`: On a symmetric 3-neighbor ring with `n = 6`, Pavlov's `GF(2)` parity matrix is singular (`3 | 6`), so `d = 1` lies outside `im(M)` and gives `0.0000`. Breaking the `3 | 6` symmetry with partner `(u + 2) % 6` immediately restores full `d = 1` integration (`0.9120`).
- Formalism contrast on Grim Trigger: Under `IIT_4_0_2023`, `grim_trigger_fragile` appears highest at unanimous cooperation (`2.0798`, `big_phi = 784.6047`) before crashing to `0.0000` on a single defection (`big_phi` drops 41.6x to `18.8752`). Under `IIT_4_0_2026`, its fragility is already exposed at unanimous cooperation (`0.0103`), while Pavlov beats Tit-for-Tat by 2.04x even under `IIT_4_0_2023` (`1.1127` vs `0.5461`).

## Reproduction

```bash
python org_frontier/studies/pyphi2_iterated_prisoners_dilemma_strategies/study.py
python ci/run_pyphi2_campaign.py --pattern "pyphi2_iterated_prisoners_dilemma_strategies"
```
