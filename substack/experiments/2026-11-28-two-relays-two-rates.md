# Two relays with different noise: the cheaper relay costs 1 minus its noise, and the rule held on twelve new cases

*We had a formula for two relays in a row with different flip chances. This time we tested it on rates it had never seen.*

## What this is, and an admission

Earlier we ran this experiment once, saw the results, and spotted the formula afterwards. That earlier version was never published: it had imported code from the three-relay study that later failed its own check (that check turned out to be wrong, not the code; see "Our three-relay run failed its own check"). Because we had already seen those results, we threw out the old run and set up a new one: new rates, predictions written first (commit `b0b8c839`), and sanity checks taken only from stored results of earlier published studies. The old record is in the repo (`PRIOR_RUN.md`) and is not re-scored.

## The setup

A mediator S and three parties, with two relays in a chain between them. Each relay flips what it passes on with its own chance. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware. The formula: Φ with two relays = (1 − the smaller flip chance) × Φ with one relay at the larger flip chance.

## What we found

All sanity checks passed. Four of five predictions held; one failed.

- **The formula held in all 12 new cases**, to within 5 × 10⁻¹⁶. Example, "or" rule with no mediator error: flip chances 0.15 and 0.4 give 0.134148; 0.02 and 0.45 give 0.074114.
- **Order does not matter.** Swapping the two flip chances gives the identical value in all 6 pairs.
- **Failed:** a simpler product rule for the "majority" rule, (1 − first chance) × (1 − second chance) × the no-noise value, was right at (0.15, 0.4) (0.013760) but wrong at (0.02, 0.45): it gives 0.014543 and the run gives 0.018010.
- **Held:** at zero mediator error exactly 4 of 16 states carry value, all with the mediator and parties off; at 10% error all 16 do. (That structure was visible in the earlier run, so this prediction was not blind.)
- **Held:** with one relay at flip chance 0.4 the "or" rule gives 0.157821, and at 0.45 it gives 0.075627, inside the ranges we gave.

After seeing the numbers (not predicted): for the majority rule the one-relay value is not smooth: 0.016188 at flip chance 0.4 but 0.018377 at 0.45. That is why the simple product rule fails there while the main formula still works.

## Limits

Two relays, three parties, two rules, only the whole group measured. We do not know why the formula holds.

## The code

- Study: [org_frontier/studies/unequal_relays_v2/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/unequal_relays_v2)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/unequal_relays_v2/hypotheses.md)
- Earlier run, not re-scored: [PRIOR_RUN.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/unequal_relays_v2/PRIOR_RUN.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/unequal_relays_v2/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
