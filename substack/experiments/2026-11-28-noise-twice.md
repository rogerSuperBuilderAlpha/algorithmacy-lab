# Noise on two steps of the same message just multiplies, and a majority keeps almost all of its bond whatever the go-between does

*We let the go-between flip the coordinator's decision, and also let each person flip the go-between's message when they copy it. For "any yes", the two costs multiplied exactly. For a majority, the cost of the last step stayed fixed at one tiny number whatever the go-between did.*

## The question

We had measured two kinds of noise one at a time: a leaky go-between ([the leaky go-between](2026-11-28-a-leaky-go-between.md)) and people who sometimes copy the go-between wrongly ([noise on the last step](2026-11-28-noise-on-the-last-step.md)). The open question was what happens when both are on at once. Does one hide the other, or do they stack?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator reads three people (perfectly, or with 10% misreading) and applies "any yes" or a majority vote. The decision goes through one go-between, which flips it with probability q (10% or 20%). Each of the three people copies the go-between but flips it with probability p (10% or 20%). Twelve cases of five parts each, plus checks that the no-noise and one-noise-at-a-time versions match our earlier numbers. Predictions were committed first, with the numbers written down.

## What we found

| rule | coordinator mistakes | go-between 10%, people 10% | go-between 20%, people 10% | go-between 10%, people 20% | go-between 20%, people 20% |
|---|---|---:|---:|---:|---:|
| "any yes" | none | 0.556371 | 0.395452 | 0.390757 | 0.277738 |
| "any yes" | 10% | 0.405594 | 0.288284 | 0.284862 | 0.202471 |
| majority | 10% | 0.024249 | 0.021555 | 0.023909 | 0.021252 |

**They multiply.** For "any yes", the whole Φ is the go-between-only value times (1 − p)³, where the three is the three people who each make a copy. For example 0.729 × 0.763197 = 0.556371. That held in all eight "any yes" cases to six decimal places, with and without coordinator mistakes. All five predictions held.

**A coincidence we predicted.** "Any yes" with a perfect coordinator, 10% go-between flips and 10% copy flips gives 0.556371. "Any yes" with a coordinator that misreads 10% of the time and a 10% go-between, but no copy flips, also gives 0.556371. Each of those is 0.729 times the 10% go-between value, and 0.729 is 0.9 cubed. In both cases noise at one of the three-person steps costs 0.9 per person.

**The majority hardly cares about the last step.** The majority value with copy noise was 0.998630 times the value without it at 10% copy flips, and 0.984615 times at 20%, at both go-between noise levels. That is the same for 10% and 20% go-between noise. After the run we noticed these are exactly 729/730 and 64/65, which equal 0.9³ ÷ (0.9³ + 0.1³) and 0.8³ ÷ (0.8³ + 0.2³). That is a pattern seen in four cases after the run, not a tested rule.

**The strongest smaller group.** In no case is the whole group the strongest. After the run we also saw that the strongest smaller group has the same value for (20% go-between, 10% people) and (10%, 20%) (1.098770 and 0.863656 for "any yes", 0.179132 for majority), though the whole Φ differs between them. Four numbers, no formula yet.

## What it means

In these small models, noise at different steps of the same message stacks as simple shares, so you can estimate the cost of a chain from the cost of each step on its own. This is about these models, not about real platforms.

## Limits

One go-between, two noise levels at each step, symmetric flips, three people. The "all yes" version was not rerun; it matched "any yes" in every earlier case.

## The code

- Study: [org_frontier/studies/double_noise/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/double_noise)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/double_noise/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/double_noise/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/double_noise/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
