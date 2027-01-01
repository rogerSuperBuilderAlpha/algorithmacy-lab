# Antitrust Structural Separation vs Interoperability Mandates (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

Starting from a captured 6-unit platform monopoly (controllers `[0, 1]`, intermediaries `[2, 3]`, workers `[4, 5]`), four regulatory remedies are evaluated:

1. `monopoly_capture`: status quo coercive lock-in with zero upward worker feedback.
2. `horizontal_breakup`: two disconnected 3-unit competing silos (`{0, 2, 4}` and `{1, 3, 5}`) with mild internal feedback inside each silo and zero cross-platform interoperability.
3. `interoperability_portability`: cross-platform worker switching and shared interoperable protocol feedback uniting both competing platforms.
4. `fiduciary_board_cogovernance`: public-interest fiduciary oversight combined with symmetric deliberative worker representation.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

Both formalisms agree to six decimal places on all four remedies.

| Remedy | phi_s (all-1) | maximal_complex | macro winner (groups) | AC top-down / bottom-up (asym) | AC ctrl->wrk / wrk->ctrl |
|---|---:|---|---|---|---|
| `monopoly_capture` | 0.0000 | 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | 6.20 / 0.00 (+1.00) | 4.66 / 0.00 |
| `horizontal_breakup` | 0.0000 | 0.2118 `[1, 3]` | 0.2966 `[[0, 2]]` | 5.60 / 2.95 (+0.31) | 3.30 / 0.00 |
| `interoperability_portability` | 0.1234 | 0.1234 `[0..5]` | 0.3838 `[[2, 4], [3, 5]]` | 5.50 / 7.15 (-0.13) | 1.89 / 2.84 |
| `fiduciary_board_cogovernance` | 0.7367 | 0.7367 `[0..5]` | 0.7367 `[[0]..[5]]` | 1.18 / 1.18 (+0.00) | 0.59 / 0.59 |

Splitting a captured monopoly into two non-interoperable silos leaves whole-system integration at 0.0000, leaves worker-to-controller actual causation at 0.00, and traps the winning macro complex inside a single silo excluding workers. Mandating interoperability and worker portability restores whole-system integration (0.1234), brings all 6 units into the maximal complex, bridges both platforms in the macro winner (`[[2, 4], [3, 5]]`, 0.3838), and creates strong worker-to-controller causal leverage (2.84 vs 1.89). Fiduciary board co-governance raises whole-system integration to 0.7367 (6.0x interoperability) with exact 0.00 directional asymmetry.

### Part B: Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

- `monopoly_capture` and `horizontal_breakup` remain 0.0000 at both `n = 16` and `n = 20`.
- `interoperability_portability` maintains positive whole-system integration (`0.0024` at `n = 16`, `0.0007` at `n = 20`).
- `fiduciary_board_cogovernance` leads by 19x to 34x (`0.0458` at `n = 16`, `0.0237` at `n = 20`).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
