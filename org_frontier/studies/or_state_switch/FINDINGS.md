# or_state_switch — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`14455f8d`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3, H4 all refuted (0 of 4).** C1 passed.

All-off-state Φ (and the max over states, with the state that has it):

| η | OR2 all-off | OR2 max | OR3 all-off | OR3 max | OR4 all-off | OR4 max |
|---:|---:|---:|---:|---:|---:|---:|
| 0.30 | 0.475718 | same | 0.499504 | same | 0.466204 | same |
| 0.32 | 0.410247 | same | 0.418452 | same | 0.379397 | same |
| 0.34 | 0.348949 | same | 0.345459 | same | **−0.170515** | 0.009102 (01111) |
| 0.36 | 0.291753 | same | **−0.181471** | 0.026429 (0111) | −0.143010 | 0.009455 (01111) |
| 0.38 | 0.238589 | same | −0.152421 | 0.025231 (0111) | −0.117238 | 0.009532 (01111) |
| 0.40 | 0.189385 | same | −0.124209 | 0.023283 (0111) | −0.093255 | 0.009264 (01111) |
| 0.45 | **−0.073026** | 0.032927 (011) | −0.058257 | 0.014689 (0111) | −0.041193 | 0.006589 (01111) |

- **H1 REFUTED.** At η = 0.45, OR2's all-off state goes negative too, and the max moves to 011.
- **H2 REFUTED.** OR3's all-off Φ is still 0.345459 at η = 0.34. The collapse falls between 0.34 and
  0.36, not between 1/3 and 0.34.
- **H3 REFUTED.** OR4's all-off Φ is still 0.466204 at 0.30 and 0.379397 at 0.32. It collapses
  between 0.32 and 0.34.
- **H4 REFUTED.** OR3's max falls slowly from 0.026429 at 0.36 to 0.023283 at 0.40. Nothing recovers.

## What the run shows

- The collapse is not a slide. The all-off state goes from clearly positive (about 0.35–0.38) to
  clearly negative (about −0.17 to −0.18) between two grid points 0.02 apart. The negative values
  then shrink toward 0 as η rises.
- The collapse point falls as the group grows: OR2 between 0.40 and 0.45, OR3 between 0.34 and
  0.36, OR4 between 0.32 and 0.34. It is not at 1/n; for OR3 it is above 1/3.
- After the collapse, the best state is "hub off, every party on", and its Φ is small (under 0.033).
  Larger groups score lower there: about 0.025 for OR3 and 0.009 for OR4.
- Negative whole Φ on this pin was traced to an early stop in `sia` in #1372. Whether this jump is
  the same mechanism has not been checked.

## Limits

One grid, spacing 0.02 (0.05 at the top end). The exact jump points are not located. n ≤ 4.
