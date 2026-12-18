# The tipping point from other starting states: two of three have none

*13 December 2026 · from the lab's study [`onset_other_states`](../../org_frontier/studies/onset_other_states/)*

The lab's earlier studies found the noise level where a group's score turns negative, but only when the group starts with everyone at 0. This study asks what happens from other starting
conditions: everyone at 1, the coordinator at 1 with all voters at 0, and the coordinator at 0 with all voters at 1.

## What we worked out first

What the group's next state looks like depends only on the voters. What the group's past looks like depends only on the coordinator. From that, three predictions, written down before any run:

- **Everyone at 1: no tipping point.** The voters' reading stays strong enough at every noise level below one half, so the group never switches the way it does from all 0.
- **Coordinator at 0, voters at 1: no tipping point either,** for the same reason.
- **Coordinator at 1, voters at 0: the very same tipping point as when everyone starts at 0,** because the voters are all that matter for it.

## What we found

We checked 13 voting rules with up to five voters against PyPhi, at noise levels just either side of each tipping point and at three others.

- **All three predictions held for all 13 rules.** PyPhi names the same states and the same amounts of information as our formulas, at all 195 test points, to 12 decimal places. From all 1s and from coordinator 0 / voters 1 the score stays positive at every point tested,
  and from coordinator 1 / voters 0 it turns negative exactly at the old tipping point.
- **The cheapest cut, as predicted, in most cases.** From the two states with no tipping point, the cheapest cut isolates voters one by one (or an interchangeable group). Above the tipping point, in the third state, it is the same cut as before: cut all voters' links into the coordinator, giving the same score as from all 0.
  Below the tipping point that third state scores exactly what the all-1 state scores, at all 26 points tested.
- **One prediction failed, and we corrected it afterwards.** We had proposed a cheaper kind of cut for the negative scores that PyPhi does not actually have: cutting only some voters' links into the coordinator also cuts those voters off from the other voters. The prediction missed at 14 of 120 points, all of them above the tipping point.
  With the corrected kind of cut, the prediction matches PyPhi at all 120. That second version was fitted after the miss, so it counts as a correction, not a success of the original prediction.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`.*
