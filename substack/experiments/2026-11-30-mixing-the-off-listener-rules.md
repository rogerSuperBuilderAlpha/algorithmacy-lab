# Mixing the off-listener rules

*Two predictions held and one failed. The failure is the result.*

## The question

Last time, in the state where the listeners are off, the leftover rules fell into two groups after the run: rules that ignore the shared party while their platform is on scored 0, and rules that flip the shared party scored 0.279. We had not tested whether that split is really about that one cell of the rule, or about the rest of the rule too. So we mixed the rules.

## What we ran

I wrote down, from the wiring and before scoring any mix, that in this state every listener either ignores the shared party or is a flipped copy of it, depending on that one cell. If that is the reason for the split, mixing rules inside one group should not change the score, and mixing the two groups should score more than 0, because a flipped-copy listener should make it costly to cut off the shared party. Then I scored four mixes, three listeners each, over every possible way of cutting the system. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware. A control with three identical "exactly one on" listeners first reproduced last time's 0.279.

## What we found

- Three different "ignore the shared party" rules scored 0, and the cheapest cut set off the shared party, as predicted.
- Three different "flip the shared party" rules scored 0.279328, and the cheapest cut set off the three platforms, as predicted.
- Mixing the two groups also scored 0, not greater than 0 as predicted, in both mixes we tried (two flip and one ignore; two ignore and one flip).
- Noticed afterwards, not predicted: in both mixed-group systems the cheapest cut set off an "ignore" listener together with its own platform, at no cost. We have no derivation for that cut yet.

## What it means

Inside one group, the one-cell rule is enough: mixing the rest of the truth table did not change the score. Across groups it is not enough to say "a flipped-copy listener makes the shared-party cut costly, so the score must be positive." A different cut, not predicted, is still free. Why an ignore-listener can be peeled off with its platform for nothing is the next question.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listener_zero_families/`](../../org_frontier/studies/listener_zero_families/), with the predictions in `hypotheses.md` and the numbers in `results/`.
