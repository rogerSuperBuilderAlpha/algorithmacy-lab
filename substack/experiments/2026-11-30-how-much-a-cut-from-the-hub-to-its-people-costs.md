# How much a cut from the hub to its people costs when the two kinds of noise are uneven

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/asymmetric_hub_cut/`.*

The earlier named-cut experiments measured splits of people's links to the hub. The other family of links is the hub's links out to its people. I already had a rule for those links when both rates were even, and a correction for uneven rates in the whole-network formula. I wanted the cost of cutting some of those hub-to-people links when the two directions of noise are allowed to differ.

## The idea, in plain words

Cutting one of the hub's links to a person replaces that person's view of the hub with a fair coin, and then the person's two rates still apply. The cost grows in exact proportion to how many of those links you cut: two links cost twice as much as one. The forward-looking cost is the usual weight times that per-link change; the backward-looking cost is the same number divided by the extra factor already used in the whole-network formula.

When both rates are even, this is the link-cut rule we already had. When the two directions of noise differ, the per-link change uses the midpoint correction from the uneven-rate whole-network formula, and the two twins are no longer the same number: the all-off case is the same rule with the four rates flipped.

## The test

I wrote the predictions down before running the new cells. Eight new settings, none of which I had used in the earlier look or in the studies this formula comes from. Some kept both rates even, as a check against the older rule. Some made only the hub's two rates uneven, some only the people's, and some both. Groups of two, three, four, and five people: the "needs everyone, all on" network and its "needs one, all off" twin. 64 networks. For each one I asked PyPhi for the whole-network score and for both sides of a named split of one hub-to-person link, and, in groups of three or more, of two such links.

The two checks I set up in advance passed: when both rates are even, the new formulas matched the older rule on both sides in all 14 algebraic checks (largest gaps 1.1e-16 and 5.6e-17), and the whole-network score matched the uneven-rate formula in all 64 networks (largest gap 1.1e-15).

The four main predictions held in every cell. The one-link forward-looking cost matched the formula in all 32 all-on networks (largest gap 1.6e-15), and the backward-looking cost matched in all 32 (largest gap 2.8e-16). The two-link costs matched in all 24 all-on networks on both sides (largest gaps 3.2e-15 and 5.6e-16), and were twice the one-link costs. And every all-off twin matched the same formulas with the four rates flipped (32 + 32 one-link and 24 + 24 two-link; largest gaps at most 5.6e-16).

A four-person example, at even mid-range rates (0.16 and 0.14), both twins: the whole-network score is 0.531748, cutting one hub-to-person link costs 0.359506 forward and 0.202704 backward, and cutting two costs exactly twice that. At a setting where both kinds of noise are uneven (0.09 / 0.21 for the hub, 0.06 / 0.27 for the people), the two twins are no longer the same: all-on, the forward-looking one-link cost is 0.451671; all-off, it is 0.198780. Both match the formula.

No prediction was missed.

## What it means

The cost of cutting the hub's links to its people scales exactly with how many of those links you cut, and the uneven-rate correction is the same one already used in the whole-network formula. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, and only the two special cases where everyone is on and the hub needs everyone, or everyone is off and the hub needs only one person. I looked at probes at seven other settings before writing the predictions down (same pattern, not part of this grid).

Everything is in the study folder. The predictions were committed in `7822760c` before the new cells ran.
