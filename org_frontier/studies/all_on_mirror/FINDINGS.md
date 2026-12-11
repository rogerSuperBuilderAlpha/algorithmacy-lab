# all_on_mirror — findings

Exact IIT 4.0, PyPhi pin `b78d0e342`. Hypotheses were committed first (`2160196d`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed. Every prediction was a number already
published for the mirror-image all-off case.

| all-on case | mirror source | predicted | PyPhi |
|---|---|---:|---:|
| 3-of-4, η = 0.30 | 2-of-4 all-off (#1391) | 0.027344339 | 0.027344339 |
| 4-of-6, η = 0.10 | 3-of-6 all-off (#1391) | 0.001941128 | 0.001941128 |
| 3-of-4, η = 0.47 | 2-of-4 all-off (#1395) | −0.064486657 | −0.064486657 |
| 4-of-5, η = 0.45 | 2-of-5 all-off (#1395) | −0.094822606 | −0.094822606 |

- **H1 SUPPORTED.** All four values match to the 9 printed digits.
- **H2 SUPPORTED.** 3-of-4, 4-of-5 and 4-of-6 switch their all-on effect state to "hub off, parties
  on" at the mirror switch points 0.451808, 0.416773 and 0.467229 (±1e-5).
- **H3 SUPPORTED.** 2-of-4 and 2-of-5 keep the all-on effect state from η = 0.30 to 0.499.

## What this means

Every all-off closed form found today (#1391, #1394, #1395) also gives the all-on state, by swapping
k for n − k + 1. As #1387 found for AND and OR, the two states are exact mirror images.

## Limits

Symmetric hubs, n ≤ 6. The CI check is slow (about 10 min) because the 7-node all-on case takes
much longer than the all-off one; why was not looked into.
