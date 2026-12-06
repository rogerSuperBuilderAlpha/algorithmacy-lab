# Why the odd fraction, and why that odd starting state

*Four of five predictions held. The one that failed was a claim I should have known was already wrong.*

## The question

Last time we measured how sharply one side of a group's score is focused in two setups, and found fractions of 1/4, 1/11 and 1/26 for groups of 3, 4 and 5 parts. We also saw that in one of the two setups the
"best explanation of the past" the software picks starts with two switches on and the rest off. We could fit the fractions but not explain them. Why those numbers, and why that state?

## What we ran

I read how PyPhi works that fraction out and wrote down an explanation before running anything new. Look at the past states that could have led to today's state. Some are impossible, because some part would
have been forced to a different value. In both setups exactly (parts + 1) states are impossible, and every other past state is equally likely. With n parts that leaves 2^n − n − 1 possible states, so each gets
1/(2^n − n − 1). Because they all tie, the software takes the first one in its own order. For the "everything is on" setup that first state is two switches on and the rest off.

I predicted 1/57 for 6 parts and 1/120 for 7 parts, which we had never run, and checked the explanation against every cut for the 6-part groups (7,896 cuts) and the 7-part groups (61,888 cuts).
The score, as always, is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.

## What we found

- The picture of impossible and possible past states matches exactly for 3 to 7 parts, in both setups.
- The fractions are exactly 1/57 and 1/120 for the new sizes, the same in every cut we ran.
- The picked state is all-off in one setup and "two on, rest off" in the other, as predicted, for every size.
- One prediction failed. I had written that one side of the score would equal the other side in the all-off setup. It does not: it matched only where both are 0, which is 851 of 7,896 cuts at 6 parts. The earlier study
  had already shown this, so that clause should never have been in the predictions.
- After the run we looked at it more closely (flagged as after-the-fact): the focused side is never larger than the other side, and its largest value shrinks with size: 0.311, 0.070, 0.018, 0.005 for 3 to 6 parts.

## What it means

The odd fraction is simply "one over the number of past states that are not ruled out". That only explains these two fully wired setups with matching rules; other wirings are not checked.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cause_selectivity_derivation/`](../../org_frontier/studies/cause_selectivity_derivation/), with the predictions in `hypotheses.md` and the numbers in `results/`.
