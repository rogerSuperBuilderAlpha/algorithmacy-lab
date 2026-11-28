# Why the copy listener adds one, or nothing

*Three of four predictions held. The one that failed was about wording, and I say how below.*

## The question

Last time a fourth listener that simply copies A added exactly 1 to the group's score when the other listeners used the "needs both" rule, and added nothing when they used the "needs either" rule. We had no reason for that.
This time I looked at which cuts actually decide the score, by scoring every possible cut: about 61,900 for seven parts and about 510,300 for eight.

## What we ran

For each of four systems (three listeners with either rule, with and without the copying listener) we scored every cut, kept the weakest ones, and looked at what they cut. The score is integrated information Φ
(IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware. Predictions were written down first. They were guesses, not derivations.

## What we found

- Scoring every cut gives back the earlier numbers exactly: 3 and 1.245112 without the copying listener, 4 and 1.245112 with it.
- Several cuts tie for weakest: 7 in three of the systems, 17 in the "needs both" system with the copying listener.
- My guess that the "needs either" cut would leave the copying listener alone failed as I wrote it, because its list of cut links mentions the listener. Checked afterwards, none of the listener's real connections are cut.
- After the run (flagged as after-the-fact), the picture is this. The weakest cuts each cut off a set of listeners. Each listener costs 1 to cut off, for 7 cut links, in the "needs both" system, and that is true for all four listeners including the copy. In the "needs either" system the three ordinary listeners are cheaper
  (0.415 each), and the copy still costs 1, so it never joins the weakest cuts. PyPhi reports the biggest of the tied cuts, which cuts off every cheapest listener: the sum. That gives 4 with the copy in one system and 1.245 with it left out in the other.

## What it means

The "fixed amount per listener" is really "the number of listeners that are as cheap to cut off as the cheapest one". That reading fits all four systems, but it was found after the run and rests on only four systems. Testing it on new mixes of rules is next.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/a_copy_listener_cuts/`](../../org_frontier/studies/a_copy_listener_cuts/), with the predictions in `hypotheses.md` and the numbers in `results/`.
