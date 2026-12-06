# The value-flip helper matches direct PyPhi runs in 2,190 of 2,190 checks

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9. Hypotheses (`hypotheses.md`, commit `70bd1a20` on `study/flip-helper`, with `run.py` and `score.py`; code and tests in
commit `092bc13a`; nothing edited afterwards) were fixed before `run.py` was run. Disclosure: I knew from `flag_beyond_family` the counts of renaming-sensitive networks (9 of 200 random
3-node, 1 of 40 random 4-node, 0 of 5 forms), that there were no effect-side ties, and the tie-order explanation from `flip_default_pick`/`flip_default_rest`; I had not run the helper
on any of the 245 networks. The unit tests were written with the code and run after the code commit.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 forms: helper = direct, verdict and Φ (1e-6), 30 checks | **held**: 30 of 30 and 30 of 30 |
| H2 random 3-node (seed 3101), 1,200 checks | **held**: 1,200 of 1,200 and 1,200 of 1,200 |
| H3 random 4-node (seed 3102), 960 checks | **held**: 960 of 960 and 960 of 960 |
| H4 every renaming-sensitive network (10) stays sensitive with flips | **held**: 10 of 10 |
| H5 networks sensitive only with flips: 1 to 12 | **held**: 11 (all random 3-node) |
| H6 helper applies to all 245 (no effect-side ties) | **held**: 245 of 245 |
| H7 tie tables under 5 min, direct phase under 30 min (6 workers, shared machine) | **held**: 12 s and 491 s |

Tests (`org_frontier/tie_aware/test_numbering.py`): all pass, including a check that `complement_rules` twice is the identity and sends state i to 2^n - 1 - i, a synthetic
table for the highest-index pick, a PyPhi check of the 12 renamings-with-flips of `ats_triad_mediator`, and the `--flips` CLI line.

## After the fact (post hoc)

- With node renamings alone 10 of the 245 networks have a default verdict that depends on the numbering; including the value flip, 21 of 245 do (20 random 3-node, 1 random 4-node).
- Of the 11 flip-only networks, 10 have the same verdict under all 6 renamings (0 of 6 or 6 of 6 binding) and the opposite verdict for all 6 flipped renamings; one binds under 4 of the 6 flipped ones.
  So for these the flip alone, not the numbering, changes the default answer.

## Limits

Deterministic networks with no effect-side ties only; the helper refuses (ValueError / `applicable: False`) when a state has effect-side ties. The no-flip half was not re-run here
(already 2,190 of 2,190 in `flag_beyond_family`).
