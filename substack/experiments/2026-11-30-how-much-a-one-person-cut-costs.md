# How much a one-person cut costs, when it is not free

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/spare_cut_value/`.*

An earlier experiment showed that a split of one person's outgoing links costs nothing — and the whole-network score is zero — whenever the hub can spare that person. In the two special cases where it cannot (the hub needs everyone and everyone is on, or it needs only one person and everyone is off), that split costs something, and the whole-network score is a different, cheaper split. I wanted the actual cost of the one-person split itself.

## The idea, in plain words

When the hub needs everyone and everyone is on, cutting one person's link to the hub replaces that person's input with a fair coin, then the hub's own noise still applies. The hub's chance of firing as intended goes from certainty down to one half, so after noise the chance it is on goes from 1 minus the commit noise to one half. The cost of that split is a weight — the chance of this present state, already used in the ordinary formula — times the log of that change: the weight times log2 of twice "1 minus the commit noise."

If you cut two people's links instead, both of those inputs become fair coins, and the hub fires as intended only when both coins come up on, which is one quarter of the time. The same rule gives the cost, with one quarter in place of one half.

The same numbers show up when everyone is off and the hub needs only one person, because that case is the 0/1 flip of the first. Adding the unused links between people to the split does not change the cost, because in this family of networks the people do not listen to each other.

## The test

I wrote the predictions down before running the new cells. Sixteen new pairings of the two noise rates, none of which I had used in the earlier look or in the two studies this formula comes from. Groups of two, three, four, and five people: the "needs everyone, all on" network and its "needs one, all off" twin. 128 networks. For each one I asked PyPhi for the whole-network score and for the cost of a named split of one person's outgoing links, and, in groups of three or more, of two people's; I also asked for the same splits with only the links to the hub, leaving out the links between people.

The two checks I set up in advance passed: the whole-network score matched the ordinary formula in all 128 networks (largest gap 1.9e-15), and the new formula matched the already-known link-cut rule in all 112 algebraic checks (largest gap 2.2e-16).

The four main predictions held in every cell. The one-person split matched the formula in all 128 networks (largest gap 9.4e-16), and the two-person split matched in all 96 (largest gap 1.7e-15). Leaving out the links between people did not change the cost at all: the difference was exactly zero in every one of those 128 + 96 cases. And the two twins always agreed (64 one-person pairs and 48 two-person pairs; largest gaps 1.1e-15 and 1.6e-15).

A four-person example, at one mid-range setting (0.18 and 0.16): the whole-network score is 0.441594, cutting one person costs 0.291370, and cutting two costs 0.518520, which is more than the whole-network score — as it should be, because the score comes from a different, cheaper split. At the noisiest official setting, in a five-person group, the one-person cost is still a clear 0.025978, and it matches the formula.

No prediction was missed.

## What it means

The cost of these splits is not a leftover to be looked up in a table. It is the same link-cut rule we already had, applied to one person's (or two people's) links to the hub. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, and only the two special cases where the one-person split is not free, with the same noise in both directions. I looked at probes at four other settings before writing the predictions down (same pattern, not part of this grid), and I also checked the formula against the already-published numbers from the earlier free-cut experiment (it matched; those settings are not part of this grid). I do not have the matching formula for the other side of the split, only this cost.

Everything is in the study folder. The predictions were committed in `acc2d0f8` before the new cells ran.
