# Why a hub that needs only some of its people can lose one for free

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/spare_person_cut/`.*

An earlier experiment found that a hub which needs only some of its people has a whole-network score of zero, in the two uniform states, except for two special cases: when it needs everyone and everyone is on, and the mirror case, when it needs only one person and everyone is off. Another look, on the "everyone on" side, saw that a split of one person's links often costs nothing — and also that the split PyPhi, the open IIT 4.0 tool this lab uses as a harness, happens to report is not always that one-person split. I wanted the reason the cost is exactly zero, and to check it on splits I named in advance, in both states, including those two special cases where the one-person split should *not* be free.

## The idea, in plain words

Imagine a hub of four people that needs any three of them on in order to fire. If everyone is on, and I cut all the outgoing links of one person, the other three are still on. Three already meets the threshold, so the hub's next-step chances do not change. That split costs nothing.

If the hub needs all four, the same split *does* change the chances: the remaining three no longer suffice. The cost should be positive, and the whole-network score should be the ordinary formula we already have for a hub that needs everyone.

The same counting works when everyone is off, with the numbers flipped. Cutting s people leaves them unconstrained and leaves the others as they are. The split is free when everyone is on if the remaining people already meet the threshold (s is at most "how many the hub can spare"). It is free when everyone is off if even all the unconstrained people together still could not meet the threshold.

Whenever the one-person split is free, the whole-network score should be zero, because that split costs nothing. Whenever it is not, the score should be the ordinary formula, and the two special cases should match each other.

## The test

I wrote the predictions down before running the new cells. Sixteen new pairings of the two noise rates, none of which I had used in the earlier look. Groups of two, three, four, and five people, every threshold from "needs one" to "needs all," both uniform states: 448 networks. For each one I asked PyPhi for the whole-network score and for the cost of a named split of one person's outgoing links, and, in groups of three or more, of two people's.

The two checks I set up in advance passed in all 64 cells each: when the hub needs everyone and everyone is on, and when it needs only one person and everyone is off, the whole-network score matches the ordinary formula, to better than three parts in a thousand trillion.

The three main predictions held in every cell. The one-person split cost exactly zero in all 320 cases where the rule says it is free (the leftover was at most three parts in a hundred quadrillion), and was clearly positive in all 128 cases where the rule says it is not — the smallest of those was 0.030811, at the noisiest setting, in a five-person hub that needs everyone. The two-person split followed the same counting, 192 zeros and 192 positives (smallest positive 0.014398). The whole-network score was zero in all 320 free cases, and matched the ordinary formula in all 128 of the others.

A four-person example, at one mid-range setting (0.17 and 0.14): when the hub needs all four and everyone is on, the score is 0.484439 and cutting one person costs 0.331969. When it needs only two, both the one-person and the two-person splits cost nothing, and so does the whole. When it needs three, cutting one person is free (three remain), but cutting two is not: that two-person split costs 0.145175. The "needs one, everyone off" numbers are the exact mirror of "needs all, everyone on."

No prediction was missed.

## What it means

The zeros are not a quirk of which split the tool happens to list first. They follow from a simple count: after you cut some people's links, do the others still settle the threshold, or can the cut people still not settle it? If yes, that split costs nothing, and the whole-network score is zero. If no, the score is the formula we already had for the two special cases. That is a fact about this tool's score for these networks, not a fact about organisations.

## Limits

I only tested the two uniform states, with the same noise for every person. I looked at eighteen networks at one other setting, and a few noisier probes, before writing the predictions down (same pattern, not part of this grid). I do not have a formula for *how much* a non-free one-person split costs, only that it is not zero; the whole-network score in the special cases comes from a different split. Mixed states and uneven noise are not in this test.

Everything is in the study folder. The predictions were committed in `8b00db04` before the new cells ran.
