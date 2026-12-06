# The two-clause pair-set rule does not fully carry over to three-node networks

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per network. Hypotheses (`hypotheses.md`,
commit `f8e466ba` on `study/two-clause-three-nodes`, with `run.py` and `score.py`) were fixed before the run that
wrote these results. Disclosure: the first attempt crashed in the overlap clause (`set.intersection` does not
accept a `frozenset`); `run.py` was patched in `84abc1fd` (that bug only; the registered rule was unchanged) and
the scored run used the patched runner. I knew the pair-or-position finding and the 110 numbering-sensitive
networks of `three_node_state_patterns` on this same family, and the post-hoc two-clause repair of `why_five_shapes`.
I had not computed supports or feature graphs from three-node tied cause states.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 possible winners equal the support-minimal strings, every in-scope state | **held**: 502 of 502 |
| H2 U+_union and U-_union are disjoint, every in-scope state | **refuted**: 454 of 502 |
| H3 the two-clause predicted feature set equals the unique minimal feature set | **refuted**: 455 of 502 |
| H4 every in-scope feature set is empty, a single pair, or two pairs sharing a node | **held**: 502 of 502 |
| H5 every numbering-sensitive network has a both-sides in-scope state | **held**: 170 of 170 |
| H6 every network with an always-true in-scope state binds under all 6 renamings | **held**: 190 of 190 |
| H7 every network with no always-true state and no both-sides state binds under none of the 6 | **held**: 698 of 698 |

Analysis plus PyPhi wall time 48.02 s (2 workers). 0 of 1,058 networks had effect-side ties. In-scope states: 72 from the 58 A networks, 430 from the 1,000 B networks. Graph types among the 502: 301 empty, 116 single pair, 85 two pairs sharing a node.

The 48 H2 failures are the overlapping-support states. Of those, the two-clause repair matches the true feature set in 1 (A-693, state 1) and misses in 47. The 454 disjoint states all match, which is why H3 is 455 of 502.

## After the fact (post hoc, `posthoc.py`)

In all 47 misses, each union list has two parties and the two lists share one party. The true feature set is the single pair of the two unshared parties. The intersection clause does not change the lists, because each side has only one support-minimal string, so the "intersection of supports" is that string's support, which is already the union. The predicted set is then the three edges of a triangle; the true set is one edge.

The one overlap that the two-clause rule does catch (A-693, state 1) is different: the binding union is all three parties and the non-binding union is two of them; the intersection shrinks the binding list to one party, and the two-list diagram then matches.

A numbering-sensitive count of 170 (58 of 58 in A, 112 of 1,000 in B) is larger than the 110 reported in `three_node_state_patterns` (58 + 52) because the earlier study used the whole-network default, including states with a single tied cause, and this study counts binding only from in-scope states, as pre-registered. Out-of-scope states were not stored, so the usual default is not recomputed here. All 664 networks with no in-scope state have binds = 0 under the in-scope definition.

## What it means

The cheapest-choice and class-level readings, and the short list of three-node shapes, carry over. The two-list rule that was repaired after the fact on four-party lockstep networks does not fully carry over: when the two lists share a party on these three-node networks, the pair that matters is usually the two unshared parties, and the intersection clause almost never helps. That refinement was not pre-registered and has not been tested on a new family.

## Limits

Random deterministic three-node networks, six renamings. The 47-case pattern and the one successful overlap are post hoc. Five-party count profiles were not tested. `run.py` was edited after the hypotheses commit, as disclosed above.
