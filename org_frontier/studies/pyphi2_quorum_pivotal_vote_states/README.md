# Pivotal-Vote Boundary Study and Extremal Duality Theorem (n = 4, 5, 6 exact; n = 14, 18 UPPER_BOUND)

Tests every Hamming weight `w = 0, 1, ..., n` across every `q`-of-`n` threshold rule (`q = 1, ..., n`) on all-to-all councils (`n = 4, 5, 6`, both `IIT_4_0_2023` and `IIT_4_0_2026`, 184 exact evaluations) and local `k = 4` councils (`n = 14, 18` under PR #187 `UPPER_BOUND`, 40 evaluations).

## Key Results (Exact Extremal Pivotal-Vote Duality Theorem)

1. **Exact Duality Law (184/184 exact matches under both `IIT_4_0_2023` and `IIT_4_0_2026`):** For any monotone `q`-of-`n` threshold voting council, whole-system `phi_s(w) > 0` holds **if and only if** `(q = 1, w = 0)` (single-trigger OR at unanimous `0`) **or** `(q = n, w = n)` (unanimity AND at unanimous `1`), with identical dual values (`0.001237` at `n = 4`, `0.000222` at `n = 5`, `0.000039` at `n = 6` under `IIT_4_0_2026`).
2. **Every mixed state (`1 <= w <= n - 1`), including `w = q` and `w = q - 1`, collapses to `phi_s = 0.000000`:** At `w = q`, the `n - q` non-pivotal `0`-voters admit a zero-cost cut; at `w = q - 1`, the `q - 1` non-pivotal `1`-voters admit a zero-cost cut. Thus no monotone threshold rule can sustain whole-system integration under disagreement.
3. **Large-`n` local `k = 4` councils (`n = 14, 18`, `UPPER_BOUND`):** The exact same extremal duality holds (4/40 positive): only `(q = 1, w = 0)` (`0.001286` at `n = 14`, `0.001644` at `n = 18`) and `(q = 4, w = n)` (`0.001255` at `n = 14`, `0.001621` at `n = 18`) yield `phi_s > 0`.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_quorum_pivotal_vote_states/study.py
```
