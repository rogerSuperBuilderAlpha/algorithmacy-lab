# heavy_and_any_cut — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses were committed first (`44437138`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3 supported (3 of 3).** C1 passed.

"Heavy AND any light" means the hub fires when the heavy voter (P1) and at least one light voter say
yes.

| weights | quota | rule | η | exact Φ | naive Φ | ratio | weakest cut |
|---|---:|---|---:|---:|---:|---:|---|
| (3,1,1,1) | 4 | heavy AND any light | 0.1 | 0.009995679 | 0.005282153 | 1.892 | {S,P1} / {P2} / {P3} / {P4} |
| (3,1,1,1) | 4 | heavy AND any light | 0.2 | 0.012971794 | 0.006290305 | 2.062 | same |
| (4,1,1,1,1) | 5 | heavy AND any light | 0.1 | 0.005199045 | 0.002512781 | 2.069 | {S,P1} / {P2} / … / {P5} |
| (4,1,1,1,1) | 5 | heavy AND any light | 0.2 | 0.006136087 | 0.002653523 | 2.312 | same |
| (2,1,1,1) | 4 | heavy AND two lights | 0.1 | 0.000868757 | 0.000868757 | 1.000 | {P2} / rest |
| (2,1,1,1) | 4 | heavy AND two lights | 0.2 | 0.002331243 | 0.002331243 | 1.000 | {P2} / rest |

- **H1 SUPPORTED.** For both "heavy AND any light" rules, at both noise levels, exact Φ is well above
  the naive value (1.9 to 2.3 times).
- **H2 SUPPORTED.** In all four, the weakest cut keeps S with the heavy voter and puts every light
  voter in its own part.
- **H3 SUPPORTED.** "Heavy AND two lights" follows the naive law exactly, with a single light-voter cut.

## What this means

The failure in #1397 was not a one-off. For every "heavy AND any light" rule tested, the weakest link
is a cut that isolates every light voter, and the naive single-voter formula undercounts Φ, by more
as the group and the noise grow. When two light voters are needed, a single light voter is the
weakest link again and the naive law holds.

## Limits

Three rules, two noise levels, all-off state. No formula for the many-part cut value is proposed yet.
