# Even with almost-random noise at both ends, the flip point does not go away: it slides toward one half, and we predicted how fast

*2026-12-13 · study: `org_frontier/studies/noise_boundary/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the hub mishears the voters, tightness (how strongly the setup is bound together) goes negative once the mishearing passes a certain level, the flip point.
We have shown that noise in what the hub says and noise in how the voters copy it both move that flip point, and that they can cancel. This time we pushed both noises close to the point where they are pure coin flips (50%) and asked: where does the flip point disappear?

## What we found

- **It does not disappear until the noise is exactly 50%.** We worked out beforehand that the flip point exists for any noise below 50% at both ends. In exact calculations it did, in all 72 combinations we tried: hub noise from 45% to 49.9% and copy noise from 40% to 49%, for six rules.
- **At exactly 50% there is nothing left.** When either the hub's output or the voters' copies are pure coin flips, the exact calculation treats the setup as reducible (it can be split with nothing lost), and tightness is zero at every mishearing level. We checked 36 cases and all were zero.
- **Copy noise pushes the flip point toward one half, in a straight line.** As copy noise approaches 50%, the distance from the flip point to one half shrinks in proportion to the distance from 50%, with a rule-specific slope we derived beforehand: 1 for "any one of two voters", 3 for any one of three, 7 for any one of four, 1 for two of four, 0.6 and 1.6 for the two weighted rules. The slope does not depend on the hub noise.
- **Hub noise hardly matters up here.** Between 45% and 49.9% hub noise, the flip point moves by less than 0.0001. What shrinks is how large tightness is: it falls to a few millionths.
- **Nothing else changes.** At every combination, the flip point still comes from the same kind of switch, with the same cut, and its size matches the formula to the sixteenth decimal place.
- **Cancellation at 20% copy noise.** For four rules there is a hub-noise level that exactly undoes the delay from 20% copy noise: 2.3% (any one of three), 0.2% (any one of four), 5.0% (two of four) and 2.3% for the weighted four-voter rule. For the other two rules there is none, and the exact check agreed.

## Why it matters

Noise never makes the breakdown vanish gradually; it only slides it, and only a perfect coin flip removes it, by removing the structure altogether.
We checked up to four voters, hub noise up to 49.9% and copy noise up to 49%. Next we will go closer to 50%, and look at which cut takes over exactly at 50%.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/noise_boundary/FINDINGS.md).
