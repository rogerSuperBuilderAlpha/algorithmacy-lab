# When the voters disagree, the system has no past, and the computer refuses to score it

*13 December 2026 · from the lab's study [`disagreeing_voter_states`](../../org_frontier/studies/disagreeing_voter_states/)*

In our voting setup the coordinator reads the voters through noise, and every voter then copies the coordinator. The earlier studies started the system with all voters equal. This one asks: what if the voters disagree, for example coordinator 0, voters 1, 0, 0?

## What we worked out first

The noise is in how the coordinator reads the voters. The voters copy the coordinator exactly, with no noise. So whatever happened a moment ago, the next voters are all equal. A state where they differ **cannot be reached from anywhere**. Its probability is not small, it is exactly zero, at every noise level.
That means such a state has no cause for the score to be built on. We predicted the computer would refuse to score it.

## What we found, across 8 voting rules and 168 such states

- **The computer refuses.** At all 564 points PyPhi stops with an error that the state cannot be reached. We had predicted it would refuse only while a safety option was on. It also refuses with the option off, because a second check inside it fails. That prediction was wrong.
- **The probability really is zero.** At every point tested, the chance of arriving at such a state is exactly 0.0, and exactly four states can be reached: the ones where the voters agree.
- **To look inside, we removed that check** (a labelled test, not what PyPhi does). Then the "what the group says next" side behaves as in the earlier studies, and it has a tipping point only when the voters' pattern would not make the rule say yes: 15 of 84 voter patterns. The "where did it come from" side is empty, the score is zero, and the default analysis says so.
- **One more prediction failed.** We predicted that, with the quick exit switched off, PyPhi would report a negative score, because some cuts do have a negative score (232 of 232 points; our list of cuts agreed with PyPhi's own value for every cut it computed). PyPhi reports exactly 0 instead, because it stops at the first cut whose score is 0, before it reaches the negative one. We found that after seeing the failure and then confirmed it on all 232 points, so it is a correction, not a success of the original prediction.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`.*
