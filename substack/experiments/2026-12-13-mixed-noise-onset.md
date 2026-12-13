# A little noise in what the hub says moves the point where tightness flips sign a little earlier, and our equation says how much

*2026-12-13 · study: `org_frontier/studies/mixed_noise_onset/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the hub mishears the voters, tightness (how strongly the setup is bound
together) goes negative once the mishearing passes a certain level. Last time we found that noise in what the hub says never makes tightness
negative on its own. This time we put both together: how much does a little noise in what the hub says move the mishearing level where tightness flips?

## What we found

- **It moves it earlier, by a small and predictable amount.** We changed the equation in one place: the chance the hub says "yes" now includes the chance
  its output gets flipped. Then we wrote down the new flip points for six rules and three levels of output noise (1%, 5% and 10%) before running anything.
- **Every one of the 24 predictions held.** In exact checks, tightness is positive just below each predicted point and negative just above it, within one
  hundred-thousandth of the prediction, for every rule and every noise level (including no output noise, which repeats the earlier result).
- **How much it moves depends on the rule.** When any single voter can carry the vote, 10% output noise moves the flip point earlier by about 0.001 with two
  voters, 0.005 with three and 0.012 with four. For rules that need two voters it moves it by 0.0001 to 0.0009.
- **More voters, bigger move.** Among the any-one-voter rules, the move grows with the number of voters at every noise level we tried.
- **The sign flip is the same kind as before.** At each flip point the negative comes from the same side and the same cut as without output noise.

## Why it matters

Noise in what a coordinator says does not create the breakdown, but it makes it arrive a little sooner than the mishearing level alone would say.
We only tried output noise up to 10% and up to four voters. Next we will push the output noise much higher, and test noise in how the voters copy the hub.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/mixed_noise_onset/FINDINGS.md).
