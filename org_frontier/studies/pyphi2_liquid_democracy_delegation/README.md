# Liquid Democracy and Proxy Delegation Concentration (n = 6 exact; n = 16, 20 UPPER_BOUND)

Models 4 liquid-democracy delegation architectures on a 6-unit assembly (`n = 6` exact under `IIT_4_0_2023` & `IIT_4_0_2026`, with `maximal_complex()`, `macro.complexes()`, and `actual.account()` asymmetry) and at organizational scale (`n = 16, 20` under PR #187 `UPPER_BOUND`).

## Key Results (`n = 6`, `IIT_4_0_2026`)

1. **`direct_deliberative` (no delegation):** Highest integration (`phi_s = 0.852018` at both `d = 0` and `d = 1`, 100% dissent-resilient), unified macro, balanced AC asymmetry (`0.0000`).
2. **`super_delegate_capture` (passive delegation, no recall):** Complete collapse (`phi_s = 0.000000` at `d = 0` and `d = 1`), macro captured strictly by delegates `[[0, 1]]`, AC asymmetry `+1.0000`.
3. **`competing_delegates_with_recall` (2 delegates + active recall):** Restores positive whole-system `phi_s = 0.160516` at `d = 0`, escapes delegate-only macro capture, and reverses AC asymmetry to `-0.1084` (voter-led), though ferromagnetic recall collapses at `d = 1` (`0.000000`).
4. **`delegation_cycle` (circular proxy chain):** Strongly connected shift cycle maintains high `phi_s` (`0.716484` at `d = 0`, `0.842107` at `d = 1`) and balanced AC asymmetry (`0.0000`).
5. **Large-`n` scaling (`n = 16, 20`, `UPPER_BOUND`):** `super_delegate_capture` remains `0.000000` at every scale while `direct_deliberative`, `competing_delegates_with_recall`, and `delegation_cycle` sustain positive `phi_s`.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_liquid_democracy_delegation/study.py
```
