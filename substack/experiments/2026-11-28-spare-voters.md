# A formula that worked for "all yes" failed for majority and "any yes" coordinators: whole Φ was zero in all 94 cases

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/threshold_hub_laws/`.*

For a coordinator that says yes only when every person said yes, I found formulas for integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) when errors happen at two places: the coordinator's own report and each person's copy of it. I wondered whether the same formulas work when the coordinator says yes if at least k of the people said yes: "any yes" (k = 1), majority, and so on. I rewrote the formulas for that case, wrote down a number for every one of 94 cases, committed them, and then ran them.

## What happened

Mostly refuted.

- I predicted a positive Φ in every case. PyPhi found Φ = 0 in all 94 (at most 2e-17), across nine rules with three to five people, coordinator error 0.05 and 0.15, and people error 0.02 to 0.49. For "any yes" with three people, coordinator error 0.05 and people error 0.02, I predicted an effect-side value of 0.162588 and got 0.
- The two cuts I named still have exactly the values I predicted: 44 of 44 values matched in the 22 cases I checked separately. They are just never the cheapest cut.
- My formula for the cause side held in only 19 of 94 cases, all for the two rules where exactly half of the people-states make the coordinator say yes (three people needing two, five people needing three). It failed for the other seven rules.
- The likely past state PyPhi picked for the cause side was never all-yes. It was the coordinator on plus exactly k people on, in all 94 cases.

As a check on my code, a coordinator needing both of two people reproduced the stored values (1.155438 and 1.174225), so the zeros are not a bug in the setup.

## What I think is going on (after the fact, not tested)

In every case where more people are present than the threshold needs, the cheapest cut was cutting a single person's outgoing links, in 68 of the 68 cases with k at least 2, and it costs nothing: with everyone saying yes, the others alone already reach the threshold, so that person is spare. For "any yes" the cheapest cut involved two to four nodes. This is my reading of the pattern and the next study will test it on rules I have not run.

## Limits

Up to five people, the all-yes state only. This says nothing about other states of the same coordinators.
