# or_best_group_size — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`a286b71c`). Results:
`results/run_output.txt`, `results/results.json` (full precision). The scored run was the first
run (3 min 52 s on one core).

**Scores: H1, H2, H3 supported (3 of 3), as predicted.** At input noise η, the OR-hub group size
with the most whole Φ is floor(1/η), for every η tested.

| η | OR2 | OR3 | OR4 | OR5 | best n | floor(1/η) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.18 | 0.959778 | 1.180527 | 1.290710 | **1.322977** | 5 | 5 |
| 0.23 | 0.738671 | 0.853165 | **0.875916** | 0.843069 | 4 | 4 |
| 0.29 | 0.510039 | **0.543192** | 0.514222 | 0.456372 | 3 | 3 |
| 0.40 | **0.189385** | 0.023283 | 0.009264 | 0.003698 | 2 | 2 |

- **C1 PASS.** OR3 = OR4 = 0.740343 at η = 0.25.
- **H1 SUPPORTED.** The best size matches floor(1/η) at all four η. Winning margins: 0.032268
  (η = 0.18), 0.022751 (0.23), 0.028970 (0.29), 0.166102 (0.40).
- **H2 SUPPORTED.** Each row rises strictly up to the best size and falls strictly after it. There
  is one peak.
- **H3 SUPPORTED.** The best score falls as noise rises: 1.322977, 0.875916, 0.543192, 0.189385.

## Notes (not pre-registered)

- At η = 0.40 the groups of three or more leave the all-off state. Their max-φ state is "hub off,
  every party on" (0111, 01111, 011111), and their Φ collapses: 0.023283, 0.009264, 0.003698, each
  less than half the size below it. OR2 stays in the all-off state (000). Below η = 1/3 every case
  is in the all-off state.
- OR3 at η = 0.40 (0.023283) matches the OR value at η = 0.40 in `three_party_weight_sweep`
  (0.023282690), a different study using the same hub.
- The pairwise crossings at η = 1/(n + 1) (#1379, `or_size_fraction`) and this one-peak pattern
  fit together: between 1/(n + 1) and 1/n, size n beats both n − 1 and n + 1.

## Limits

Sizes 2–5 only. At η = 0.18 the winner is the largest size scored, so the drop from five to six
parties is predicted, not shown (six parties is 7 nodes, about 5 minutes per state here). Four noise
levels, OR hubs only (AND hubs mirror OR in `three_party_weight_sweep`). No derivation of the law.
