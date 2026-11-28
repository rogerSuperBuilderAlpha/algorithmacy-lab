# Six platforms: we predicted 42 and 0.0227, and both landed

*We wrote down two numbers for the biggest group we can compute exactly, then ran it.*

## The question

When every platform watches the shared member and every other platform, the whole group's score was 6.0, 12.0,
20.0 and then 30.0 with two to five platforms. That is 2×3, 3×4, 4×5, 5×6 ([post](2026-11-28-five-platforms-thirty.md)).
The fifth was predicted ahead of time. If the pattern is real, six platforms should score 6×7 = 42.

With mixed rules ("anyone can say yes" at the platforms, "everyone must say yes" at the shared member) the score
fell from 0.192645 to 0.093109 to 0.045804, roughly halving each time. We wrote down two guesses for six platforms:
somewhere between 0.0215 and 0.0235, and a sharper one, just above 0.0225 and no higher than 0.0229.

## What we ran

Six platforms plus the shared member, seven members in all. Three setups: matching "yes from everyone", matching
"yes from anyone", and the mixed pair. The score is integrated information Φ (IIT 4.0, computed exactly with
PyPhi): how far a group fails to split into independent parts. It is not a claim that anything is alive or aware.
Predictions were committed before the run, and the control (three platforms scoring 12.0) passed.

## What we found

All six predictions held.

- Matching rules: exactly **42.0**, for both "everyone" and "anyone". The whole group is the strongest part.
- Mixed rules: **0.022720** for the whole group, inside both of our ranges. The ratio to five platforms is 0.4960.
- In the mixed case the six platforms on their own score 30.0, which is 5×6, as predicted.

| platforms | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|
| matching rules | 12.0 | 20.0 | 30.0 | **42.0** |
| mixed rules | 0.192645 | 0.093109 | 0.045804 | **0.022720** |
| mixed: ratio to the one before | | 0.4833 | 0.4919 | 0.4960 |

## What it means

The k(k+1) pattern has now survived two predictions made ahead of time, at five and six platforms. That is still
a pattern in six data points, not a proof. Added after the fact: the gap between each ratio and one half is
0.0167, 0.0081, 0.0040, each about half the one before. That would put the next ratio near 0.498, but it is three
points we looked at after the numbers came in, and seven platforms (eight members) haven't been run. We still
can't say why the ring wiring reads 5.0, 5.0, 6.0.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/triangle_k6/`](../../org_frontier/studies/triangle_k6/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
