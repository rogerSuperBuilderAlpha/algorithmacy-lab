# naive_law_census — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. The census (`census.py`) and hypotheses were committed first
(`3cecb75f`). Results: `results/run_output.txt`, `results/results.json`. All at η = 0.1, all-off
state, 18 weighted rules.

**Run and scoring note.** In the first scored run the H1 check in `run.py` required a cut printed as
`4 parts: {SP1P2,P3,P4}`. That string cannot occur: S with both heavies plus two single light voters
is three parts, which is what the written hypothesis describes. The first run therefore printed
"H1: REFUTED". The check was corrected to `3 parts:` and the script re-run; every other output line
is identical (first-run output differed only in the H1 line). Scores below use the corrected check;
the coded first-run H1 verdict was REFUTED.

**Scores: H1 supported (after the correction above), H2 refuted, H3 supported.** C1 passed.

- **H1 SUPPORTED.** (2,2,1,1) q5 (both heavies AND any light): Φ = 0.000623219 vs naive 0.000400238,
  cut {S,P1,P2} / {P3} / {P4}.
- **H2 REFUTED.** 13 of the 15 other rules match the naive law within 1e-9. Two do not:
  - (2,2,1,1) q3: Φ = 0.025612947 vs naive 0.016134435, cut {S,P1,P2} / {P3} / {P4}.
    This rule fires when a heavy voter and any second voter say yes.
  - (3,2,1,1) q3: Φ = 0.014973944 vs naive 0.009524515, same kind of cut.
    This rule fires when P1 says yes, or when P2 and any light voter say yes.
- **H3 SUPPORTED.** (2,1,1) q3 and (3,1,1,1) q4 fail again, as in #1397 and #1398.

| rule | type | exact Φ | naive Φ | match |
|---|---|---:|---:|---|
| (1,1,1) q2 | other | 0.026980609 | 0.026980609 | yes |
| (2,1,1) q2 | other | 0.017671800 | 0.017671800 | yes |
| (2,1,1) q3 | core-AND-any | 0.016637715 | 0.010582794 | no |
| (1,1,1,1) q2 | other | 0.029590834 | 0.029590834 | yes |
| (1,1,1,1) q3 | other | 0.001424197 | 0.001424197 | yes |
| (2,1,1,1) q2 | other | 0.024282548 | 0.024282548 | yes |
| (2,1,1,1) q3 | other | 0.006615406 | 0.006615406 | yes |
| (2,1,1,1) q4 | other | 0.000868757 | 0.000868757 | yes |
| (2,2,1,1) q2 | other | 0.015904620 | 0.015904620 | yes |
| (2,2,1,1) q3 | other | **0.025612947** | 0.016134435 | **no** |
| (2,2,1,1) q4 | other | 0.001042543 | 0.001042543 | yes |
| (2,2,1,1) q5 | core-AND-any | 0.000623219 | 0.000400238 | no |
| (3,1,1,1) q3 | other | 0.000743447 | 0.000743447 | yes |
| (3,1,1,1) q4 | core-AND-any | 0.009995679 | 0.005282153 | no |
| (3,2,1,1) q3 | other | **0.014973944** | 0.009524515 | **no** |
| (3,2,1,1) q5 | other | 0.000473016 | 0.000473016 | yes |
| (3,2,2,1) q4 | other | 0.006792426 | 0.006792426 | yes |
| (3,2,2,1) q5 | other | 0.000578140 | 0.000578140 | yes |

## What this means

The naive law fails in 5 of 18 rules, not only the 3 "core AND any light" ones. In all five failures
the weakest cut keeps S with the heavy voter(s) and puts each weight-1 voter in its own part. A
pattern read off the five (not tested): in each, the light voters can only matter by joining a heavy
voter, and any single light voter is enough to do so. The predicate in `census.py` was too narrow.

## Limits

η = 0.1 only, n ≤ 4, weights 1–3. The broader pattern above is post hoc.
