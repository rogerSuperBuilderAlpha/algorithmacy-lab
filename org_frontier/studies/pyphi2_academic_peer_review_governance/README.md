# Academic Journal and Peer-Review Governance (n = 6 Exact + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Model Architecture

The 6-unit scholarly journal system assigns units 0 and 1 to editors, units 2 and 3 to peer reviewers, and units 4 and 5 to authors and readers. Three governance models are compared:

1. `closed_editorial_gatekeeping`: unidirectional editorial acceptance and rejection without rebuttal feedback.
2. `blind_review_with_rebuttal`: reviewers and authors exchange rebuttal feedback mediated through editors.
3. `open_living_benchmark_review`: transparent cross-cutting deliberative feedback connecting authors, reviewers, editors, and open replication checks.

## Main Results

### Part A: 6-Unit Exact Analysis (IIT_4_0_2023 and IIT_4_0_2026)

Both formalisms agree to six decimal places on all three models.

| Model | phi_s (all-1) | maximal_complex | macro winner | AC asym | AC ed->aut / aut->ed |
|---|---:|---|---|---:|---|
| `closed_editorial_gatekeeping` | 0.0000 | 0.2067 `[0, 1]` | 0.2067 `[[0], [1]]` | +1.00 | 4.66 / 0.00 |
| `blind_review_with_rebuttal` | 0.0764 | 0.1877 `[0, 1]` | 0.5168 `[[0, 2], [1, 3]]` | +0.25 | 3.43 / 0.00 |
| `open_living_benchmark_review` | 0.7367 | 0.7367 `[0..5]` | 0.7367 `[[0]..[5]]` | +0.00 | 0.59 / 0.59 |

Closed editorial gatekeeping yields zero whole-journal integration, confines the maximal complex to the editorial board `[0, 1]`, and produces +1.00 top-down actual-causation asymmetry. Adding blind review with rebuttal lifts micro integration to 0.0764 and drops asymmetry to +0.25, while still excluding authors `[4, 5]` from the winning macro complex (`[[0, 2], [1, 3]]`) and leaving direct author-to-editor causation at 0.00. Open living benchmark review raises integration to 0.7367 (9.6x blind review), makes the entire 6-unit scholarly community the maximal complex and tier-respecting macro winner, and restores exact 0.00 directional asymmetry.

### Part B: Large-n Scaling (n = 16, 20, UPPER_BOUND, IIT_4_0_2026)

- `closed_editorial_gatekeeping`: 0.0000 at `n = 16` and `n = 20`.
- `blind_review_with_rebuttal`: `0.0015` at `n = 16`, `0.0005` at `n = 20`.
- `open_living_benchmark_review`: `0.0458` at `n = 16` (30.5x blind review) and `0.0237` at `n = 20` (47.4x blind review).

## Reproduce

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
