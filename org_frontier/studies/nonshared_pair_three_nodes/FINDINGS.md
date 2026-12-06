# The leftover-pair reading of overlapping lists holds on a fresh three-node sample

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per network. Hypotheses (`hypotheses.md`,
commit `aeb77b66` on `study/nonshared-pair-three-nodes`, with `run.py` and `score.py`) were fixed before the run.
`run.py` was not edited afterwards. I knew the 47-case exclusive-party pattern and the one intersection repair from
`two_clause_three_nodes` (seeds 6101 and 6102). I had not generated seed 6103 or computed any support or feature
set on it.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 possible winners equal the support-minimal strings, every in-scope state | **held**: 416 of 416 |
| H2 the three-clause predicted feature set equals the unique minimal feature set | **held**: 416 of 416 |
| H3 every in-scope feature set is empty, a single pair, or two pairs sharing a node | **held**: 416 of 416 |
| H4 every numbering-sensitive network has a both-sides in-scope state | **held**: 118 of 118 |
| H5 every network with an always-true in-scope state binds under all 6 renamings | **held**: 181 of 181 |
| H6 every network with no always-true state and no both-sides state binds under none of the 6 | **held**: 701 of 701 |

Analysis plus PyPhi wall time 47.79 s (2 workers). 0 of 1,000 networks had effect-side ties. Graph types among the 416 in-scope states: 266 empty, 82 single pair, 68 two pairs sharing a node.

## After the fact (post hoc, `posthoc.py`)

Clause use on the 416 states: 384 disjoint-union, 31 exclusive-pair, 1 intersection. All 31 exclusive-pair states have two two-party union lists that share one party, and the true feature is the leftover pair. The one intersection state is network 380, state 3: the binding union is all three parties and the non-binding union is two of them; the intersection shrinks the binding list to one party, and the two-list diagram then matches (the same shape as A-693 in `two_clause_three_nodes`).

## What it means

The leftover-pair clause, written down from the 47 misses of the earlier two-clause test, holds on a fresh sample, and the intersection clause is still needed for the rarer "one list is everyone" overlap. Together with the disjoint-union clause, the three-clause rule recovered the comparisons that matter in every in-scope state of this sample. Five-party count profiles were not tested.

## Limits

Random deterministic three-node networks, six renamings, one new seed. Binding is counted only from in-scope states, as pre-registered. Five-party families were not tested.
