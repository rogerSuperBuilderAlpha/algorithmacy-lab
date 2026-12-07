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

## What this means

The jump comes from PyPhi picking a different cut, not from any single cut's value jumping. The
"hub alone" cut's normalized φ crosses zero at η*. Because the ranking uses normalized φ, that cut
then beats the every-node-apart cut, and the reported Φ becomes its negative raw φ. The whole Φ is
therefore discontinuous at η*, and the sign flip is a property of the score as implemented (min over
cuts with negative values allowed). It is not a separate effect of the group.

## Limits

All-off state only; n ≤ 4. We did not check that each cut's own φ is continuous across η* (inferred
from the size of the drop, not shown). A closed form for η* was not found.
