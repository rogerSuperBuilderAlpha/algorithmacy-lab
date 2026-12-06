# A triad inside a bigger hub

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/triad_in_context/`.*

Last time I found an exact formula for how much of a whole a pair is when it is taken out of a bigger hub, with the other people held "on" in the background. The next question: does the same idea work for bigger groups? A hub with two people inside a hub with three, or four? And what about when more people are held in the background?

## The idea, in plain words

When PyPhi looks at a piece of a bigger system, it guesses the past of the people it has left out from the whole present state. For the hub, that guess blurs its link to the people inside the piece: the more people left in the background, the less sure the hub is that it fired because of the people in the piece. The blur depends on the commit noise and on how many people are inside and outside, and not on how noisy the people are. The looking-backward side gets weaker. The looking-forward side does not change, because the background people are simply held on.

With that one change, the formulas for a whole hub give the numbers for a piece of one.

## The test

I wrote the formula and all its predictions down before running anything, on 35 new combinations of noise levels. Four kinds of pieces: two people plus the hub inside a hub with three people, two people plus the hub inside a hub with four, three plus the hub inside four, and one plus the hub inside four. For each piece I predicted the score, which cut PyPhi would report, and the two numbers behind the score (the looking-backward value and the looking-forward value).

All of it matched, in all 35 cells, to better than one part in a thousand trillion. The two checks I set up in advance also passed: three people with the hub held on score zero, and the whole-hub formulas match PyPhi for two, three and four people.

## One of my predictions was wrong

I also predicted that using the old whole-hub formula for a piece would fail in at least 30 cells out of 35 for every kind of piece. It failed in 22, 26 and 24 cells for the first three kinds and in all 35 for the fourth, so that bar was missed for three of the four. Afterwards I found the reason: the old formula is still right exactly in the cells where the looking-forward value is the smaller of the two, because that side is unchanged. I had set the bar without counting those cells. That was my error and the new formula is not affected, but the bar was missed as written, and this post says so.

## What this is good for

It gives a way to compare a whole hub with its parts, including the parts of parts, in closed form: the next study asks whether four people with a hub are more of a whole than the best three.

## Limits

One family of systems: a hub that needs all its people, with the same noise for every person, and a state where everyone is on. The law was checked for groups of one to three people inside hubs of up to four people. Ties between the two cut families were not exercised here. I had checked one of the four cases (two people in three) on old cells before writing the formula down, so that case counts as exploration, though the new cells are fresh for all four.

Everything is in the study folder. The formula and predictions were committed in `6e0329ff` before the new cells ran.
