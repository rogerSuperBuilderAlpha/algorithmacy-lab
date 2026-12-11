# The switch points to the third decimal: 0.358, 0.321, 0.292 and 0.268, and a tidy pattern that was an illusion

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/switch_point_fine/`.*

In groups where any one voter's yes is enough, there is a level of reading noise past which the whole group's strongest state changes: below it the quiet state (everyone at 0) is strongest, above it a different one is. Our last study pinned that level to 0.005 for groups of 3, 4, 5 and 6 voters and noticed something neat: the gaps between neighbouring levels shrank by exactly 0.005 each time. This time we zoomed in 5 times further, wrote down predictions first, and tested the neat pattern. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

The levels are 0.358 (3 voters), 0.321 (4), 0.292 (5) and 0.268 (6). The gaps between them are 0.037, 0.029 and 0.024.

## What we predicted, and what happened

- **Where each level falls: refuted.** We guessed a box near the middle of each earlier interval. Three of four landed inside; the four-voter level came in at 0.321, one step below our box. We had no model for where inside the interval it would be, so these were guesses.
- **A sudden drop, not a slope: held, 4 of 4.** Even at the finer step, the quiet state's score goes from clearly positive to negative in one step: for three voters from 0.289421 to −0.184415; four voters 0.379397 to −0.198157; five 0.451345 to −0.194677; six 0.513599 to −0.184697.
- **The neat pattern: refuted.** We predicted the gaps would still shrink by about 0.005 each time (between 0.003 and 0.007). They shrink by 0.008, then 0.005. The earlier tidiness was an artefact of looking at a coarse grid.
- **The order and the shrinking gaps: held.** More voters means a lower level, and the gaps keep getting smaller.
- **No coming back: held.** Every point below a level has the quiet state strongest, and every point from it up does not.
- **The two-state shortcut: held.** Comparing just two states gave the same level as checking every state, for 3 and 4 voters.

Of six predictions, four held and two were refuted.

## What we saw only after the run (post-hoc, not scored)

If you flip the question and look at one divided by the level, it goes up by 0.322, 0.309 and 0.307 for each extra voter, which is close to steady. A straight line fits all four levels, within our 0.001 resolution, but only for a narrow range of slopes, and it was fitted to these four points. If it is real it says two voters would switch at about 0.402 and seven at about 0.246. We have not run either. A line fitted after the fact is a candidate, not a result, and the two-voter run is cheap enough to try next.

## What it means

The switch is sharp and moves smoothly with group size, but we mis-read its shape from a coarse grid once already. The honest summary: four levels known to the third decimal, one tidy pattern gone, one new guess waiting for a test.

*Reproduce:* `python org_frontier/studies/switch_point_fine/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
