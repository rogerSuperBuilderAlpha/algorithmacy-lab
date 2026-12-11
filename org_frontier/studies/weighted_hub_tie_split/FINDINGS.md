# weighted_hub_tie_split — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`95ba34bc`). Results: `results/run_output.txt`, `results/results.json`. The scored run was
the first run.

**Scores: H1, H2, H3 supported (3 of 3), as predicted.**

Weights (2, 1, 1), independent input noise, max-φ_s state, 150 partitions per case.

| η | quota | rule | state | whole Φ | near-ties | ratio | cheapest cut raw φ |
|---:|---:|---|---|---:|---:|---:|---:|
| 0.1 | 1 | anyone (OR) | 0000 | 1.854569 | 7 | 3.000000 | 0.618190 |
| 0.1 | 2 | P1, or P2 and P3 | 0000 | 0.017672 | 2 | 1.000000 | 0.017672 |
| 0.1 | 3 | P1 and (P2 or P3) | 1000 | 0.017672 | 2 | 1.000000 | 0.017672 |
| 0.1 | 4 | everyone (AND) | 1111 | 1.854569 | 7 | 3.000000 | 0.618190 |
| 0.2 | 1 | anyone (OR) | 0000 | 1.041518 | 7 | 3.000000 | 0.347173 |
| 0.2 | 2 | P1, or P2 and P3 | 0000 | 0.023836 | 2 | 1.000000 | 0.023836 |
| 0.2 | 3 | P1 and (P2 or P3) | 1000 | 0.023836 | 2 | 1.000000 | 0.023836 |
| 0.2 | 4 | everyone (AND) | 1111 | 1.041518 | 7 | 3.000000 | 0.347173 |

- **C1 PASS.** Each reported partition recomputes to the reported φ.
- **C2 PASS.** Quotas 1 and 4 reproduce the symmetric OR/AND values with ratio 3.
- **H1 SUPPORTED.** At quotas 2 and 3 the ratio is 1, so the reported φ is the cheapest cut.
- **H2 SUPPORTED.** At quotas 2 and 3 the near-tie set is exactly the two cuts that split off one
  light party (`{P2} | rest` and `{P3} | rest`).
- **H3 SUPPORTED.** Quotas 2 and 3 give the same whole Φ at each η (0.017672 and 0.023836).

## Notes (not pre-registered)

- Double weight on P1 makes the cheapest cut split off a *light* party, never P1.
- The uneven hubs score below the even 2-of-3 majority at the same noise (0.026981 and 0.036624 in
  #1373).
- The inflation that `symmetric_hub_near_ties` (#1371) found shows up exactly where the rule is OR
  or AND. Weights that leave the rule unchanged (quotas 1 and 4 here) keep it. Weights that create
  a new rule remove it.

## Limits

One weight pattern, three parties, two noise levels, the max-φ state only.
