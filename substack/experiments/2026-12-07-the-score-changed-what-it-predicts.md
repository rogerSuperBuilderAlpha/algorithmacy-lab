# The score changed what it predicts

*We finally found why our score flips from positive to negative all at once. The group does not
change. The score changes which next moment it treats as the group's prediction.*

## The question

Part of our score works by asking: "Given where the group is now, what is it most strongly set up
to do next?" It then measures how much that prediction depends on the group working as a whole.

For a coordinator who acts if anyone says yes, the score of the quiet moment flipped sign at a
certain noise level. Two earlier tests ruled out the easy explanations. We guessed the answer was
in that "most strongly set up to do next" step.

## What we found

**All three predictions held.**

- **The predicted next moment changes at the flip.** Below the flip, the score treats "everyone
  stays quiet" as the group's next moment. Above it, the score switches to "the coordinator acts,
  everyone else stays quiet". This happens for groups of two, three and four.
- **Only the forward-looking side changes.** The score's view of what led to the quiet moment stays
  the same.
- **The strength of the prediction does not jump.** At the flip, both candidate next moments are
  equally strong (to within two parts in ten million). Above it, the second one wins by a hair.

Because every part of the score is measured against that chosen next moment, all of them jump
together when it changes. Why the new choice gives a negative value is not yet shown.

## Why it matters

The score can jump sharply because of a near-tie between two possible predictions, with no real
change in the group. Anyone comparing scores near such a tie should check which prediction the
score used.

## Limits

Groups of two to four, one rule, the quiet moment only. We did not show in detail why the new
prediction gives a negative value.

*Study: [`org_frontier/studies/specified_state_flip/`](../../org_frontier/studies/specified_state_flip/). Numbers come from `results/run_output.txt` there.*
