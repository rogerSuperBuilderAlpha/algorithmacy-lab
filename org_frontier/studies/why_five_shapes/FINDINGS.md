# The determining pair set is the complete bipartite graph of two support lists, except in six states

Analysis of the real PyPhi results stored by `state_pattern_shapes` (pin `b78d0e342`), threshold 1e-9. Hypotheses
(`hypotheses.md`, first pushed as commit `2420106b` on `study/why-five-shapes`, together with `run.py` and `score.py`;
none edited afterwards) were fixed before `run.py` produced any number for the 548 classes. Disclosure: the rule was
formed on the 128 no-symmetry classes of `numbering_anatomy` (168 of 168 in-scope states); I knew from
`state_pattern_shapes` and `default_flag` that the 548 classes have 864 in-scope states, five feature-graph types, and
the 78 / 340 / 130 sensitive / always-bind / never-bind split under the usual whole-class default. I had not computed
possible winners, support-minimal strings, U+ or U- on any of the 548. There is no new PyPhi run.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 possible winners equal the support-minimal strings, every in-scope state | **held**: 864 of 864 |
| H2 U+ and U- are disjoint, every in-scope state | **refuted**: 858 of 864 |
| H3 the unique minimal feature set equals the complete bipartite graph between U+ and U- | **refuted**: 858 of 864 |
| H4 every class with an always-true in-scope state binds under all 24 renamings | **held**: 336 of 336 |
| H5 every numbering-sensitive class has a both-sides in-scope state | **held**: 78 of 78 |
| H6 every class with no always-true state and no both-sides state binds under none of the 24 (in-scope definition) | **held**: 134 of 134 |

Analysis wall time 0.88 s. The six H2 failures are exactly the six H3 failures (classes 26760, 26792, 27304, 33151, 33663, 34687; one in-scope state each). In each of those six, the predicted edge set was a proper superset of the true feature graph.

## After the fact (post hoc, `posthoc.py`)

- On the six overlapping states, U+ and U- share parties. Replacing the two lists by the *intersection* of the supports of the possible binding winners and of the possible non-binding winners gives a complete bipartite graph that matches the true feature set in all six. A two-clause rule — use the unions when they are disjoint, the intersections when they overlap — matches 864 of 864. The six states are four stars and two 4-cycles.
- Four of the 134 H6 classes (reps 1, 32767, 32768, 65534) have no in-scope state at all: their only binding state has a single tied cause (no tie to break) with Φ = 4. Under the pre-registered definition, which counts binding only from in-scope states, they bind under none of the 24. Under the usual whole-class default they bind under all 24. That is the whole of the 134 versus 130 gap, and of the 336 versus 340 gap, relative to the known split.

## What it means

For 858 of 864 states, the pairs that matter are every pairing of a party that appears in a cheapest binding option with a party that appears in a cheapest non-binding option. That is why only five shapes showed up in `state_pattern_shapes`: with four parties those complete two-list diagrams are exactly empty, one pair, two pairs sharing a party, a star of three, and a four-cycle. The rule also says which classes can depend on numbering: a class is numbering-sensitive only if some state has both lists non-empty, and a class that has a state that is bound under every numbering is bound under every numbering. The six exceptions show that when the two lists share a party, the intersection of supports, not the union, is the list that should be used; that refinement was not pre-registered.

## Limits

Four parties copying one mediator, analysis of stored tie tables only. The two-clause refinement and the four no-tie binders are post hoc. Three-node and five-party families were not tested.
