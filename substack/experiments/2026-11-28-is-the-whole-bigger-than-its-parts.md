# Is the whole bigger than its parts?

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/whole_vs_parts/`.*

A "hub" here is a small made-up network: one node that fires only when all of its people fired, and the people each look back at the hub. PyPhi gives each group of nodes a score for how much it is more than the sum of its parts. Add another person and you might expect the score to go up. This study asks whether it does: is a hub with four people always a bigger whole than its best group of three, and a hub with five than its best group of four?

## The idea, in plain words

The last two studies found exact formulas for every group inside a hub: the whole hub, a group taken out of a bigger hub, and a group of people without the hub (which scores zero). With those I could write down, for every pair, triad, tetrad and whole, what score PyPhi would give, and so which of them is the biggest, before running anything.

## The test

I fixed a grid of 42 new combinations of commit noise and people noise, wrote down all the predictions (the scores, which group wins, and whether the whole beats its best part), and committed them. Then I ran PyPhi on every group of two or more nodes: 11 groups for the four-party hub and 26 for the five-party hub, in each of the 42 cells.

The two checks I set up in advance passed: every group of people without the hub scored exactly zero (630 of 630), and the whole-hub formulas matched PyPhi (42 of 42 for each size). All four predictions held in all cells, with every score within a few parts in a thousand trillion of the formula, and every prediction of which group is the biggest right (84 of 84).

## What it found

No, the whole is not always bigger.
- The four-party hub is above its best group of three in 37 of 42 cells and below it in 5. All five are at the noisiest setting for the people (0.40).
- The five-party hub is above its best group of four in 34 of 42 cells and below it in 8, all at the two noisiest people settings (0.30 and 0.40).
- One example from the four-party hub, with commit noise 0.09 and people noise 0.40: pairs score 0.1379, groups of three score 0.1723, and the whole scores 0.1551. The middle size wins.
- Wherever the people are less noisy (0.22 or lower), the whole is the biggest in every cell, for both sizes.

The pattern above is something I read off the numbers after the run; the counts themselves were predicted.

## One correction

My hypotheses file says the four-party hub has five groups made only of people; the right number is four (three pairs and the triple). The bar was written as "all of them", and it was met.

## Limits

One family of systems: a hub that needs all its people, the same noise for every person, everyone on. Hubs with a lower threshold, other states, and more than four people are not tested. Nothing was fitted; the formulas came from the earlier studies.

Everything is in the study folder. The predictions were committed in `935e7470` before the new cells ran.
