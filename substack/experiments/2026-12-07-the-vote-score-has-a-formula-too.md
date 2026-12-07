# The vote score has a formula too

*For majority votes, our score comes from cutting off a single voter. We wrote down a formula for
one half of that cut, and it matched exactly. Then we spotted something we had not predicted: the
other half is the first half divided by a whole number.*

## The question

Our score looks at what a group is set up to do next and at what led to where it is now. It reports
the cheapest way of cutting the group on whichever side is weaker. Our last study showed that for
votes like "act if at least two of three say yes", the cheapest cut is to stop listening to one
voter. Here we tried to write down the score for that cut.

## What we found

**All three predictions held.**

- The "what happens next" part matched our formula to nine decimal places, in all nine votes.
- The score always came from the other side, "what led here", and that side was always smaller.
- For five-person votes, the cheapest cut was again one voter.

**Something we did not predict:** the "what led here" part was always the "what happens next" part
divided by a whole number. That number is simply how many ways the voters could vote and still fall
short of the threshold. For two of three, there are 4 such ways: nobody says yes, or exactly one of the three does. For
three of four, there are 11. The match is exact to the last digit the computer keeps.

## Why it matters

If the pattern holds, the score for any of these votes can be written down without running the
program. Because we spotted the pattern after the fact, we will test it on new cases before relying
on it.

## Limits

Votes of three to five people, one or two noise levels each, the quiet moment only.

*Study: [`org_frontier/studies/single_voter_cut/`](../../org_frontier/studies/single_voter_cut/). Numbers come from `results/run_output.txt` there.*
