# Effect-side ties: absent under ordinary noise, present in every state once one node is a fair coin

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), tie-aware choices (every cause x effect tie choice scored), threshold 1e-9.
Hypotheses (`hypotheses.md`, first pushed as commit `2ac85809` on `study/effect-side-ties`) were fixed before the run;
`run.py` was pushed in the same commit and not edited afterwards. Disclosure: a timing pilot on network 0 at e = 0.1
printed its first state (1 cause state, 1 effect state, Φ 0).

## Setup

200 random 3-node networks (seed 2815): each node's rule is a random truth table over all three nodes' states;
each node then outputs the rule value with probability 1 - e. Noise levels e = 0, 0.1, 0.25 on the same 200 rule sets.
All reachable states (1,048 at e = 0; 1,600 at each noisy level, since noise makes every state reachable).

## Results

| Level | states | cause-tied | effect-tied | networks with a cause tie | networks with an effect tie |
|---|---:|---:|---:|---:|---:|
| e = 0 | 1,048 | 412 (39.3%) | 0 | 198 | 0 |
| e = 0.1 | 1,600 | 807 (50.4%) | 0 | 198 | 0 |
| e = 0.25 | 1,600 | 920 (57.5%) | 0 | 198 | 0 |

| Prediction | Result |
|---|---|
| H1 no effect ties at e = 0 | **held**: 0 of 1,048 |
| H2 share of networks with an effect tie at e = 0.1 in [2%, 30%] | **refuted**: 0% (0 of 200) |
| H3 same at e = 0.25 | **refuted**: 0% (0 of 200) |
| H4 cause-tied share at e = 0 in [30%, 70%], then strictly falling with noise | **refuted**: the range held (39.3%) but the share rises (50.4%, 57.5%) |
| H5 cause-tied share exceeds effect-tied share at both noisy levels | **held**: 50.4% and 57.5% against 0% |
| H6 at least 20% of effect-tied states have a Φ spread (if at least 10 exist) | **untestable**: 0 effect-tied states |

Note that the populations of states differ between levels (the reachable states change), so the rise in the
cause-tied share compares different state sets.

## After the fact (post hoc, not pre-registered): one fair coin

Same 200 rule tables with node 0 replaced by a fair coin (p = 0.5, no inputs), nodes 1 and 2 keeping their rules at
e = 0 and e = 0.1 (`posthoc_coin.py`). Every reachable state has an effect-side tie: 1,454 of 1,454 at e = 0 and 1,600
of 1,600 at e = 0.1, always exactly 2 tied effect states. The Φ of the tied choices never differs: 0 of 3,054 states have
a spread above 1e-9. I chose this construction after seeing zero effect ties, reasoning that a coin gives its two
outcomes equal probability.
