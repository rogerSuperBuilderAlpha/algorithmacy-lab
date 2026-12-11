# specified_state_flip — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`dec397f6`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed. This identifies the cause of the sign jump
found in #1381 and #1382 and traced in #1383.

All-off state of symmetric OR hubs, at the bisection ends either side of η* (gap below 5e-8):

| hub | side | Φ | cause state | II_c | effect state | II_e |
|---|---|---:|---|---:|---|---:|
| OR2 | a | 0.168373 | 000 | 0.517580118 | 000 | 0.517580118 |
| OR2 | b | −0.133213 | 000 | 0.517579953 | **100** | 0.517579999 |
| OR3 | a | 0.286324 | 0000 | 0.550946250 | 0000 | 0.550946250 |
| OR3 | b | −0.184431 | 0000 | 0.550946167 | **1000** | 0.550946245 |
| OR4 | a | 0.376047 | 00000 | 0.588818575 | 00000 | 0.588818575 |
| OR4 | b | −0.198410 | 00000 | 0.588818475 | **10000** | 0.588818620 |

States are written hub first (S, P1, P2, ...).

- **H1 SUPPORTED.** A specified state changes at η* for every n.
- **H2 SUPPORTED.** It is always the effect state. It moves from "all off" to "hub on, parties off".
  The cause state stays all-off.
- **H3 SUPPORTED.** II_c and II_e change by at most 1.65e-7 across η*. The intrinsic information is
  continuous; only the state that achieves it switches.

## What this means

- The sign jump is a tie-switch in the system's specified effect state. At η*, "hub stays off" and
  "hub turns on" give the same effect-side intrinsic information. Past η*, "hub turns on" wins by a
  hair. Every cut's φ is then measured against a different state, which is why all cuts jump
  together (#1383).
- Why φ measured against "hub on" is negative is not shown here.
- So the discontinuity and the negative values in #1381–#1383 come from the argmax choice of the
  specified state, not from the group's structure changing at η*.

## Limits

All-off state only; n ≤ 4; one point either side of η*. The cut-side mechanism for the negative φ
is not shown.
