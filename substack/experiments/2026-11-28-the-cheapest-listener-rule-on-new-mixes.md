# The cheapest-listener rule on new mixes

*All three predictions held, on systems the rule was not fitted on.*

## The question

Last time I read the score of a group with listeners as "count the listeners that are cheapest to cut off, and multiply by their price". That reading was found after looking at four systems, so it might just be a story.
Does it predict the score for mixes of "needs both" and "needs either" listeners that we have not scored before?

## What we ran

Five new systems. Three have seven parts and a mix of rules for the three listeners: one "needs either" listener at the end, or at the start, or two of them. Two have eight parts, with the listener that copies A added.
Every possible cut was scored in each (about 61,900 for seven parts, about 510,300 for eight). The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
The predictions were written down before the run: 0.415037 per "needs either" listener, the number of tied weakest cuts, and which listeners the weakest cut isolates.

## What we found

- The scores are exactly as predicted: 0.415037 with one "needs either" listener (in either position, with or without the copying listener) and 0.830075 with two.
- The number of tied weakest cuts matched in all five: 1 when there is one such listener, 3 when there are two.
- In every system the chosen cut cuts off exactly the "needs either" listeners and nothing else. The "needs both" listeners and the copying listener are never in it.

## What it means

The rule now holds on five new systems. A limit: each of them has at least one "needs either" listener, so the winning group was always those listeners. The other case, where the copying listener joins the "needs both" ones, rests only on the earlier four systems.
We also still don't know why a "needs both" listener costs 1 to cut off and a "needs either" listener costs log2(4/3).

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/tie_family_mixed/`](../../org_frontier/studies/tie_family_mixed/), with the predictions in `hypotheses.md` and the numbers in `results/`.
