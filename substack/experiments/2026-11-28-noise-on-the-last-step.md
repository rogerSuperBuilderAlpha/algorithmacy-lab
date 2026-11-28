# When the three people sometimes miscopy the go-between, "any yes" loses exactly (1 − p) three times over

*We moved the noise to the last step: the relay is perfect, but each of the three people sometimes copies it wrong. The bond for "any yes" and "all yes" fell by the miscopy chance, once per person. A noisy majority was hardly affected, and part of a majority that does not hold together started to hold.*

## The question

So far the noise has sat in two places: on how the coordinator reads people, and on the go-between that passes the decision on ([the leaky go-between](2026-11-28-a-leaky-go-between.md), [two go-betweens](2026-11-28-two-go-betweens.md)). There is a third place: the last step, where each person copies what the relay told them.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three people. A coordinator reads them (with no mistakes, or with 10% misreading) and applies "any yes", majority, or "all yes". A perfect relay passes the decision on. Each person copies the relay but gets it wrong 5%, 10% or 20% of the time, independently. 18 setups plus six checks with no miscopying, about ten minutes. Predictions were committed first.

## What we found

| rule | coordinator mistakes | no miscopying | 5% | 10% | 20% |
|---|---|---:|---:|---:|---:|
| "any yes" or "all yes" | none | 1.000000 | 0.857375 | 0.729000 | 0.512000 |
| "any yes" or "all yes" | 10% | 0.729000 | 0.625026 | 0.531441 | 0.373248 |
| majority | none | 0 | 0 | 0 | 0 |
| majority | 10% | 0.026981 | 0.026977 | 0.026944 | 0.026566 |

**Seen after the run, not predicted:** for "any yes" and "all yes" with no coordinator mistakes, Φ is exactly one minus the miscopy chance, cubed: 0.95³ = 0.857375, 0.9³ = 0.729, 0.8³ = 0.512. There are three people, each making one copy. That is a pattern across three rates, not a tested rule.

**Predictions that held.** More miscopying lowers Φ, and 10% miscopying lands at 0.729 (we predicted between 0.5 and 0.9). Miscopying cannot make the whole majority hold together: it stays at exactly 0 with no coordinator mistakes. "Any yes" and "all yes" are identical in every setup. With 10% coordinator mistakes, Φ is 0.729 times the no-mistake value at every miscopy rate, the same factor as before. The whole group is never the strongest unit.

**One prediction failed.** We expected a noisy majority to lose between 10% and 40% of its Φ at 20% miscopying. It lost 1.5% (0.026566 against 0.026981). Last-step noise barely touches it, whereas a noisy relay took 20% off at a 20% flip rate.

**Seen after the run: part of a majority holds.** With no coordinator mistakes the majority's whole Φ is 0, with or without miscopying. But with miscopying, the coordinator, the relay and one or two of the people hold together as a smaller group (Φ 0.262857 at 5%, 0.249022 at 10%, 0.221353 at 20%). With a noisy relay and the same setup, no smaller group held. We tested one rule and three rates.

## What it means

In these models, where the noise sits matters. Noise on the last step cuts "any yes" and "all yes" by a factor for each person who copies, and leaves a noisy majority nearly alone. In algorithmacy terms, errors at the edge of the network, where users receive what a platform sends, cost a strong tie one factor per user. This is a result about small models, not about real platforms.

## Limits

One perfect relay, three miscopy rates, two coordinator-mistake rates, independent symmetric errors, three people. We did not run more people, relay and last-step noise together, or different rates for different people.

## The code

- Study: [org_frontier/studies/last_hop_noise/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/last_hop_noise)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/last_hop_noise/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/last_hop_noise/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/last_hop_noise/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
