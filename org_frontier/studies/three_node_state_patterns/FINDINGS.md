# Network 582's five of six is a union of two per-state patterns: 116 of 116 per-state patterns are simple

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per network. Hypotheses (`hypotheses.md`, commit `22becf17` on `study/three-node-state-patterns`, with `run.py` and `score.py`; unedited afterwards)
were fixed before the run. Disclosure: I knew the global pattern class and count of the 58 networks of (A) (seed 6101) and that 582 binds under every renaming but the identity; I had looked at no per-state pattern and had not run seed 6102.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 at least 95% of non-constant per-state patterns are pair or position | **held**: 116 of 116 (100%) |
| H2 every per-state pattern of 582 is constant, pair or position, and at least two states are non-constant | **held**: two non-constant states, a pair and a position class |
| H3 every network with global pattern "other" has at least two non-constant states | **held**: 2 of 2 (networks 582 and B-540) |
| H4 every network with exactly one non-constant state fits a pair or position pattern globally | **held**: 104 of 104 |
| H5 sensitive networks in (B) between 25 and 70 | **held**: 52 |
| H6 no effect-side ties | **held**: 0 of 2,058 networks |

## After the fact (post hoc, `posthoc.py`)

Six networks have two non-constant states: 582 (verdict 5 of 6: "node 1 before node 0" ∪ "node 2 not at position 2"), B-540 (5 of 6: "node 0 before node 2" ∪ "node 1 not at position 2") and four networks with verdict 4 of 6
(196, 693, 816, 951) whose union still fits a single class. So a union of a pair class (3) and a not-position class (4) overlapping in 2 gives 5, which is the only way the global classes of `odd_counts_three_nodes` are exceeded here.

## Limits

Random deterministic 3-node networks, six renamings. This describes the pattern structure; it does not predict which states or networks are sensitive.
