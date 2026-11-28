# Three-answer votes with habits: the middle-answer rule shrugs off a sluggish coordinator, "all must agree" does not

*We gave the coordinator and the voters a habit of sticking with their last answer, in votes with three possible answers. The majority-style rule barely noticed. The "everyone must agree" rule lost most of its Φ.*

## The question

In the binary yes/no models, a coordinator that sometimes keeps its last decision never made a majority vote hold together, while voters that sometimes keep their last answer made a noisy majority hold together a bit more ([the slow coordinator](2026-11-23-the-slow-coordinator.md)). Do the same patterns hold when votes have three possible answers ([three-way votes](2026-11-23-three-way-votes.md))?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three voters with answers 0, 1 or 2, and a coordinator who reads them (misreading each at a total of 10%) and announces either the middle answer (the three-way majority) or the lowest answer (the three-way "all must agree"). Voters copy the coordinator. A "sluggish" node keeps its last answer with probability 10%, 25%, 50% or 75%. The sluggishness sits on the coordinator, on the voters, or on everyone. 24 setups plus two checks, about five minutes. Predictions were committed first.

## What we found

**The middle-answer rule is flat under a sluggish coordinator.** Whole-group Φ is 0.022209 at 10%, 25% and 50% sluggishness, identical to six decimals to no sluggishness, then 0.001694 at 75%. The binary majority rule did the same thing (0.026981 up to 50%).

**Sluggish voters help the middle-answer rule a little.** Φ rises with sluggishness, 0.022209 to 0.050352 at 75%. Sluggishness on everyone lowers it, to 0.011283 at 75%. The middle-answer rule never binds the whole group in any of the 12 setups: the strongest unit is the coordinator alone or one voter.

**"All must agree" keeps its whole-group bond when only the voters are sluggish, up to a point.** Φ is 2.891057, 2.187000 and 1.230552 at 10%, 25% and 50%, and the whole group is still the strongest unit. At 75% a single voter takes over (0.833333 against 0.408985).

**A sluggish coordinator hurts "all must agree" much more.** Φ drops from 3.133882 to 0.525813 at 10% sluggishness, and the whole group is no longer the strongest unit at any level.

**Two predictions failed.** We expected the coordinator case at 10% to land at 30–60% of the starting Φ (it is 16.8%), and we expected voter sluggishness at 10% to leave Φ unchanged, as it did in the binary version (it falls to 2.891057 here).

One number we saw but cannot explain: with sluggish voters at 25%, Φ is 2.187000, exactly 3 × 0.729000. That was not a prediction.

## What it means

Adding a third answer did not change which rule survives habits: a middle-answer rule is already not a group-binding rule, so habits hardly move it, while "all must agree" depends on the coordinator updating every step. In algorithmacy terms, a platform that sometimes sits on its last decision matters most when the group's rule needs everyone.

## Limits

One noise level (10%), uniform misreading, three voters, three answers, two rules. We did not run no-noise versions or four-answer versions.

## The code

- Study: [org_frontier/studies/ternary_lazy/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/ternary_lazy)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/ternary_lazy/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/ternary_lazy/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/ternary_lazy/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
