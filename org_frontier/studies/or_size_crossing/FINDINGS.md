# or_size_crossing — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`909a88dc`). Results:
`results/run_output.txt`, and `results/results.json` (full precision). The scored run was the first
run.

**Scores: H1 and H2 supported. H3 is scored SUPPORTED by the code, but only by a round-off margin.
We count it as refuted in substance.**

Whole Φ of symmetric OR hubs under independent input noise (max over reachable states, always the
all-off state):

| η | OR3 | OR4 | OR5 |
|---:|---:|---:|---:|
| 0.15 | 1.410402 | 1.598456 | 1.698359 |
| 0.20 | 1.041518 | 1.110953 | 1.110953 |
| 0.25 | 0.740343 | 0.740343 | 0.694072 |

- **C1 PASS.** η = 0.2 reproduces #1371 and #1375.
- **H1 SUPPORTED.** At η = 0.15, OR5 (1.698359) is above OR4 (1.598456).
- **H2 SUPPORTED.** At η = 0.25, OR5 (0.694072) is below OR4 (0.740343). So η = 0.2 is a crossing
  for four against five parties, as predicted.
- **H3, a round-off pass.** At η = 0.15, OR4 > OR3 clearly. At η = 0.25 the code scored OR4 > OR3,
  but by 1.1e-16 (0.7403431649752134 against 0.7403431649752132). That is float round-off. OR4 and
  OR3 are equal there, so "four beats three" fails at η = 0.25. The pre-registration gave no
  tolerance, and we report the substance.

## Pattern (not pre-registered)

The two equalities sit at simple fractions:

- OR4 = OR5 at η = 0.2 = 1/5, difference 8.4e-15;
- OR3 = OR4 at η = 0.25 = 1/4, difference 1.1e-16.

This suggests that OR_n and OR_{n+1} have equal whole Φ at η = 1/(n + 1). It is a conjecture from
two points, and the follow-up study `or_size_fraction` tests it.

## Limits

Three party counts, three noise levels, the max-φ state only.
