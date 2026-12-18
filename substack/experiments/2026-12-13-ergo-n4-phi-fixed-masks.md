# The clue that hides tightness's link to resting points is touchiness, not the pairs

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_phi_fixed_masks/`*

Last time we found that tightness (how strongly a four-person setup is bound together) tracks the number of resting
points, states where nobody changes their answer, once two simple clues about the rules are held steady. The two
clues were touchiness (how often a small change flips an outcome) and the number of pairs who push on each other in
opposite directions. We did not know which one was hiding the link. So we held each steady on its own, using the
same 2,629 setups, and wrote down our guesses first.

## What we found

- **Touchiness alone does the hiding.** Holding only touchiness steady lifts tightness's link to resting points from
  0.04 to 0.09. The plausible range runs from 0.05 to 0.13. That is essentially the same as holding both clues steady (0.09),
  so the second clue adds nothing.
- **The pairs clue does not hide it.** Holding only the number of opposing pairs steady leaves the link at about
  0.00, lower than not holding anything steady (0.04). Part of the original link comes from differences between
  the opposing-pair groups themselves, which holding them steady removes. We did not work out which way that goes.
  We had expected the pairs clue to make no difference, so the guess was off there.
- **Three more clues change nothing.** Adding how many nodes have a one-sided rule, how lopsided the rules are, or how
  many nodes follow a "one input decides it" rule to the groups gives the same answer, within chance.
- **A caution.** Touchiness groups are not all alike: the link points the same way in 9 of 13 groups. That is
  just under the 70% we had set as the bar, so we count it as a miss.

## Why it matters

The part of tightness that predicts resting points is cleanly separable from touchiness, and touchiness is what
was hiding it. Next we want to split touchiness into its parts to see which part matters.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_phi_fixed_masks/FINDINGS.md).
