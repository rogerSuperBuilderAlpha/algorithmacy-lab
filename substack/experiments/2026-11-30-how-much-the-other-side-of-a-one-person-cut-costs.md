# How much the other side of a one-person cut costs

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/asymmetric_cut_cause/`.*

An earlier experiment gave the forward-looking cost of cutting one person's (or two people's) outgoing links, in the two special cases where that split is not free, including when the two directions of noise are allowed to differ. The scoring tool also reports a backward-looking cost for the same split. I wanted that other side of the same cut.

## The idea, in plain words

The backward-looking cost uses the same change in odds as the forward-looking one, but it is weighted differently. A single extra factor — already used in the ordinary whole-network formula — sits in the denominator. So the backward-looking cost is just the forward-looking cost divided by that factor.

When both rates are even, this is the link-cut rule we already had for the backward-looking side. When the two directions of noise differ, the same factor is the one from the uneven-rate whole-network formula, and the two twins are no longer the same number: the all-off case is the same rule with the four rates flipped. Adding the unused links between people does not change the cost.

## The test

I wrote the predictions down before running the new cells. Eight new settings, none of which I had used in the earlier look or in the studies this formula comes from. Some kept both rates even, as a check against the older rule. Some made only the hub's two rates uneven, some only the people's, and some both. Groups of two, three, four, and five people: the "needs everyone, all on" network and its "needs one, all off" twin. 64 networks. For each one I asked PyPhi for the whole-network score and for both sides of a named split of one person's outgoing links, and, in groups of three or more, of two people's; I also asked for the same splits with only the links to the hub.

The three checks I set up in advance passed: when both rates are even, the new formula matched the older backward-looking rule in all 14 algebraic checks (largest gap 1.1e-16); the whole-network score matched the uneven-rate formula in all 64 networks (largest gap 1.4e-15); and the measured backward-looking cost equalled the measured forward-looking cost divided by the extra factor, in all 64 one-person and 48 two-person cases (largest gaps 5.8e-16 and 1.1e-15).

The four main predictions held in every cell. The one-person backward-looking cost matched the formula in all 32 all-on networks (largest gap 2.2e-16), and the two-person cost matched in all 24 (largest gap 2.2e-16). Leaving out the links between people did not change the cost at all: the difference was exactly zero in every one of those 64 + 48 cases. And every all-off twin matched the same formula with the four rates flipped (32 one-person and 24 two-person; largest gaps 3.3e-16 and 5.6e-16).

A four-person example, at even mid-range rates (0.14 and 0.12), both twins: the whole-network score is 0.643851, the backward-looking cost of cutting one person is 0.227243, and the forward-looking cost is 0.403518. At a setting where both kinds of noise are uneven (0.08 / 0.23 for the hub, 0.05 / 0.26 for the people), the two twins are no longer the same: all-on, the backward-looking cost is 0.141956; all-off, it is 0.335117. Both match the formula.

No prediction was missed.

## What it means

The other side of these splits is not a second rule. It is the same change in odds, divided by a factor we already had. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, and only the two special cases where the one-person split is not free. I looked at probes at seven other settings before writing the predictions down (same pattern, not part of this grid).

Everything is in the study folder. The predictions were committed in `df7646e2` before the new cells ran.
