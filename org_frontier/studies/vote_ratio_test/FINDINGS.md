# vote_ratio_test — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The conjecture, predictions and hypotheses were committed first
(`dd74285d`). Results: `results/run_output.txt`, `results/results.json`. The scored run was the first
run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed. The pattern spotted after the fact in #1390
survives an out-of-sample test.

**Closed form (all-off state, k-of-n hub, 1 < k < n):**

Φ = A0 · log2(2·A0 / (A0 + A1)) / Σ_{j<k} C(n, j),

where A_m = P(fewer than k observed yeses | m parties actually on).

| hub | η | predicted | PyPhi |
|---|---:|---:|---:|
| 2-of-3 | 0.05 | 0.015760636 | 0.015760636 |
| 2-of-3 | 0.30 | 0.032045752 | 0.032045752 |
| 2-of-4 | 0.30 | 0.027344339 | 0.027344339 |
| 3-of-4 | 0.05 | 0.000421189 | 0.000421189 |
| 3-of-4 | 0.30 | 0.005062785 | 0.005062785 |
| 2-of-5 | 0.05 | 0.019327337 | 0.019327337 |
| 3-of-5 | 0.25 | 0.004900567 | 0.004900567 |
| 4-of-5 | 0.30 | 0.000845596 | 0.000845596 |
| 3-of-6 | 0.10 | 0.001941128 | 0.001941128 |

- **H1 SUPPORTED.** All eight n ≤ 5 cases match within 1e-9.
- **H2 SUPPORTED.** 3-of-6 (seven nodes) matches within 1e-9.
- **H3 SUPPORTED.** Every case uses the single-voter cut {P1} / rest, and Φ is the cause-side φ.

## What this means

With #1388 (OR and AND hubs) and this result, the all-off Φ of every symmetric threshold hub tested
has a closed form. The cut search and the partition count drop out. The k-of-n value is the
single-voter effect term divided by the number of input patterns that fall short of the quota. Why
the cause side equals that ratio is still not derived.

## Limits

All-off state, n ≤ 6, η ≤ 0.30. No specified-state flip was reached at these η. The ratio is
confirmed, not explained.
