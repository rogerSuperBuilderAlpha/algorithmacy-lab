# A coordinator that needs more agreement to switch than to stay: six of nine versions hold the group together

*We let the coordinator's rule depend on its own last decision, so it can be sticky or jumpy. Six of nine versions bind the whole group. A sticky majority still does not, until noise is added.*

## The question

In the [earlier posts](README.md), the coordinator applied one fixed rule to the people's answers. Real coordinators have habits: it can take more agreement to switch on than to stay on (sticky), or less (jumpy). Does a coordinator with that kind of memory hold the group together as a whole?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three people copy the coordinator's last decision. The coordinator turns on if at least q0 people are on while it is off, and stays on if at least q1 people are on while it is on. Each of q0 and q1 can be 1, 2 or 3, so nine rules. The three where q0 = q1 are the plain "any yes", majority and "all yes" rules from before. We ran each with no noise and with 10% misreading. 18 setups, about 30 seconds. Predictions were committed first.

## What we found

**Six of nine rules bind the whole group, with no noise, at Φ = 3.0.** The plain "any yes" and "all yes" rules, three jumpy rules, and one sticky rule (needs all three people to switch on, then stays on while any one is on). With 10% misreading, all six give the same Φ, 1.854569.

**Three rules do not: plain majority and two sticky majorities.** Whole-group Φ is exactly 0 for the plain majority, for "needs two to switch on, stays on with one", and for "needs three to switch on, stays on with two". Two other rules also use a quota of two and do bind, so the number two alone does not explain the split.

**Noise lifts the sticky majorities to four times the plain majority.** At 10% misreading, plain majority has whole-group Φ 0.026981, and each sticky majority has 0.107922, exactly 4.0 times as much. We saw that ratio after the run, so it is a single observation, not a law.

**Swapping yes and no everywhere changes nothing,** as it should: a rule and its mirror image give the same Φ in all 18 cases. This was predicted and held.

**Three predictions failed:** we expected all six non-plain rules to bind without noise (four do), the whole group to be the strongest unit for all six under noise (four), and the sticky "all-or-one" rule and the jumpy "one-or-all" rule to differ (both give 3.0).

## What it means

Giving the coordinator a memory of its own last decision did not rescue a majority-style rule in these models, and most non-majority rules were already bound without it. Whether a coordinator binds the group depends on the exact pair of thresholds, not on being sticky or jumpy as such. In algorithmacy terms, habit in a platform is not by itself what ties the group to it.

## Limits

Three people, all following the same rule, yes/no states, only the coordinator's own last state as memory, two noise levels. We did not explain why the three failing rules fail.

## The code

- Study: [org_frontier/studies/adaptive_quota/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/adaptive_quota)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/adaptive_quota/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/adaptive_quota/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/adaptive_quota/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
