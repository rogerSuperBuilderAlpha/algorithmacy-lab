# The cause side of a parity coordinator, with both kinds of error, matched in all 60 new cases

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/parity_cause_law/`.*

A parity coordinator says yes when an odd number of people said yes, and the people copy what it says. I had a formula for the "cause side" of its integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) when both the coordinator and the people make mistakes, but it failed once the people's mistake rate got high. For the all-yes coordinator, a two-part rule had fixed exactly this problem. So I borrowed that rule for the parity coordinator, wrote six predictions for 60 new cases, committed them, and ran them.

## What happened

All six held, and none missed.

- **The new formula.** The cause value is the smaller of two cut values divided by a normalising factor. It matched PyPhi in 60 of 60 cases, to at most 2.2e-16. Examples: three nodes, coordinator error 0.04 and people error 0.10: 0.446222. Four nodes, 0.12 and 0.35: 0.155197. Six nodes, 0.12 and 0.25: 0.044673.
- **Both sides of the switch.** In 40 cases the cheaper cut is the one on the people's links; in 20 it is the one on the coordinator's links. The formula held on both sides (40 of 40 and 20 of 20). For five nodes, 0.25 and 0.47, the cause value is 0.019478 and the effect value is 0.019899.
- **The old formula was worse where it differed.** In the 24 cases where the old and new formulas give different numbers, the new one was closer to PyPhi in all 24.
- **The effect side** matched the earlier two-cut rule in 60 of 60, and the whole system's Φ equals the cause value in 60 of 60.
- **Cause is below effect** in every case (60 of 60); the smallest gap is 0.000127, at people error 0.47.
- **The past that explains the present** is the coordinator on and an odd number of people on, in 60 of 60 cases.

## Limits

I borrowed the structure from the all-yes case by analogy; I did not derive it from PyPhi's internals. Only parity coordinators with 2 to 5 people, the all-yes present state, people error below 0.5, and I did not test which cut PyPhi returns (many cuts can tie, as the last post showed).
