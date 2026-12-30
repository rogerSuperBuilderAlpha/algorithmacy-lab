# Open-Source Governance and Bus-Factor Capture (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit open-source project assigns unit 0 to the lead maintainer or corporate sponsor, unit 1 to the co-maintainer and CI gate, units 2 and 3 to core reviewers, and units 4 and 5 to community contributors. Four governance regimes are compared, along with a bus-factor-1 loss test that freezes unit 0 as a background condition (`subset=(1, ..., n-1)`):

1. `corporate_captured_oss`: sponsor and CI gate control merges with zero contributor feedback.
2. `bdfl_bottleneck`: single maintainer hub `[0]` mediating all bidirectional feedback (2-level star through `[0]` at `n = 16, 20`).
3. `maintainer_council`: shared merge authority across `[0, 1]` plus bidirectional reviewer feedback and contributor-to-reviewer review channels.
4. `federated_rfc_governance`: cross-cutting Mobius-like RFC and deliberative contributor review feedback uniting all three tiers.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

Both formalisms agree to six decimal places on all four regimes.

| Regime | phi_s (all-1) | Bus-Factor-1 surviving phi_s | maximal_complex | macro winner | AC asym |
|---|---:|---:|---|---|---:|
| `corporate_captured_oss` | 0.0000 | 0.0000 | 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | +1.00 |
| `bdfl_bottleneck` | 0.0039 | 0.0000 | 0.0792 `[0]` | 0.0792 `[[0]]` | +0.40 |
| `maintainer_council` | 0.0545 | 0.0288 | 0.1743 `[0, 1]` | 0.5168 `[[0, 2], [1, 3]]` | +0.13 |
| `federated_rfc_governance` | 0.7367 | 0.1847 | 0.7367 `[0..5]` | 0.7367 `[[0]..[5]]` | +0.00 |

Under `bdfl_bottleneck`, the maximal complex collapses onto the single lead `[0]` and losing unit 0 drives surviving integration to 0.0000 at every scale. Sharing authority in a `maintainer_council` preserves 0.0288 after losing unit 0, while `federated_rfc_governance` raises whole-project integration to 0.7367 (13.5x council, 189x BDFL), preserves 0.1847 after losing unit 0 (6.4x council), unifies all 6 units in the maximal complex, and restores 0.00 actual-causation asymmetry.

### Part B: Large-n Scaling and Bus-Factor-1 Loss (n = 16, 20, UPPER_BOUND)

- `corporate_captured_oss`: 0.0000 before and after bus-factor-1 loss at both `n = 16` and `n = 20`.
- `bdfl_bottleneck`: `0.0005 -> 0.0000` at `n = 16`, `0.0000 -> 0.0000` at `n = 20`.
- `maintainer_council`: `0.0017 -> 0.0017` at `n = 16`, `0.0005 -> 0.0005` at `n = 20`.
- `federated_rfc_governance`: `0.0458 -> 0.0431` at `n = 16` (94 percent retention) and `0.0237 -> 0.0222` at `n = 20` (94 percent retention, 44x council).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
