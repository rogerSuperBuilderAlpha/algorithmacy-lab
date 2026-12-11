# correlated_errors_n4 — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`2d7c573e`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run (`--full`).
η = 0.2, error model copied from #1361.

**Scores: H1, H3 and H4 supported; H2 refuted (3 of 4). The self-duality explanation is refuted.**

| hub | ρ = 0 | ρ = 0.5 | ρ = 1 |
|---|---:|---:|---:|
| 3 parties, quota 2 (control) | 0.036624 | — | 0.000000 |
| 4 parties, quota 2 | 0.035822 | 0.023882 | 0.000000 |
| 4 parties, quota 3 | 0.035822 | 0.023882 | 0.000000 |
| 5 parties, quota 3 | — | — | 0.000000 |

- **C1 PASS.** The 3-party majority reproduces #1361 at ρ = 0 and 1.
- **H1 SUPPORTED.** Quotas 2 and 3 of 4 give the same whole Φ at every ρ.
- **H2 REFUTED.** We predicted that four-party quotas, which are not self-dual, would keep Φ > 0
  under fully shared errors. Both fall to exactly 0 at ρ = 1. Self-duality is not what zeroes Φ.
- **H3 SUPPORTED.** With quota 2 of 4, Φ falls from 0.035822 to 0.023882 to 0.
- **H4 SUPPORTED.** The 5-party majority has Φ = 0 at ρ = 1.

At ρ = 0.5 the MIP of both 4-party hubs is a 3-part cut, {P1}, {P2}, {S P3 P4}. At ρ = 0 it is
{P1} | rest.

## What this leaves open

In #1361, OR and AND (quotas 1 and 3 of 3) kept Φ > 0 at ρ = 1. Every middle quota we have now run
(2 of 3, 2 of 4, 3 of 4, 3 of 5) goes to 0. Whether the line falls between unanimous rules (OR, AND)
and the rest is not tested here.

## Limits

η = 0.2 only. Three values of ρ. The 5-party hub at ρ = 1 only.
