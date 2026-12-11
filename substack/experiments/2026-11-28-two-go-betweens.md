# A second unreliable go-between takes one more share of what is left, and it is not the same as one worse go-between

*We put two relays in a row between the coordinator and three people, each flipping the decision 10% or 20% of the time. The bond shrank by exactly the flip rate compared with one relay. And two relays were not the same as one relay that flips as often as the pair does.*

## The question

Last time we put one go-between between a coordinator and three people and let it flip the coordinator's decision a few percent of the time ([the leaky go-between](2026-11-28-a-leaky-go-between.md)). The bond shrank smoothly with the flip rate. We left one question open: what if there are two go-betweens in a row?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three people. A coordinator reads them (with no mistakes, or with 10% misreading) and applies "any yes" or a majority vote. The decision goes through relay 1, then relay 2, and the three people copy relay 2. Each relay flips what it passes on with probability 10% or 20%. That is six cases of six parts each, plus checks. We also ran one relay at the flip rate you would get from the pair (two flips cancel, so the pair gives a wrong message 18% or 32% of the time). Predictions were committed first. The full run took about 35 minutes.

## What we found

| rule | coordinator mistakes | flips per relay | one relay | two relays |
|---|---|---:|---:|---:|
| "any yes" | none | 10% | 0.763197 | 0.686877 |
| "any yes" | none | 20% | 0.542458 | 0.433966 |
| "any yes" | 10% | 10% | 0.556371 | 0.500734 |
| "any yes" | 10% | 20% | 0.395452 | 0.316361 |
| majority | 10% | 10% | 0.024283 | 0.021854 |
| majority | 10% | 20% | 0.021584 | 0.017268 |

**The second relay takes exactly the flip rate off again.** In every row, two relays give 0.9 times the one-relay value at 10% and 0.8 times at 20%. That is the same rule the noisy majority followed with one relay, now applied twice (0.81 and 0.64 of the no-flip value, 0.026981). We saw this after the run, so it is a pattern in six rows, not a tested rule.

**Two relays are not one worse relay.** We predicted two relays would behave like one relay flipping 18% (or 32%) of the time. That was wrong for "any yes": two relays at 10% give 0.686877, one relay at 18% gives 0.585231, so the pair is 17% higher. At 20% the pair is 44% higher (0.433966 against 0.301653). For the majority, the two were close at 10% (1% apart) and 6% apart at 20%. How the noise is spread over the chain matters, not only how often a message ends up wrong.

**Other predictions.** Two relays are worse than one in all six rows, as predicted. "Any yes" at 10% flips with no coordinator mistakes landed at 0.686877, inside the predicted 0.5 to 0.7. The majority ratio was inside the predicted 0.78 to 0.84. Our test that the majority ratio is exactly 0.81 failed as written by about one part in 100,000, because we compared with a rounded number (0.026981). Against the unrounded value, it is 0.81 and 0.64 to twelve decimal places. We predicted one strongest group in every case, the coordinator, both relays and one person. That held in three of six rows. In the other three, all "any yes" rows, three larger groups, each with two of the people, tie with it. The whole group is never the strongest.

## What it means

In these models each unreliable go-between wears the bond down by a fixed share, and the shares stack. A chain of leaky channels between a platform and its users loses more than one channel with the same overall error rate would, because the errors do not simply add. This is a result about these small models, not about real platforms.

## Limits

Two relays, two flip rates, symmetric flips, three people, "any yes" and majority. We did not run three relays, different rates on each relay, one-way flips, or a separate relay per person.

## The code

- Study: [org_frontier/studies/two_relays/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/two_relays)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/two_relays/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/two_relays/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/two_relays/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
