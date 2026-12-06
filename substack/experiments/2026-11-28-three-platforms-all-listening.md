# Three platforms listening to each other: 6, 12, 20

*Our last post found that two platforms that read each other, plus one shared member, score 6.0. We asked what happens with three or four platforms.*

## The question

Last time, two platforms that watch each other and share one member formed a tight three-member core. Its score
was 6.0 whenever the two platforms followed the same rule, "act only if everyone says yes" or "act if anyone
says yes" ([post](2026-11-28-the-core-by-itself.md)). We wrote down six predictions before running anything:
does the same thing happen when three or four platforms all watch each other, and does it matter whether every
platform watches every other one or each watches only the next in a ring?

The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It measures how far a group fails
to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

One shared member and three or four platforms. In the "complete" wiring every platform reads the shared member
and every other platform. In the "ring" wiring each platform reads the shared member and only the next
platform. Six rule pairs for each, 24 setups, about two minutes of computing. Before the full run we ran a quick
check of two setups. As a control, the two-platform version reproduced last post's numbers exactly.

## What we found

All six predictions held.

- With matching rules, the complete wiring scores 12.0 with three platforms and 20.0 with four. With two it
  was 6.0. The whole group is the strongest part in each case.
- The ring scores 5.0 with three platforms and 5.0 with four. It doesn't grow.
- "Act if anyone says yes" and "act only if everyone says yes" gave identical scores, 12.0 and 20.0.
- Mixed rules are much weaker. At three platforms the whole group scores 0.192645, though the platforms alone
  score 6.0. At four platforms, the same mixed rules score 0.093109.

| wiring | platforms | matching rules | mixed rules (and/or) |
|---|---:|---:|---:|
| complete | 3 | 12.0 | 0.192645 |
| complete | 4 | 20.0 | 0.093109 |
| ring | 3 | 5.0 | 0.192645 |
| ring | 4 | 5.0 | 0.093109 |

## What it means

When every platform watches every other, the group binds much more tightly as it grows. Added after the fact,
not a prediction: 6, 12 and 20 are 2×3, 3×4 and 4×5. We only have three points, so we haven't tested it as a
law. Watching only the next platform in a ring gives a flat 5.0.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/platform_triangle/`](../../org_frontier/studies/platform_triangle/), with the predictions
in `hypotheses.md` and every number in `results/results.json`.
