# Which four-voter rules score zero, and why

*2026-12-14 · study: `org_frontier/studies/four_voter_rule/`*

A hub listens to four voters, and the voters copy the hub back with some noise. Last time we found that 62 kinds of four-voter rule can score exactly zero instead of above zero, but not why those 62. This time we found two simple properties that explain almost all of them, and checked them on every four-voter rule.

## What we found

- **A rule scores zero when no voter group pushes the hub toward its next move, and it has one of two simple properties.** The first: some voter is *balanced*, meaning that flipping that voter's input never changes how many ones the rule has, at any count of ones among the other three. The second: the rule's lowest point has a neighbour that looks identical from the rule's point of view.
- **These properties match the full list exactly.** We checked all 65,536 four-voter rules: the balanced-voter test picks out 288 rules for each hub state, the second property picks out 1,688, and both are exact, with no misses and no extras.
- **The 62 kinds split three ways.** 33 follow the rule at every noise level (20 have both properties, 7 only the first, 6 only the second), 9 follow it only at the noise levels where no voter group pushes toward the hub's next move, and 20 are accidents: they score zero only at noise 0.25 and 0.40, and we do not yet know why.
- **PyPhi agrees.** We ran 216 settings through PyPhi. At all 128 where we predicted zero, the score was exactly zero, including noise levels we had never used, relabelled voters and the accidents. At the other 88, including 60 random rules outside the list, the score was never zero.
- **One thing we got wrong.** We expected PyPhi to pick the lowest-numbered of two equally likely earlier states. It did so at 117 of 119 such ties and picked the other one at 2. The score was still zero at both.
- **The software's quick answer still sometimes misses the true weakest cut.** At 19 of 216 settings, always where the score was negative. Where the score was zero, the two agree every time.

## Why it matters

For any four-voter rule we can now say, with two quick checks, whether it can score exactly zero. We have not proved the checks for all noise levels or for more voters. That is the next step.

Numbers and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_rule/FINDINGS.md).
