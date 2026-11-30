# How much a cut of both kinds of links costs when the two kinds of noise are uneven

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/asymmetric_both_families_cut/`.*

I now had separate costs for two kinds of split: cutting people's outgoing links, and cutting the hub's links out to its people, including when the two directions of noise differ. The older even-rate rule already combined both kinds in one split. I wanted that mixed cost when the two directions of noise are allowed to differ.

## The idea, in plain words

The mixed cost is just the two costs added together. Cutting one hub-to-person link and one person's outgoing links costs the hub-to-person amount plus the people-outgoing amount. The backward-looking cost is that sum divided by the same extra factor already used in the whole-network formula.

When both rates are even, this is the older combined rule. When the two directions of noise differ, each piece uses the correction already found for that family, and the all-off twin is the same rule with the four rates flipped. Which of a person's other links you also cut does not change the number.

## The test

I wrote the predictions down before running the new cells. Eight new settings, none of which I had used in the earlier look or in the studies this formula comes from. Some kept both rates even, as a check against the older rule. Some made only the hub's two rates uneven, some only the people's, and some both. Groups of two, three, four, and five people: the "needs everyone, all on" network and its "needs one, all off" twin. 64 networks. For each one I asked PyPhi for the whole-network score and for both sides of a mixed split of one hub-to-person link and one person's outgoing links, and also of the two mixed pairs that use two links on one side and one on the other.

The two checks I set up in advance passed: when both rates are even, the new formulas matched the older combined rule on both sides in all 24 algebraic checks (largest gap 2.2e-16), and the whole-network score matched the uneven-rate formula in all 64 networks (largest gap 2.2e-15).

The five main predictions held in every cell. The one-and-one forward-looking cost matched the formula in all 32 all-on networks (largest gap 4.4e-15), and the backward-looking cost matched in all 32 (largest gap 4.4e-16). The other mixed pairs matched in all 32 all-on networks on both sides (largest gaps 6.7e-15 and 6.7e-16). I had written that those other pairs would be tested in groups of three or more; the runner also tested groups of two, and those eight extra networks held as well. Every all-off twin matched the same formulas with the four rates flipped (96 + 96; largest gaps 8.9e-16 and 2.0e-15). And cutting a person's other links as well as the link to the hub left the score unchanged, exactly 0.0, in all 192 + 192 mixed cuts.

A four-person example, at even mid-range rates (0.12 and 0.17), both twins: the whole-network score is 0.784493, the one-and-one mixed cut costs 0.645978 forward and 0.506999 backward, and the two mixed pairs with an extra link are 0.951344 and 0.934003 forward. At a setting where both kinds of noise are uneven (0.07 / 0.25 for the hub, 0.08 / 0.29 for the people), the two twins are no longer the same: all-on, the forward-looking one-and-one cost is 0.840278; all-off, it is 0.327283. Both match the formula.

No prediction was missed.

## What it means

A split that cuts both kinds of links costs the sum of the two separate costs, even when the two directions of noise differ. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, and only the two special cases where everyone is on and the hub needs everyone, or everyone is off and the hub needs only one person. I looked at probes at ten other settings before writing the predictions down (same pattern, not part of this grid).

Everything is in the study folder. The predictions were committed in `d6129f87` before the new cells ran.
