# The straight line fails at two voters: the switch is at 0.409, not 0.402

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/or2_switch_test/`.*

In groups where any one voter's yes is enough, there is a level of reading noise past which the group's strongest state changes: below it the quiet state (everyone at 0) is strongest, above it a different one is. Last time we noticed, after the fact, that one divided by that level rises in a nearly straight line with the number of voters, and the line said two voters should switch at about 0.402. A line fitted to results is only a guess until it meets results it has not seen. So we wrote down predictions for two voters first, then ran them. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

The line is wrong. For two voters the quiet state is still the strongest at every level we predicted around, right up to our last grid point at 0.408. The switch is just above that, at about 0.409062.

## What we predicted, and what happened

- **The switch at 0.403: refuted.** At 0.403 the quiet state was still strongest (score 0.182341), and so it was all the way to 0.408 (0.170794).
- **The gap to three voters between 0.040 and 0.048: refuted.** Since the switch is above 0.408, the gap to three voters (0.358) is more than 0.050.
- **The gaps keep shrinking as voters are added: held.** The gap to three voters is more than 0.050, bigger than the 0.037 between three and four voters.
- **A sudden drop at the switch for two voters, no coming back, and the two-state shortcut: not tested.** They needed a switch on our grid, and there was none.
- **One voter at about 0.4606: refuted.** With one voter there is no switch at all, because all four states have exactly the same score at every level we tried (for example 0.0677588335761998 at 0.455). The question does not apply.

Of seven predictions, one held, three were refuted, and three could not be tested.

## What we saw only after the run (post-hoc, not scored)

We looked just beyond our grid. At 0.409 the quiet state scores 0.168514; at 0.4095 it scores −0.132572. Narrowing down gives a switch between 0.4090622 and 0.4090623. For three voters the same method gives 0.357990.

Now the one-over-the-level numbers rise by 0.349, then 0.322, then 0.309, then 0.307 for each added voter. They shrink and may level off, so the straight line was a coincidence of the four points it was fitted to. We do not have a replacement.

Also, for two voters the picture is a mirror image around 0.5: the quiet state's score at 0.51 equals the target state's score at 0.49 (0.007092 for both). We do not know why.

## What it means

A fitted line failed its first real test, by 0.007, and the post-hoc follow-up also showed our grid stopped 0.001 short of the answer. The switch points are real and exact, but we still have no rule that predicts them.

*Reproduce:* `python org_frontier/studies/or2_switch_test/run.py --quick`, then `run.py --write` and `python -m org_frontier.studies.or2_switch_test.posthoc --write`.
