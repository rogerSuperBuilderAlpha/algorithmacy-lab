# or_and_tie_law — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed
first (`0415c852`). Results: `results/run_output.txt`, `results/results.json`. The scored run was
the first run.

**Scores: H1, H2, H3, H4 supported (4 of 4), as predicted.**

| case | η | state | partitions | whole Φ | near-ties | cheapest cut raw φ | whole Φ / cheapest | partitions at m = 1 … n |
|---|---:|---|---:|---:|---:|---:|---:|---|
| OR3 (control) | 0.1 | 0000 | 150 | 1.854569 | 7 | 0.618190 | 3.000000 | 3, 3, 1 |
| OR4 | 0.1 | 00000 | 1061 | 2.225483 | 15 | 0.556371 | 4.000000 | 4, 6, 4, 1 |
| AND4 | 0.1 | 11111 | 1061 | 2.225483 | 15 | 0.556371 | 4.000000 | 4, 6, 4, 1 |
| OR4 | 0.2 | 00000 | 1061 | 1.110953 | 15 | 0.277738 | 4.000000 | 4, 6, 4, 1 |
| AND4 | 0.2 | 11111 | 1061 | 1.110953 | 15 | 0.277738 | 4.000000 | 4, 6, 4, 1 |
| OR5 | 0.1 | 000000 | 7896 | 2.503668 | 31 | 0.500734 | 5.000000 | 5, 10, 10, 5, 1 |

- **C1 PASS.** Each reported partition recomputes to the reported φ.
- **C2 PASS.** OR3 at η = 0.1 reproduces #1371: 1.854569, 7 near-ties, ratio 3.
- **H1 SUPPORTED.** The near-tie count is 2^n − 1 in every new case: 15 with four parties, 31 with five.
- **H2 SUPPORTED.** The reported φ is exactly n times the cheapest cut: 4.000000 and 5.000000.
- **H3 SUPPORTED.** The near-tie raw φ values are m times the cheapest, for m = 1 … n, with
  C(n, m) partitions at each m.
- **H4 SUPPORTED.** The 4-party OR and AND give the same whole Φ at each η.

So for symmetric OR/AND hubs under independent input noise, this pattern held in every case tested
(n = 3, 4, 5 and η = 0.1, 0.2; the n = 5, η = 0.2 point is from #1371). Each set of m singled-out
parties is a near-tie, its raw φ is m × the one-party cut, and PyPhi reports the m = n member.

## Notes (not pre-registered)

- OR4 at η = 0.2 gives 1.110953, the same value #1371 found for OR5 at η = 0.2. The one-party cuts
  differ (0.277738 against 0.222191), but n × the one-party cut is equal to six decimals. At η = 0.1
  the values rise with n (1.854569, 2.225483, 2.503668). We have not explained the η = 0.2
  coincidence.

## Limits

Unit weights, independent input noise, the max-φ state only, n ≤ 5.
