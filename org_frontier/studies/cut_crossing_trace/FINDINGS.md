# cut_crossing_trace — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`3838ec21`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H2, H3 supported; H1, H4 refuted.** C1 passed. This result corrects the interpretation in
`or_sign_jump` (#1382).

Cut A is "every node apart"; cut B is "hub alone against all parties". All-off state:

| hub | η | `sia` Φ | A raw φ | A normalized | B raw φ | B normalized |
|---|---:|---:|---:|---:|---:|---:|
| OR3 | 0.300 | 0.499504 | 0.499504 | 0.055500 | 0.499504 | 0.166501 |
| OR3 | 0.355 | 0.295737 | 0.295737 | 0.032860 | 0.295737 | 0.098579 |
| OR3 | 0.360 | −0.181471 | −0.181471 | −0.020163 | −0.181471 | −0.060490 |
| OR3 | 0.400 | −0.124209 | −0.124209 | −0.013801 | −0.124209 | −0.041403 |
| OR4 | 0.280 | 0.565500 | 0.565500 | 0.035344 | 0.565500 | 0.141375 |
| OR4 | 0.320 | 0.379397 | 0.379397 | 0.023712 | 0.379397 | 0.094849 |
| OR4 | 0.325 | −0.192221 | −0.192221 | −0.012014 | −0.192221 | −0.048055 |
| OR4 | 0.360 | −0.143010 | −0.143010 | −0.008938 | −0.143010 | −0.035753 |

(Full grid in `results/run_output.txt`.)

- **H1 REFUTED.** The cuts are not smooth across η*. Both jump by the same amount in one grid step:
  OR3 from 0.295737 to −0.181471, and OR4 from 0.379397 to −0.192221.
- **H2 SUPPORTED.** B's normalized φ changes sign between the grid points either side of η*.
- **H3 SUPPORTED.** At every grid point, `sia`'s Φ equals the raw φ of A below η* and of B above it.
  Because A and B have the same raw φ, this holds trivially.
- **H4 REFUTED.** A and B have the same raw φ at every grid point, not just the lowest one.

## What this means

- The two cuts are not competing values. At every η tested they have the same raw φ, and only their
  normalizers differ. B's normalized φ is 3.00 times A's for OR3 (0.166501 / 0.055500) and 4.00
  times for OR4 (0.141375 / 0.035344).
- The jump is in that shared raw φ. It is not caused by PyPhi switching cuts, which was the reading
  given in #1382 and is corrected there.
- The switch of reported cut follows from the sign. PyPhi ranks by lowest normalized φ. With equal
  raw φ, that picks A (largest normalizer) while φ > 0 and B (smallest normalizer) once φ < 0.
- The cause of the jump in the shared value is untested. A likely candidate is a change in the
  system's specified cause or effect state at η*, since every cut's φ would then jump together.

## Limits

Two cuts out of 150 (OR3) and 1061 (OR4). OR3 and OR4 only. Grid step 0.005.
