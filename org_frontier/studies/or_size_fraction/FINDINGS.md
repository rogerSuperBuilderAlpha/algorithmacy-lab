# or_size_fraction — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`4af4049a`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3 supported (3 of 3), as predicted.** The conjecture from #1379 survives its
first out-of-sample test.

| η | OR2 | OR3 | OR4 |
|---:|---:|---:|---:|
| 0.22 | — | 0.913341 | 0.949874 |
| 0.25 (control) | — | 0.740343 | 0.740343 |
| 0.28 | — | 0.589062 | 0.565500 |
| 0.30 | 0.475718 | 0.499504 | — |
| 1/3 | 0.368922 | 0.368922 | — |
| 0.36 | 0.291753 | 0.026429 | — |

- **C1 PASS.** OR3 = OR4 = 0.740343 at η = 0.25.
- **H1 SUPPORTED.** OR2 − OR3 at η = 1/3 is −2.8e-16, equal to float precision.
- **H2 SUPPORTED.** OR3 is ahead of OR2 at η = 0.30 and behind at 0.36.
- **H3 SUPPORTED.** OR4 is ahead of OR3 at η = 0.22 and behind at 0.28.

With #1379, the equality OR_n = OR_{n+1} at η = 1/(n + 1) now holds for n = 2, 3 and 4, to 1e-14
or better. The larger group wins below that η and loses above it.

## Notes (not pre-registered)

- At η = 0.36, OR3 falls to 0.026429. Its max-φ state is 0111, not the all-off state that holds
  everywhere else in this study. Above η = 1/3 the all-off state may lose most of its Φ, but we did
  not check that.
- No derivation is offered. The equalities are exact to round-off, which points to an algebraic
  identity in the one-party cut value.

## Limits

n ≤ 4 for new points. The 4/5 equality is from #1379. η = 1/6 for five against six parties was not
tried, because the 7-node partition count is large.
