# The switch points, pinned down: 0.360, 0.325, 0.295 and 0.270 for 3, 4, 5 and 6 voters

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/swap_switch_point/`.*

> **Correction, added later the same day.** The four levels in this post (0.360, 0.325, 0.295, 0.270) are the first points on a coarse 0.005 grid where the quiet state was no longer strongest, so each true switch lies up to 0.005 *below* them. A finer run found them to 0.001: 0.358, 0.321, 0.292 and 0.268, with gaps of 0.037, 0.029 and 0.024. The "gaps shrink by exactly 0.005" pattern noticed here was an artefact of the coarse grid and did not survive. See [The switch points to the third decimal](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/substack/experiments/2026-11-28-the-switch-to-the-third-decimal.md).

In groups where any one voter's yes is enough, there is a level of reading noise (how often a voter misreads the coordinator) past which the whole group's strongest state changes. Below it the strongest state is the quiet one, with everyone at 0. Above it, it is the state where the coordinator is 0 and every voter is 1. An earlier study found this only to within 0.025. Here we pinned it to 0.005 for groups of 3, 4, 5 and 6 voters, with predictions written down first. Φ is computed exactly with IIT 4.0 in PyPhi. For 6 voters each state takes about two and a half minutes, so we compared only the two states that matter. That is a shortcut, and for 3, 4 and 5 voters we checked that it gives the same answer as the full run.

## What we predicted, and what happened

- **The switch points for 3, 4 and 5 voters: refuted.** We predicted 0.355 to 0.370, 0.305 to 0.320 and 0.280 to 0.295. We got 0.360 and 0.295, both inside, and 0.325 for four voters, outside. The quiet state was still the strongest at 0.320 and gone at 0.325, which is the same spot the coarse grid had already given us.
- **Six voters: held.** The switch is at 0.270, inside our 0.265 to 0.285. We had timed one run at 0.26 beforehand to see how long it takes, so we knew it hadn't switched by then.
- **The switch point falls as voters are added, with shrinking gaps: held.** 0.360, 0.325, 0.295, 0.270, with gaps of 0.035, 0.030 and 0.025.
- **It is a jump, not a slope: held, 4 of 4.** Within a single 0.005 step the quiet state's Φ goes from clearly positive to negative: for three voters from 0.295737 to −0.181471; four voters 0.379397 to −0.192221; five 0.456372 to −0.190158; six 0.525783 to −0.181624.
- **No return, 18 of 18:** below the switch the quiet state is strongest at every point, from the switch on the other state is, for 3, 4 and 5 voters.
- **The two-state shortcut matches the full run: held, 3 of 3.**

Of six predictions, five held and one was refuted.

## What we saw only after the run (post-hoc, not tested yet)

The gaps between neighbouring switch points shrink by exactly 0.005 each time: 0.035, 0.030, 0.025. That is tidy, but with a 0.005 grid it has only one independent check, so we claim no formula. If the pattern continued, seven voters would switch at 0.250, but we haven't run that: it would take hours per point.

The quiet state's Φ right after the switch is about −0.18 to −0.19 for all four group sizes. We don't know why it is negative, and we don't know why it jumps instead of crossing smoothly.

## What it means

The switch is sharp, it moves in step with group size, and one of our predicted ranges was wrong by a single grid step. The honest summary is that we now know where it is for four sizes, and not why.

*Reproduce:* `python org_frontier/studies/swap_switch_point/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
