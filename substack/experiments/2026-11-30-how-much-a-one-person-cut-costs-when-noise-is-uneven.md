# How much a one-person cut costs when the two kinds of noise are uneven

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/asymmetric_cut_value/`.*

An earlier experiment gave the cost of cutting one person's (or two people's) outgoing links, in the two special cases where that split is not free, when each part of the network has a single noise rate. A second experiment showed that the whole-network score still has a closed form when the two directions of noise are allowed to differ: a 1 that should have stayed a 1 can have a different rate from a 0 that should have stayed a 0. I wanted the cost of that same one-person split under those uneven rates.

## The idea, in plain words

When the hub needs everyone and everyone is on, cutting one person's link to the hub still replaces that person's input with a fair coin, and then the hub's two rates still apply. The hub's chance of being on goes from "1 minus the on-to-off rate" down to the midpoint of that number and the off-to-on rate. The cost of the split is the usual weight — the chance of this present state — times the log of that change.

If you cut two people's links instead, both inputs become fair coins, so the hub fires as intended only when both coins come up on, which is one quarter of the time. The same rule gives the cost, with that one-quarter mix in place of the midpoint.

When the two hub rates are equal, the midpoint is one half, and this is exactly the formula we already had. When they are not equal, the two twins are no longer the same number: the case where everyone is off and the hub needs only one person is the same rule with the four rates flipped. Adding the unused links between people to the split does not change the cost, because in this family of networks the people do not listen to each other.

## The test

I wrote the predictions down before running the new cells. Eight new settings, none of which I had used in the earlier look or in the two studies this formula comes from. Some kept both rates even, as a check against the older formula. Some made only the hub's two rates uneven, some only the people's, and some both. Groups of two, three, four, and five people: the "needs everyone, all on" network and its "needs one, all off" twin. 64 networks. For each one I asked PyPhi for the whole-network score and for the cost of a named split of one person's outgoing links, and, in groups of three or more, of two people's; I also asked for the same splits with only the links to the hub, leaving out the links between people.

The two checks I set up in advance passed: when both rates are even, the new formula matched the older one in all 14 algebraic checks (the difference was exactly zero), and the whole-network score matched the uneven-rate formula in all 64 networks (largest gap 1.7e-15).

The four main predictions held in every cell. The one-person split matched the formula in all 32 all-on networks (largest gap 9.4e-16), and the two-person split matched in all 24 (largest gap 1.8e-15). Leaving out the links between people did not change the cost at all: the difference was exactly zero in every one of those 64 + 48 cases. And every all-off twin matched the same formula with the four rates flipped (32 one-person and 24 two-person; largest gaps 3.9e-16 and 6.7e-16).

A four-person example, at even mid-range rates (0.10 and 0.15), both twins: the whole-network score is 0.968422, cutting one person costs 0.398394, and cutting two costs 0.744624. At a setting where both kinds of noise are uneven (0.06 / 0.29 for the hub, 0.07 / 0.31 for the people), the two twins are no longer the same: all-on, the whole-network score is 0.264600 and cutting one person costs 0.430392; all-off, the score is 0.453653 and cutting one person costs 0.142101. Both match the formula.

No prediction was missed.

## What it means

The cost of these splits is still the same link-cut rule, with the hub's two rates in place of a single rate. When the rates are uneven, the two twins part company in the way the rule says they should. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, and only the two special cases where the one-person split is not free. I looked at probes at six other settings before writing the predictions down (same pattern, not part of this grid). I do not have the matching formula for the other side of the split, only this cost.

Everything is in the study folder. The predictions were committed in `0503f54f` before the new cells ran.
