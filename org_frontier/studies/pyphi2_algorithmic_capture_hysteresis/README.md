# Capture vs Recovery Asymmetry and Institutional Hysteresis (n = 6, 16, 20)

Quantifies the structural asymmetry between algorithmic capture and institutional recovery on 3-tier platform networks (`n = 6` exact with micro `phi_s`, `maximal_complex()`, `macro.complexes()`, and `actual.account()` asymmetry; `n = 16, 20` under PR #187 `UPPER_BOUND`).

## Key Results

1. **One-link capture cliff (`n = 6`):** Starting from `C0_unified_reciprocal` (`phi_s = 0.05643`, AC asymmetry `+0.1194`), severing a single worker upward link (`C1_silence_one_worker_link`) immediately collapses whole-system `phi_s` to `0.00000`. Severing intermediary-to-controller links (`C3_opaque_algo_override`) and adding Blackmail lock-in (`C4_blackmail_lockin`) collapses macro integration onto controller-only `[[0], [1]]` (`tiers = 1`) and drives AC asymmetry to `+1.0000`.
2. **Severe recovery hysteresis (`n = 6`):**
   - `R1_transparency_no_feedback` (removing Blackmail without upward feedback) and `R2_add_lateral_solidarity` (adding worker and intermediary rings without upward feedback) both fail completely (`phi_s = 0.00000`, macro controller-only `[[0], [1]]`, AC asymmetry `+1.0000`).
   - `R3_restore_one_channel_siloed` breaks controller-only macro capture (`[[0, 2], [4]]`, 3 tiers, AC asymmetry `+0.4180`) while whole-system `phi_s` remains `0.00000`.
   - `R4_restore_one_channel_plus_sol` (1 upward channel + lateral solidarity) restores positive whole-system `phi_s = 0.01708` (30.3% of `C0`, 3-tier macro `[[0, 2], [4, 5]]`, AC asymmetry `+0.3411`).
   - `R5_full_reciprocal_recovery` (both upward channels) restores full `phi_s = 0.05643`.
3. **Large-`n` hysteresis ratio (`m : 1`):** On siloed platforms at `n = 16` (`m = 4`, `C0 phi_s = 0.001970`) and `n = 20` (`m = 5`, `C0 phi_s = 0.000575`), severing `1` channel collapses `phi_s` to `0.000000`, whereas recovering from full capture requires restoring all `m` channels (**`4:1` at `n = 16`, `5:1` at `n = 20`**).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_algorithmic_capture_hysteresis/study.py
```
