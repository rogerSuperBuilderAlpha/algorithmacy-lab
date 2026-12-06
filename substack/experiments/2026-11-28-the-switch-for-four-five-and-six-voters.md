# The switch for four, five and six voters, to the fourth decimal: the steps keep getting smaller, but not by a fixed factor

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/or_switch_fine4/`.*

In a group where one "yes" from any voter is enough (S plus n voters), there is a level of voter misreading at which the all-quiet state stops being the strongest. Earlier today we located it for two and three voters to six decimals. Here we do four, five and six, and test whether the gaps between them keep shrinking. We wrote seven predictions first. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- Four voters: the switch is at misreading 0.320830 (between 0.3208297 and 0.3208305).
- Five voters: 0.291648 (between 0.2916477 and 0.2916484).
- Six voters: between 0.2679 and 0.2680. We did not zoom further.
- At the switch the quiet state's score collapses in one step, for example from 0.376169 to −0.198306 for four voters, and a different state takes over.
- Measured as 1 divided by the misreading level, each extra voter adds a smaller step: 0.3488 (2 to 3 voters), 0.3235 (3 to 4), 0.3119 (4 to 5), and about 0.3032 (5 to 6, grid value only).

## What we predicted, and what happened

- **Where the four-voter switch is: refuted.** We expected it between 0.3203 and 0.3207. It is at 0.3208 to 0.3209.
- **One clean collapse for 4, 5 and 6 voters: held, 3 of 3.**
- **The steps keep shrinking: held** (0.3488 > 0.3229 > 0.3119 > 0.3032 on the grid values).
- **The last step is between 0.295 and 0.315: held** (0.3032).
- **A full check of all states for four voters agrees with the quick two-state check: held.**
- **No return after the switch: held.**
- **The edges of each grid are on the expected sides: held.**

Of seven predictions, six held and one was refuted.

## What we saw only after the run (post-hoc, not scored)

Zooming in for four and five voters gives steps of 0.348758, 0.323537 and 0.311875, still shrinking. But each step is a different fraction of the one before: 0.928, then 0.964. The ratio is rising, so the shrinking is not a fixed factor. We did not try to fit a law.

## What it means

The switch keeps moving down with each added voter, by smaller and smaller amounts in 1/x terms, and it stays a single clean collapse up to six voters. The pattern is not a simple geometric one, and we still do not know why the quiet state collapses where it does.

*Reproduce:* `python org_frontier/studies/or_switch_fine4/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
