# When the listeners are off

*One prediction held and two failed. The failures are the result.*

## The question

Last time, a listener that fires when exactly one of its two inputs is on could not even be built in the all-on state: that combination cannot happen. The same was true of seven other rules. We had a price rule that worked for every rule the all-on state allows. The natural next question is whether that price still holds in a state those leftover rules can actually reach: platforms and the shared party on, listeners off.

## What we ran

I wrote down, from the wiring and before building anything, that this listeners-off state can happen exactly when the listener's rule gives "off" if both its inputs are on. That is the other 8 of the 16 two-input rules. I also predicted that the old price rule would still give the whole score, and that the cheapest cut would still set off the three listeners and nothing else. Then I scored the seven usable non-trivial rules, three copies of each, over every possible way of cutting the system. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.

## What we found

- The listeners-off state can happen for exactly the 8 rules that say "off" for two "on" inputs, and for none of the other 8, as predicted.
- The price rule failed in every case. We predicted scores of 3.0 or 1.245. The actual scores were 0 for three rules, and 0.279328 for the other four — about a tenth of what we predicted, or less.
- The cheapest cut never set off the listeners. For the three rules that scored 0, it set off the shared party. For the four that scored 0.279328, it set off the three platforms and left the listeners with the shared party.
- Noticed afterwards, not predicted: the two groups split on a single cell of the rule, whether the listener would be on if its platform were on and the shared party were off. The 0.279328 figure is exactly three times log2(16/15). We have no derivation for either observation yet.

## What it means

These leftover rules can be hosted, just not in the all-on state. But the price we found there is not a general fact about listener rules. In this state the cheap cuts go after the platforms or the shared party, not the listeners, and the scores collapse. Why that happens — and why a single cell of the rule sorts the two outcomes — is the next question.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listener_zero_sweep/`](../../org_frontier/studies/listener_zero_sweep/), with the predictions in `hypotheses.md` and the numbers in `results/`.
