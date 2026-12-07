# or_sign_jump — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`131517a8`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H2, H3 supported; H1, H4 refuted.** C1 passed.

All-off state, after 20 bisection steps (bracket width below 5e-8):

| hub | η* | (n+1)·η* | Φ just below | Φ just above | cut below | cut above |
|---|---:|---:|---:|---:|---|---|
| OR2 | 0.409062 | 1.2272 | 0.168373 | −0.133213 | 3 parts (every node apart) | 2 parts {S} / {P1 P2} |
| OR3 | 0.357989 | 1.4320 | 0.286324 | −0.184431 | 4 parts (every node apart) | 2 parts {S} / {P1 P2 P3} |
| OR4 | 0.320830 | 1.6042 | 0.376047 | −0.198410 | 5 parts (every node apart) | 2 parts {S} / {P1..P4} |

- **H1 REFUTED, but only by the size threshold.** OR3 and OR4 pass (above 0.2 before, below −0.1
  after). OR2 jumps from 0.168373 to −0.133213, which is a jump of 0.30 across a gap below 5e-8, but
  0.168 misses the pre-registered 0.2. All three are jumps, not slopes.
- **H2 SUPPORTED.** Below η*, the reported cut splits every node apart. Above it, the reported cut is
  2 parts: the hub alone against all parties together, with the parties' links into the hub cut.
- **H3 SUPPORTED.** Above η*, the full search over all partitions (22, 150 and 1061) finds the same
  cut and the same normalized φ as `sia`: −0.066606, −0.061477, −0.049602. As in #1372, the negative
  value is the real minimum of PyPhi's own key, not a missed cut.
- **H4 REFUTED.** (n + 1)·η* is 1.2272, 1.4320 and 1.6042. It is not constant.

## What this means (corrected after #1383)

The first version of this section said the jump came from PyPhi choosing a different cut, while
each cut's own value stayed smooth. **That was wrong.** `cut_crossing_trace` (#1383) traced both
cuts. They have the same raw φ at every η tested, and that shared value itself jumps: for OR3, from
0.295737 at η = 0.355 to −0.181471 at η = 0.360. The change of reported cut is a side effect of the
sign. When the raw φ values are equal, PyPhi's key (lowest normalized φ) picks the cut with the
largest normalizer while φ is positive, and the one with the smallest normalizer once φ is negative.
What makes the shared value jump has not been tested yet.

## Limits

All-off state only; n ≤ 4. A closed form for η* was not found.
