# When tightness turns negative, and which cut wins, read off the decision rule

*2026-12-13 · study: `org_frontier/studies/winning_cut/`*

A hub listens to a few voters and decides, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). The software finds it by trying every way of cutting the setup apart and keeping the weakest cut. Last time we could compute Φ exactly, but we could not say in plain terms when it goes negative or which cut is the weakest. This time we wrote down rules for both, then tested them on 22 decision rules and 440 settings that no earlier study had used.

## What we found

- **Tightness goes negative when a voter works against the hub.** Each voter has a "push": whether its yes vote moves the hub towards yes or towards no. Tightness is negative exactly when some voter's current vote pulls the hub away from the move the hub is about to make. This held at all 440 points: 286 negative, 154 positive.
- **The push comes from the rule itself.** It depends only on the decision rule and how noisily the hub reads the votes. The hub's next move still has to be computed separately.
- **Mixed rules are always negative.** If one voter pushes towards yes and another towards no, tightness is negative whatever the other noise levels are. That held at all 280 such points. Positive tightness showed up only on rules where every voter pushes the same way.
- **The weakest cut is predictable.** When tightness is negative, our formula named the weakest cut and its size at all 286 points. Usually it is the cut that isolates one voter. Overall, the weakest cut always either cut voters off from the hub or cut the hub's signal to all voters (440 of 440).
- **One shortcut failed once.** For positive tightness, ranking cuts by the past side alone was right at 153 of 154 points. It missed one point where the voters are almost pure noise, because there the future side was smaller.
- **The software's own answer did not always match the true weakest cut.** It did at all 154 positive points and at 187 of the 286 negative ones. At the other 99 it reported a higher value. We report this but did not study why.

## Why it matters

For a hub-and-voters setup like an organization that routes decisions through a hub, the sign of tightness now has a plain reading: it turns negative when some member's current input fights the hub's own next step. We tested three and four voters, one starting state, and equally reliable voters.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/winning_cut/FINDINGS.md).
