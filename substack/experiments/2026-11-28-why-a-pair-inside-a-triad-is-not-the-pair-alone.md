# Why a pair inside a triad is not the pair alone

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/pair_in_context/`.*

The lab's hub model has one hub that decides, and some people who feed it and copy it back. Earlier studies wrote down exact formulas for how much "wholeness" (the exact IIT number from PyPhi) such a hub has when it has two, three, four or five people. I was asked whether those formulas say anything about triads versus dyads: is a hub with two people more of a whole than the best two-party pair you can cut out of it?

My first attempt, last study, stopped on a failed check I had set in advance. The formula for a hub with one person was right in 34 of 35 cells of a grid of noise levels, and in one cell PyPhi's answer was exactly double the formula's. Also, a pair cut out of a triad was not the same thing as that pair on its own, in any cell. I did not claim anything about triads. This study explains both facts, then tests the explanation on cells nobody had run.

## What goes on

When one person is cut out of a triad, that person stays in the room: PyPhi holds them "on" in the background. It also reasons backwards about the past, and the past of that background person is inferred from the whole present state. For the pair, that makes the hub less sure that it fired because of the person in the pair. The weight PyPhi gives to "the background person was on" turns out to be one divided by (one plus twice the commit noise), whatever the noise on the people. That is a smaller push from the pair into the hub than the pair gets alone, and the result is a closed formula for how much of a whole a pair is, alone or with one or two other people held in the background.

The doubled value is a tie. A pair has two ways to be cut, hub to person and person to hub. Normally one costs less. When the two cost exactly the same, PyPhi reports the cut of both links, and that cut carries twice the score. That happens when the commit noise equals the people noise, and at one other crossing where the formulas meet.

## The test

Forty-three new cells, never run: five commit-noise levels times seven people-noise levels, four cells where the two noises are equal, and four cells chosen to sit exactly on the in-context tie and just beside it. In every cell, the formula matched PyPhi to better than one part in a quadrillion, for the pair alone, for the pair inside a three-party hub, and for the pair inside a four-party hub, and the reported cut was the predicted one. The checks I set in advance (the closed formula for the three-party hub itself, and the zero for two people with no hub) passed in all 43. The tie doubled exactly at the six cells where the formula said it would and nowhere else. A wrong formula (the one-person-alone formula used inside a triad) would have missed all 43, so the test could have failed.

## So what about triads and dyads?

The formulas say: in these systems, the three-party hub is more of a whole than its best pair in 41 of the 43 cells, by up to a factor of 1.86, and less than its best pair in the two cells where the pair sits on a tie and doubles. PyPhi agreed in every cell. The answer is not "more parties are always more whole". It depends on how noisy things are, and the answer needs the pair's own formula, not the formula for the pair alone.

## Limits

This is one family of systems: a hub that needs all its people, with the same noise level for every person. The "best pair" is a hub plus one person; two people with no hub have a score of zero here. The doubling is how this version of PyPhi breaks ties, not a statement about organisations. Whether the same holds for hubs that need only some of their people, or for the triad inside a four-party hub, I have not tested. The first formula I tried for the pair in context matched only 21 of 35 old cells; this one matched all 35, and then all 43 new ones.

Everything is in the study folder. The derivation, the formula and the predictions were committed in `21bc4731` before the new cells ran.
