# Reading the price tags

*All four predictions held.*

## The question

We explained a listener's price as the cheaper of two ways of cutting it off, but we only checked the total scores, not the individual cuts. If the explanation is right, we should be able to read those two prices directly,
one cut at a time, and see 1 for one way and a number set by the listener's rule for the other.

## What we ran

For seven listeners across two systems (rules "needs both", "needs either", "agree", "needs any of three", and the one that copies A) I picked out the three ways of cutting a single listener off: cut only what it sends, cut only what it hears, or cut both. I scored each directly. The score is
integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware. Predictions were written down first. Some of them could already be seen in earlier tables, and the notes say which; the "agree" rule and the three-input rule were new.

## What we found

- Cutting only what a listener sends costs exactly 1 for all seven listeners, whatever its rule.
- Cutting only what it hears costs 2 for "needs both", 0.415 for "needs either", 1 for "agree", 0.193 for "needs any of three" and 1 for the copy.
- Cutting both costs exactly the sum of the two, every time.
- There is exactly one such cut of each kind per listener, and the two sides of the score are equal in every case.

## What it means

The explanation holds step by step: a listener's price is the smaller of 1 and the cost of cutting what it hears. This is for single listeners with the all-on state and "needs both" platforms. A different rule on the platforms would change the first number, and that is a test for later.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listener_cut_values/`](../../org_frontier/studies/listener_cut_values/), with the predictions in `hypotheses.md` and the numbers in `results/`.
