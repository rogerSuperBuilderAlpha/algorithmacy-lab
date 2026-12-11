# Widen the sample and the link appears: more bound-together setups have more ways to settle

*An earlier test found no link between how tightly a small setup is bound together and how many steady patterns it can fall into. That test looked at a narrow slice. On all 4,096 three-person setups, the link is there.*

## The question

Three people pass yes/no signals in rounds: a worker, a go-between, and a client. Each round, each
person's next signal depends on the others. Eventually the setup settles into a steady pattern, and
some setups have several possible patterns depending on where they start.

The lab measures how tightly a setup is bound together (integrated information, Φ, computed exactly).
An earlier experiment asked whether more tightly bound setups have more steady patterns. It looked
only at setups where the worker and the client never hear each other directly, only through the
go-between: 256 setups. It found no clear link.

We asked whether that answer holds when the worker and the client can also hear each other.

## What we ran

All 4,096 three-person setups where each person listens to the other two. We used exactly the same
measures, pass marks, and statistics as the earlier test, and published our predictions before
running. We predicted the earlier "no link" would hold again.

As a check, we pulled the earlier 256 setups out of the larger set and confirmed we got exactly the
earlier numbers.

## What we found

**Our prediction was wrong. The link is there.**

| | earlier slice (256 setups) | all setups (4,096) |
|---|---:|---:|
| setups that are bound together at all | 24 | 2,288 |
| link between binding and how evenly starts spread across patterns | 0.10 | 0.35 |
| link between binding and number of patterns | 0.13 | 0.38 |

The pass mark was 0.20 on a scale where 0 means no link and 1 means a perfect ranking. Both links pass
easily on the full set, and shuffling the data 2,000 times never produced a link that strong.

The bound-together setups average 1.80 steady patterns against 1.32 for the rest. That gap of 0.48
just misses the half-pattern bar we set, so that one prediction failed.

## Why it matters

The earlier "no link" was a feature of the narrow slice, where almost nothing was bound together.
Across the full range of small setups, more tightly bound setups do tend to have more possible
outcomes, which makes where you start matter more. A separate experiment today found that it does
not matter whether the go-between itself is part of the bound core; what matters is whether the setup
is bound at all.

## Limits

Small yes/no models on a computer, not real organizations. Three people only. A link of 0.35 is
moderate, not tight.

*Study: [`org_frontier/studies/ergodic_richness_full_family/`](../../org_frontier/studies/ergodic_richness_full_family/). Every number above comes from `results/analyze_output.txt` in that folder.*
