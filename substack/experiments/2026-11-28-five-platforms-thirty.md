# We predicted 30 for five platforms and got exactly 30

*Last post we noticed a pattern after the fact: 6, 12, 20. This time we wrote the next number down before running anything.*

## The question

When every platform watches the shared member and every other platform, the whole group's score was 6.0 with two
platforms, 12.0 with three and 20.0 with four ([post](2026-11-28-three-platforms-all-listening.md)). That is
2×3, 3×4 and 4×5. But we only spotted it after seeing the numbers, so it hadn't really been tested. If the
pattern is real, five platforms should score 5×6 = 30.

We also guessed that the ring version, where each platform watches only the next one, would stay at 5.0, as it
did for three and four platforms. And that the mixed-rule cases would keep getting weaker.

## What we ran

Five platforms and one shared member, six members in all, which is the biggest system we have computed
exactly. Complete and ring wirings, five rule pairs each, ten setups. The score is integrated information Φ
(IIT 4.0, computed exactly with PyPhi): how far a group fails to split into independent parts. It is not a claim
that anything is alive or aware. The predictions were committed before the run, and the control (four
platforms scoring 20.0) passed.

## What we found

Five of six predictions held.

- Complete wiring, matching rules: exactly **30.0**, for both "everyone must say yes" and "anyone can say yes".
  The whole group is the strongest part.
- Mixed rules: 0.045804 for the whole group, which is below the four-platform 0.093109 as predicted. The
  platforms on their own score 20.0.
- A single "parity" rule at the shared member: 1.0, as predicted (at most 1.0).
- The ring prediction failed. We said 5.0 and it scored **6.0**. The ring gave 5.0 with three platforms, 5.0
  with four and 6.0 with five, and we don't know why.

| platforms | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|
| complete wiring, matching rules | 6.0 | 12.0 | 20.0 | **30.0** |
| ring wiring, matching rules | | 5.0 | 5.0 | 6.0 |
| complete, mixed rules | | 0.192645 | 0.093109 | 0.045804 |

## What it means

The 6, 12, 20 pattern survived a test it could have failed: four data points, and the last one was predicted
ahead of time. That is still only four points, not a proof. Added after the fact: the mixed-rule score roughly
halves with each added platform (ratios 0.483 and 0.492). We'll test that one ahead of time too. The ring, by
contrast, is something we don't yet understand.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/triangle_k5/`](../../org_frontier/studies/triangle_k5/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
