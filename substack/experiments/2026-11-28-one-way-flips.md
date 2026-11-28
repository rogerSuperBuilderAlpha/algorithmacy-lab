# A go-between that only flips one way: "any yes" and "all yes" stop being twins, and a noisy majority loses nothing

*We let the relay between the coordinator and three people make only one kind of mistake: only turning a "no" into a "yes", or only a "yes" into a "no". "Any yes" and "all yes", identical in every earlier test, came apart. A noisy majority vote was not hurt at all.*

## The question

In [the leaky go-between](2026-11-28-a-leaky-go-between.md) the relay flipped the coordinator's decision equally often in both directions, and "any yes" and "all yes" always had the same bond strength. Real go-betweens often err one way. What if the relay can only turn a "yes" into a "no", or only a "no" into a "yes"?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three people. A coordinator reads them (with no mistakes, or with 10% misreading) and applies "any yes", majority, or "all yes". One relay passes the decision on to the three people. In one version it turns a "yes" into a "no" 20% of the time and never the reverse. In the other it turns a "no" into a "yes" 20% of the time and never the reverse. 12 setups plus 12 checks, about ten minutes. Predictions were committed first.

## What we found

| rule | coordinator mistakes | symmetric 10% flips | only yes → no (20%) | only no → yes (20%) |
|---|---|---:|---:|---:|
| "any yes" | none | 0.763197 | 0.736966 | 0.800000 |
| "all yes" | none | 0.763197 | 0.800000 | 0.736966 |
| "any yes" | 10% | 0.556371 | 0.537248 | 0.583200 |
| "all yes" | 10% | 0.556371 | 0.583200 | 0.537248 |
| majority | 10% | 0.024283 | 0.026981 | 0.026981 |
| majority | none | 0 | 0 | 0 |

**"Any yes" and "all yes" are mirror images.** Each one's value with one kind of mistake equals the other's with the opposite kind, as predicted, in every row. And the two directions differ: for "any yes", 0.736966 against 0.800000.

**A one-way relay can cost less than a two-way one.** We predicted both one-way values would land between the symmetric 10% value (0.763197) and the symmetric 20% value (0.542458). One did (0.736966). The other, 0.800000, is above the 10% value, so that prediction was wrong.

**A noisy majority loses nothing.** We predicted about 0.90 of the no-flip value. It stays at 0.026981, the same as with a perfect relay, to machine precision, in both directions. That prediction was wrong too.

**Seen after the run, not predicted.** For "any yes" with only no-to-yes mistakes, the value is exactly 1 − 0.2 = 0.8. With coordinator mistakes every one-way value is 0.729 times the no-mistake value, the same factor as in earlier tests. We tested one flip rate, so these are patterns, not tested rules.

**Predictions that held.** A relay still can't rescue a majority when the coordinator makes no mistakes (0 in both directions), and the whole group is never the strongest unit. The strongest is the coordinator, the relay and one person.

## What it means

In these models, which way a go-between errs matters for the bond in "any yes" and "all yes", and it does not matter at all for a noisy majority. In algorithmacy terms, a channel biased toward one answer weakens a tie differently depending on whether the tie needs one yes or all of them. This is a result about small models, not about real platforms.

## Limits

One relay, one flip rate (20%), two directions, two coordinator-mistake rates, three people. We did not run other rates, errors in both directions at different rates, or two one-way relays.

## The code

- Study: [org_frontier/studies/asymmetric_relay/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/asymmetric_relay)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/asymmetric_relay/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/asymmetric_relay/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/asymmetric_relay/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
