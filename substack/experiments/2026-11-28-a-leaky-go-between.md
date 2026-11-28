# A go-between that sometimes flips the message cuts the group's Φ by exactly the flip rate

*We put a relay between the coordinator and three people and let it flip the coordinator's decision a few percent of the time. The bond between them shrank by exactly the flip rate, for a noisy majority vote, and by a larger factor, for "any yes" and "all yes".*

## The question

Earlier we found that one go-between, a relay that copies the coordinator's decision perfectly, cuts "any yes" and "all yes" from Φ = 3.0 to 1.0, and leaves a noisy majority vote where it was ([the relay](2026-11-23-the-relay.md)). What if the relay is unreliable?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three people. A coordinator reads them (with no mistakes, or with 10% misreading) and applies "any yes", majority, or "all yes". One relay copies the coordinator's decision but flips it with probability 5%, 10% or 20%. The three people copy the relay. 24 setups plus six checks with a perfect relay, about eight minutes. Predictions were committed first.

## What we found

| rule | coordinator mistakes | perfect relay | 5% flips | 10% | 20% |
|---|---|---:|---:|---:|---:|
| "any yes" or "all yes" | none | 1.000000 | 0.879699 | 0.763197 | 0.542458 |
| "any yes" or "all yes" | 10% | 0.729000 | 0.641301 | 0.556371 | 0.395452 |
| majority | none | 0 | 0 | 0 | 0 |
| majority | 10% | 0.026981 | 0.025632 | 0.024283 | 0.021584 |

**A flipping relay does not rescue a majority.** Without coordinator mistakes, the majority vote stays at exactly 0 at every flip rate. The noise that makes a majority hold together has to be on the coordinator's reading, not on the relay.

**With coordinator mistakes, the majority loses exactly the flip rate.** 0.026981 times 0.95, 0.90 and 0.80 gives 0.025632, 0.024283 and 0.021584. We saw this after the run, so it is a pattern in three data points, not a tested rule.

**The two kinds of noise multiply for "any yes" and "all yes".** With 10% coordinator mistakes, Φ is 0.729000 times the no-mistake value at each flip rate, the same 0.9 × 0.9 × 0.9 factor as with a perfect relay. This was also seen after the run.

**"Any yes" and "all yes" are identical** in all 24 setups, as they were before. The strongest unit is the coordinator, the relay and one person, never the whole group.

**Two predictions failed.** We expected noisy majority at 20% flips to stay within 20% of 0.026981; it is 0.021584, just below the lower bound we set (0.0216). And we expected "any yes" with coordinator mistakes and a 10% flipping relay to land below the simple product of the two effects. It lands on the product.

## What it means

In these models, an unreliable go-between wears down the bond smoothly and predictably, but it does not create bonds that were missing. Only noise on how the coordinator reads people can do that. In algorithmacy terms, a leaky channel between a platform and its users weakens an existing tie. It does not build a new one.

## Limits

One relay, three flip rates, two coordinator-mistake rates, symmetric flips, three people. We did not run two relays, one-way flips, or a separate relay per person.

## The code

- Study: [org_frontier/studies/noisy_relay/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_relay)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_relay/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_relay/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_relay/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
