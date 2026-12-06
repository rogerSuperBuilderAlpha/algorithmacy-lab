# Odd binding counts at 3 nodes come from the order of two nodes: 29 of 29

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per network and the one-run model of `numbering.py`. Hypotheses (`hypotheses.md`, commit `d612da5c` on
`study/odd-counts-three-nodes`, with `run.py` and `score.py`; unedited afterwards) were fixed before the run. Disclosure: I knew the binding counts (2, 3, 3, 3, 3, 3, 4, 4, 4) of the nine
sensitive networks of `flag_beyond_family`, from which the reading was formed; this study uses 1,000 new networks (seed 6101). I had computed no pair/top pattern before the run.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 every sensitive network has count in {2, 3, 4} | **refuted**: 57 of 58; one network has count 5 (network 582) |
| H2 at least half of the sensitive networks have count 3 | **held**: 29 of 58 (exactly half) |
| H3 every count-3 network follows the "order of two nodes" pattern | **held**: 29 of 29 |
| H4 at least 90% of count-2 and count-4 networks follow the "last-numbered node" pattern | **refuted**: 25 of 28 (89.3%) |
| H5 between 25 and 70 of the 1,000 are sensitive | **held**: 58 |
| H6 no effect-side ties | **held**: 0 of 1,000 |
| H7 mean tie-table time under 5 s | **held**: 0.066 s |

Count distribution among the 58: 2 → 15, 3 → 29, 4 → 13, 5 → 1.

## After the fact (post hoc, `posthoc.py`)

- The three count-2 networks that missed H4 (networks 313, 464, 730) each bind exactly when one particular node is numbered FIRST (lowest position), not last. Allowing the position of any single node
  (or its complement), 57 of 58 sensitive networks fit a pair-order or single-position pattern (29 pair; 15 + 13 position at counts 2 and 4).
- The count-5 network (582) binds under every renaming except the identity; it fits neither pattern. A union of a pair-order class (3 renamings) and a position class (2 renamings) with no overlap would give 5, so
  mixed patterns are possible when different states carry different tied pairs; not tested.

## What it means

The 3-versus-3 split by the relative order of two nodes accounts for every count-3 network, which is why odd counts are common (half of the sensitive networks). Counts 2 and 4 come from single-node positions.

## Limits

Deterministic random 3-node networks only; the reading is a description of verdict patterns over renamings, not a derivation of which networks are sensitive.
