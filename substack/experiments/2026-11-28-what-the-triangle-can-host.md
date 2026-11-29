# What the triangle can host

*All three predictions held.*

## The question

I tried to add a listener that fires when exactly one of its two inputs is on, and the tool refused: in the all-on state that system cannot happen. That raised a plain question: which listener rules can this
setup host at all, and does the price rule we found still give the right answer for each one?

## What we ran

I wrote down a rule from the wiring before running anything: the all-on state can happen exactly when the listener's rule gives "on" if both its inputs are on. That splits the 16 possible two-input rules into 8 and 8.
Then I scored the seven usable non-trivial rules, three copies of each, over every possible way of cutting the system. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware. The first sign of the problem was seen before the predictions were written, and the notes say so.

## What we found

- The all-on state can happen for exactly the 8 rules that say "on" for two "on" inputs, and for none of the other 8, as predicted.
- Whole score: 3.0 for "needs both", "agree", "copy the platform" and "copy A"; 1.245 for "needs either" and the two "either, or the other is off" rules. These are exactly three times the price from our rule.
- In every case the cheapest cut set off all three listeners and nothing else.
- Not predicted: the number of cuts tied at the lowest value was 7 for some rules and 17 for others.

## What it means

The price rule works for every rule that the all-on state allows, including rules that listen to only one thing. The rules it cannot reach, like "exactly one on", would have to be studied in some other state.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listener_rule_sweep/`](../../org_frontier/studies/listener_rule_sweep/), with the predictions in `hypotheses.md` and the numbers in `results/`.
