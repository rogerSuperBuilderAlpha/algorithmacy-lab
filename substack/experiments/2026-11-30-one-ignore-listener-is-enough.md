# One ignore-listener is enough for a score of zero

*Both predictions held.*

## The question

Last time, mixing an "ignore the shared party" listener with "flip the shared party" listeners still scored 0, not more than 0 as we had predicted. After the run we noticed that the cheapest cut set off the ignore-listener together with its own platform, at no cost. That was only two mixes. Here we test whether one ignore-listener is enough, for every such rule and every place it can sit.

## What we ran

I wrote down, before scoring any new mix, that if that free cut is available whenever an ignore-listener is present, then one such listener should be enough for a score of zero, no matter which ignore-rule it uses and which of the three listener slots it occupies. Then I scored all nine combinations: three ignore-rules, each in each of the three places, with the other two listeners always "flip" (exactly one of two inputs on). Each mix was scored over every possible way of cutting the system. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware. A control with three flip-listeners first reproduced last time's 0.279. One of the nine mixes had already been run last time and came out the same.

## What we found

- All nine mixes scored exactly 0, as predicted.
- In every case the cheapest cut set off the ignore-listener together with its own platform, and nothing else, as predicted.
- Not predicted, only noted: in every case only one way of cutting the system tied at that minimum.

## What it means

In this setup, a single ignore-listener is enough to bring the whole score to zero, at least when the other two listeners are the "exactly one on" rule. We still do not have a derivation of why that cut is free, and we have not tried the other flip-rules as partners.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listener_zero_any_a/`](../../org_frontier/studies/listener_zero_any_a/), with the predictions in `hypotheses.md` and the numbers in `results/`.
