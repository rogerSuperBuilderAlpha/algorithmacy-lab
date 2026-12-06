# The intersection clause fires exactly when one union list names all three parties

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per network. Hypotheses (`hypotheses.md`,
commit `86f57ca6` on `study/when-intersection-fires`, with `run.py` and `score.py`) were fixed before the run.
`run.py` was not edited afterwards. I knew the two earlier intersection cases (A-693 state 1; seed-6103 network 380,
state 3), both of which had one union equal to all three parties. I had not generated seed 6104.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 possible winners equal the support-minimal strings, every in-scope state | **held**: 423 of 423 |
| H2 the three-clause predicted feature set equals the unique minimal feature set | **held**: 423 of 423 |
| H3 every in-scope feature set is empty, a single pair, or two pairs sharing a node | **held**: 423 of 423 |
| H4 the intersection clause is used iff the state is an all-three overlap | **held**: 423 of 423 |
| H5 every overlapping state is an exclusive-pair overlap or an all-three overlap | **held**: 33 of 33 |

Analysis plus PyPhi wall time 62.94 s (2 workers). 0 of 1,000 networks had effect-side ties. Graph types among the 423 in-scope states: 290 empty, 67 single pair, 66 two pairs sharing a node.

## After the fact (post hoc, `posthoc.py`)

Clause use: 390 disjoint-union, 31 exclusive-pair, 2 intersection. The two intersection states are network 66, state 4 and network 465, state 1. In both, the non-binding union is all three parties and the binding union is {0, 1}; the intersection shrinks the non-binding list to {2}, and the two-list diagram then matches. That is the same "one list names everyone" shape as the two earlier cases, with the full list on the non-binding side.

## What it means

On these three-node samples, the intersection clause is not a catch-all for every overlap. It is used exactly when one of the two union lists names all three parties. Every other overlap in this sample was the leftover-pair shape. Five-party count profiles were not tested.

## Limits

Random deterministic three-node networks, six renamings, one new seed. Five-party families were not tested.
