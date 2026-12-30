# Federalism, Subsidiarity, and Nested Complexes (n = 6, 16, 20)

Models a multi-level polity (Federal center `F`, State A, State B) across 4 constitutional architectures (`unitary_centralized`, `loose_confederation`, `subsidiarity_federalism`, `cross_cutting_mobius_federation`) at `n = 6` exact (`phi_s`, `maximal_complex()`, `complexes()`, `macro.complexes()`, and `actual.account()` under `IIT_4_0_2023` and `IIT_4_0_2026`) plus `n = 16, 20` under `UPPER_BOUND`.

## Key Results

1. **`unitary_centralized`:** `phi_s = 0.000000`, `AC asymmetry = +1.0000`, single federal-only complex `[0, 1]`.
2. **`loose_confederation`:** `phi_s = 0.000000`, `AC asymmetry = 0.0000`, fragments into 3 disjoint complexes (`[0, 1]`, `[2, 3]`, `[4, 5]`).
3. **`subsidiarity_federalism`:** Achieves positive whole-system `phi_s = 0.167557` (`d = 0`) while preserving local state autonomy (3 complexes at `n = 6`), scaling cleanly to `n = 16, 20` (`phi_s = 0.000377` at `n = 20`, certified).
4. **`cross_cutting_mobius_federation`:** Adding direct horizontal interstate compacts boosts whole-system `phi_s` **5.44x** to **`0.912019`** (`n = 6`), unifying the polity into **1** whole-system complex `[0, 1, 2, 3, 4, 5]` and outperforming pure subsidiarity at `n = 20` (`0.000438`, certified).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_federalism_subsidiarity_complexes/study.py
```
