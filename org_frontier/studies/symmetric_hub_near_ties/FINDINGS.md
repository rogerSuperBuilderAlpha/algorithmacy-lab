# symmetric_hub_near_ties — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PRECISION = 13`.
Hypotheses committed first (`a4477de8`). Results: `results/run_output.txt`, `results/results.json`,
`results/posthoc_output.txt`.

**Scores: H1, H2, H3, H4 supported (4 of 4), as predicted.**

**Disclosure.** The first attempt failed control C1 (`results/run_output_first_attempt.txt`). Its
hypothesis lines were never scored. The cause was in our own code: it matched the reported partition
by the first printed line only, and several partitions with different cut directions share that
line. We changed the match to the full printed form and reran. Nothing else changed. A `--quick`
flag (three-party cases only, for CI) was added after the scored run.

| case | η | max-φ state | partitions | whole Φ | near-ties (within 1e-12) | smallest raw φ among them | ratio | `len(sia.ties)` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| OR, 3 parties | 0.1 | 0000 | 150 | 1.854569 | 7 | 0.618190 | 3.000000 | 1 |
| OR, 3 parties | 0.2 | 0000 | 150 | 1.041518 | 7 | 0.347173 | 3.000000 | 1 |
| AND, 3 parties | 0.1 | 1111 | 150 | 1.854569 | 7 | 0.618190 | 3.000000 | 1 |
| AND, 3 parties | 0.2 | 1111 | 150 | 1.041518 | 7 | 0.347173 | 3.000000 | 1 |
| OR, 5 parties | 0.2 | 000000 | 7896 | 1.110953 | 31 | 0.222191 | 5.000000 | 1 |
| AND, 5 parties | 0.2 | 111111 | 7896 | 1.110953 | 31 | 0.222191 | 5.000000 | 1 |

- **C1 PASS.** All six reported values match #1361/#1364/#1366, and each reported partition, found
  by its full form, recomputes to the same raw φ.
- **H1 SUPPORTED.** Every case has more than one near-tie: 7 with three parties, 31 with five. The
  normalized-φ spread inside each set is at most 1.25e-16.
- **H2 SUPPORTED.** In every case the reported partition, with every node on its own, has the
  largest raw φ in the near-tie set.
- **H3 SUPPORTED.** The largest raw φ divided by the smallest is 3.000000 with three parties and
  5.000000 with five.
- **H4 SUPPORTED.** `sia.ties` has length 1 in all six cases, against 7 or 31 near-ties.

## Post hoc (not pre-registered)

`posthoc.py`, `results/posthoc_output.txt`.

- **Which partitions tie.** In each three-party case the 7 near-ties are 3 two-part, 3 three-part
  and 1 four-part partitions. Their raw φ is 1, 2 and 3 times the smallest (0.618190, 1.236379,
  1.854569 at η = 0.1). With five parties the 31 near-ties are 5, 10, 10, 5 and 1 partitions of 2
  to 6 parts, with raw φ 0.222191, 0.444381, 0.666572, 0.888762 and 1.110953. So raw φ is
  proportional to the number of parties split off, and each normalized value is the same.
- **Float round-off does not decide the pick.** The reported partition has the smallest float
  normalized φ in only 3 of 6 cases (AND3 at both η, AND5). In the other 3, another partition is
  smaller by at most about 1.2e-16. PyPhi compares φ values with `PyPhiFloat`, which treats values
  within 10^−PRECISION = 1e-13 as equal. So all near-ties count as equal on normalized φ, and the
  second key, the largest raw φ, picks the all-singletons partition. That is the tie rule `cut_ties`
  on main already documents, applied here to the noisy hubs.
- **Why `sia.ties` shows 1.** `sia` collects only partitions equal on *both* keys, normalized φ and
  raw φ. None of the near-ties shares the winner's raw φ, so the list holds only the winner. A
  length of 1 does not mean the MIP is unique.

## What this means for earlier PRs

The symmetric OR and AND baselines (independent mistakes) in `quorum_correlated_errors` (#1361),
`quorum_pair_errors` (#1364), `quorum_shared_block` (#1366, k = 0, quotas 1 and 5) and
`pair_error_jump` (#1370) are tie picks. Their whole Φ is n times the value of the cheapest single
cut. Once the symmetry breaks, the tie breaks too, and the reported value can fall by a factor of n
with no real change in the system. `pair_error_jump` found exactly that. Comparisons in those PRs
between a symmetric OR or AND baseline and a broken-symmetry point mix the two scales. Their
verdicts stand as computed, but "how much Φ fell" from the baseline partly measures this tie rule.
The majority-rule baselines were not tested here.

## Limits

Six symmetric hubs, unit weights, the max-φ state only. The near-tie threshold (1e-12) is ours.
PyPhi's own threshold is 1e-13, and every spread found is far below both.
