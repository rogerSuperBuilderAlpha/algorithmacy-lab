# Seed 71's odd pattern is not explained by how its parts are linked in pairs

*Algorithmacy lab, experiment notes — December 13, 2026*

Last time we found that seed 71's unusual link between touchiness and resting points comes from where its systems with no resting point sit: at high touchiness
seed 71 has more of them than the other seeds. This time we asked whether the way the parts are linked in pairs explains that. We looked at pairs where each part
pushes the other the same way (both positive or both negative), pairs where they push in opposite directions, and counts of positive, negative and
context-dependent links. We left out how sensitive each part is, because another study is looking at that. We wrote down the checks and rules first and reused existing scores only.

## What we found

- **The gap is there.** Among systems with touchiness at least 6.25, the share with no resting point is 0.397 in seed 71 and 0.313 in the other seeds, a gap of +0.084 (range +0.025 to +0.143).
- **Seed 71's systems do differ in their links.** They have more opposite-direction pairs (+0.126, range +0.062 to +0.195), more positive and negative links, and fewer context-dependent links.
- **But that does not explain the gap.** If we re-weight seed 71 so its mix of these features matches the other seeds, at most about a fifth of the gap goes away (opposite-direction pairs, +0.18).
  Doing it the other way round, re-weighting the other seeds toward seed 71, gives the same picture (+0.14). Same-direction pairs and link counts explain nothing, and some go the wrong way.
- **Comparing like with like, the gap remains.** Among systems with no opposite-direction pair, seed 71 still has a higher share with no resting point (0.340 vs 0.287), and the same holds with one such pair (0.470 vs 0.364).

## Why it matters

Seed 71 differs in its pair structure, but that difference is not what puts its no-resting-point systems at high touchiness. Six of eight checks came out as predicted.
Next we look at loops through three parts and at the attractor structure of these systems.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_seed71_pair_types/`](../../org_frontier/studies/ergodic_n4_seed71_pair_types/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
