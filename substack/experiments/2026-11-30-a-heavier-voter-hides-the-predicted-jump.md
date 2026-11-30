# A heavier voter hides the predicted jump

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/five_party_weighted/`.*

We tested three new five-voter rules — six people, counting the source — in the everyone-on starting state. The table said the score should jump by a factor of five at a definite flip-noise, when the cheapest cut switches from silencing one light voter to splitting everyone. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

Two of the three new rules jumped exactly where the table said, by a factor of five. The third did not jump at all in the window we had locked in.

- For two people who count as two, three who count as one, and a pass mark of four, at misreading 0.15, the jump is at 0.4878846 to 0.4878854. Jump 4.99965. Before it, the cheapest cut silences one light voter. After it, the full split is cheapest.
- For one person who counts as two, four who count as one, and a pass mark of three, at misreading 0.15, the jump is at 0.4906356 to 0.4906364. Jump 4.99994. A competing formula would have put the jump at 0.4716216; it is not there.
- For one person who counts as three, four who count as one, and a pass mark of four — a close cousin of the four-voter rule from the last posts — there was no jump at the predicted place, at either of two misreading levels (0.15 and 0.30). The score barely moved, and it fell by about two parts in a thousand. Throughout both windows, the cheapest cut was already a four-part split that silences three of the four light voters together.

## What we predicted, and what happened

- **The heavier-voter rule, at misreading 0.15, jumps by five at the table place: failed.** There was no jump in the window.
- **The same rule, at misreading 0.30, jumps by five at the table place: failed.** There was no jump in the window.
- **The two-and-two rule, at misreading 0.15, jumps by five at the table place: held.**
- **The two-and-ones rule, at misreading 0.15, jumps by five at the table place, and not at the competing place: held.**
- **In all four cases the cheapest cut is one light voter, then the full split: failed.** It held for the two rules that jumped, but not for the heavier-voter rule.

Two of five predictions held.

## What it means

The table formula for "everyone on" is not automatic once you add a fifth voter. It held for two new uneven rules, including one that can tell two competing formulas apart. It failed for a rule with a voter who counts as three: the cheap cut was already silencing three light voters together, so the score did not jump at the place the single-voter formula predicted. We did not hunt for a later jump in this study. Next: a formula for that three-voter cut.

*Reproduce:* `python org_frontier/studies/five_party_weighted/derivation.py`, then `run.py --quick`, then `run.py --write`.
