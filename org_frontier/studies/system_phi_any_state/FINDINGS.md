# Findings: system phi in any present state

Pinned PyPhi b78d0e342. 512 cells: m = 2 (k = 1, 2), m = 3 (k = 1..3) at (p,q) = (.07,.20), (.10,.25), (.03,.30); m = 4 (k = 1..4) at (.07,.20), (.03,.30); m = 5 (k = 3) at (.07,.20); every present state of each. PyPhi's own `sia` was run on each. Predictions (`predictions.json`, commit a31afcf2) came from `laws.py` with no PyPhi phi call.

| | Held |
|---|---|
| H1 specified cause and effect states equal predicted (100 clean cells) | 100/100 |
| H2 system phi within 1e-6 (clean cells; 22 negative, 62 zero, 16 positive) | 100/100 |
| H3 reported cut matrix equals the predicted cut (clean cells) | 100/100 |
| H4 where PyPhi is predicted to stop early at a non-minimum cut (64 clean cells), its reported score is above the global minimum when every cut is evaluated | 64/64 |
| H5 duality: flip every bit, k -> m+1-k, same phi within 1e-9 (clean cells) | 100/100 |
| H6 (stretch) the 412 tied-state cells: phi within 1e-6, bar >= 90% | 369/412 = 89.6%: refuted |

## What the data say
- PyPhi analyses the system at the states it specifies (the most informative next state and past state), not at the present state. Rule written from its source: it walks its list of cuts in a fixed order and stops at the first cut whose phi is not positive, then reports the smallest score among the cuts evaluated so far. That rule is the prediction in H2/H3/H4.
- Across all 512 PyPhi runs: 272 negative system phi, 224 exactly zero, 16 positive. The 16 positive ones are exactly the present states that are their own specified states: all on with k = m, all off with k = 1 (for example 3 people, k = 3, p = .07, q = .20, all on: 0.968612; 4 people, k = 4, all on: 1.033186).
- Example of the stop: 3 people, k = 3, p = .07, q = .20, present state hub on, people on/off/on (1101): PyPhi reports phi = -0.337344 (score -0.084336) at the 6th cut in its list; evaluating every cut gives a lowest score of -0.230872 (phi -0.692616). For state 1011 PyPhi reports 0.0 while the lowest score over all cuts is -0.230872. Largest gap between reported and global-minimum score among the 64 H4 cells: 0.230872.
- In the 496 predicted-stop cells the predicted stop was never later than the 9th cut in its list (index 8 counting from 0), 188 of them within the first four cuts.

## Post-hoc (written after the run, labelled; `posthoc.py`, `results/posthoc.json`)
- In all 412 tied-state cells PyPhi's chosen states are inside the tied set (412/412).
- PyPhi's phi equals the prediction for SOME choice of tied (cause, effect) states in 412/412 cells. So the formula is right; only the choice of state under a tie is not given by the numbers.
- Tie rules tried for every tie instance (412): first state in itertools order matches PyPhi's pick in 187, last in 17, first with node 0 varying fastest in 355, last of that in 17. No simple order rule is 100%.
- Misses of H6 by group size: 25 at three people, 16 at four, 2 at five.

## Limits
Threshold hubs only. Specified-state ties are broken arbitrarily by PyPhi ("State ties are arbitrarily broken (for now)"), so those cells are only partly predictable. The 48 m = 3 states at p = 0.05, q = 0.10 were run during development (see hypotheses.md) and are not part of the counts. The `pyphi.combinatorics` import in laws.py gives only the order of the cut list. `--quick` was run on the 2 cells used by CI: both matched.
