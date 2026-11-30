# When the two kinds of noise are uneven, the same formula still works

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/asymmetric_noise_law/`.*

An earlier experiment gave a closed formula for the whole-network score of a hub that needs all its people, when everyone is on, and for the mirror case, when the hub needs only one person and everyone is off. That formula assumed a 0 flipping to a 1 is as likely as the reverse. A later experiment showed that a one-person split costs nothing — and the whole-network score is zero — whenever the hub can spare that person. I wanted to know whether both results still hold when the two directions of noise have different chances.

## The idea, in plain words

When PyPhi, the open IIT 4.0 tool this lab uses as a harness, cuts a link, it replaces that source with a fair coin, and then the receiver's own noise still applies. So if you cut the link from the hub to a person, the chance that person is on is not always one half. It is the average of "what happens if the coin says the hub is on" and "what happens if the coin says the hub is off."

Call those two people-noise chances 0.08 and 0.25: if the hub is on, the person is on with chance 0.92; if the hub is off, the person is on with chance 0.25. After a fair coin and then that channel, the chance the person is on is (0.92 + 0.25) / 2 = 0.585, not 0.5. That one number is the only new ingredient in the old formula. When the two directions are equal, it is exactly one half, and you get the old formula back.

The "everyone off, needs one" case is the same formula with the four rates flipped. The free-split rule does not use the rates at all: if the hub can spare a person, that split still costs nothing, and the whole-network score is still zero.

## The test

I wrote the predictions down before running the new cells. Eight new settings of the four rates, none of which I had used in the earlier look: two where the two directions are equal (as a check against the old formula), and six where the commit side, the people side, or both, are uneven, each with its flip. Groups of two, three, four, and five people: the "needs everyone, all on" network, its "needs one, all off" twin, and the "can spare one, all on" zero. Ninety-six networks in all.

The two checks I set up in advance passed in all eight symmetric cells: the new formula, the old formula, and the observed score agree, to better than one part in a thousand trillion.

The four main predictions held in every cell. In all 32 "needs everyone, all on" networks, the score matched the new formula (largest gap 4.4e-16), and the cheaper split was the one the formula named: in 29 cases the people's links to the hub, and in 3 cases the hub's links to the people. In all 32 twins, the score matched the same formula with the rates flipped (largest gap 1.9e-15). Which side of the split was tighter also matched, in all 64 of those networks (largest gap 7.1e-15). And in all 32 "can spare one" networks, the whole-network score was exactly zero.

A three-person example. When both directions are equal (0.11 and 0.13), the score is 1.122531, and the two twins match, as they should. When both sides are uneven (0.07 and 0.24 on the hub, 0.08 and 0.25 on the people), the "needs everyone, all on" score is 0.527900, but the all-off twin is 0.731712 — not the same number, because the two directions are not equal. That twin equals the "all on" score of the flipped rates, which is what the formula says. When only the people side is uneven (0.08 and 0.25), the three-person "all on" score is 1.029958, and this time the cheaper split is the hub's links to the people. That is one of the three cases where that family wins, and it is exactly where the new "0.585, not 0.5" term makes that split cheaper.

The smallest twin score on the grid was 0.109030, at five people and the noisier of the two equal-rate settings. The largest was 1.153316, at four people with uneven commit rates.

No prediction was missed.

## What it means

The old formula was not glued to the assumption that the two directions of noise are equal. Once you use the chance a person is on after a fair-coin cut — which is one half only when the two people-rates are equal — the same derivation covers the uneven case, the 0/1 twin, and the "can spare one" zeros. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, in groups of two to five people, and I only checked the free-split zeros in the "can spare one, everyone on" case, not a full re-run of every named split under uneven rates. I looked at probes at six other settings before writing the predictions down (the first version of the formula missed there, and the version with the 0.585-style term fixed it; those probes are not part of this grid). I do not have a formula for *how much* a non-free one-person split costs, only that the whole-network score in the two special cases is this formula.

Everything is in the study folder. The predictions were committed in `299c157e` before the new cells ran.
