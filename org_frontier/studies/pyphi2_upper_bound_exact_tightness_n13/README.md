# PR #187 UPPER_BOUND vs EXACT Tightness Audit at n = 13

`n = 13` is the system-size threshold where PR #187 (`404a74b81`) switches its default `mip_search` from `EXACT` to `UPPER_BOUND`. Across 6 sparse `n = 13` networks (`coercive_capture`, `conformist_ising_ring`, `deliberative_parity_ring`, `mobius_heterarchy`, `bidirectional_hierarchy`, `perturbed_asymmetric_ring`) at both `d = 0` and `d = 1` (12 pairs), this study runs both `UPPER_BOUND` and `EXACT` under `IIT_4_0_2026`. For every pair it records raw `phi`, the normalized `partition_score`, `score_diff = score_UB - score_EXACT`, `score_rel_gap_pct`, and the number of severed connections.

## Key Results

- **Normalized-score upper bound holds for 12/12 pairs, with 0 violations.** `score_UB >= score_EXACT` holds in every pair within floating-point tolerance (`1e-12`; two pairs differ by roughly `1e-19`). The maximum relative score gap is **+1.90%** (`1.895855%`). The scores match in 10/12 pairs.
- **Raw `phi_UB < phi_EXACT` on `mobius_heterarchy` is expected IIT 4.0 behavior.** At both `d = 0` and `d = 1`, `UPPER_BOUND` returns raw `phi = 0.56814920` from a 5-part cut severing **86** connections, and `EXACT` returns raw `phi = 0.57054527` from a 6-part cut severing **88** connections. IIT 4.0 selects the partition with the smallest normalized score: `0.0066064` for `UPPER_BOUND` and `0.0064835` for `EXACT`. As documented in `pyphi/models/sia.py:258-265`, the score of any valid partition is an upper bound on the smallest score, while raw `phi` and `normalized_phi` can be lower than at the true minimum partition. This clears the earlier apparent raw-phi discrepancy (PW-21); it is not a bug.
- **Null analyses:** `coercive_capture` returns `partition_score = None` at both states because the system is reducible. Those two pairs are recorded as score `0.0` and flagged with `null_partition_score_*`. Relative gaps are recorded as `0.0` when both scores are zero.
- All `sia` results have `specified_state_certified = None`, which PR #187 documents as meaning that all states were compared.

| Topology | d | phi UB | phi EXACT | score UB | score EXACT | Relative score gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `coercive_capture` | 0 | 0.00000000 | 0.00000000 | 0.000000000 (null) | 0.000000000 (null) | 0.00% |
| `coercive_capture` | 1 | 0.00000000 | 0.00000000 | 0.000000000 (null) | 0.000000000 (null) | 0.00% |
| `conformist_ising_ring` | 0 | 0.01550940 | 0.01550940 | 0.000369272 | 0.000369272 | 0.00% |
| `conformist_ising_ring` | 1 | 0.00000000 | 0.00000000 | 0.000000000 | 0.000000000 | 0.00% |
| `deliberative_parity_ring` | 0 | 0.28171914 | 0.28171914 | 0.003353799 | 0.003353799 | 0.00% |
| `deliberative_parity_ring` | 1 | 0.28171914 | 0.28171914 | 0.003353799 | 0.003353799 | 0.00% |
| `mobius_heterarchy` | 0 | 0.56814920 | 0.57054527 | 0.006606386 | 0.006483469 | 1.90% |
| `mobius_heterarchy` | 1 | 0.56814920 | 0.57054527 | 0.006606386 | 0.006483469 | 1.90% |
| `bidirectional_hierarchy` | 0 | 0.00880873 | 0.00880873 | 0.000244687 | 0.000244687 | 0.00% |
| `bidirectional_hierarchy` | 1 | 0.00000000 | 0.00000000 | 0.000000000 | 0.000000000 | 0.00% |
| `perturbed_asymmetric_ring` | 0 | 0.15278949 | 0.15278949 | 0.001818923 | 0.001818923 | 0.00% |
| `perturbed_asymmetric_ring` | 1 | 0.00000000 | 0.00000000 | 0.000000000 | 0.000000000 | 0.00% |

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_upper_bound_exact_tightness_n13/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_upper_bound_exact_tightness_n13
```
