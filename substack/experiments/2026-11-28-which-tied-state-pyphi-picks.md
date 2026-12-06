# Which tied state PyPhi picks, and why it looks arbitrary

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/specified_state_ties/`.*

The last study found something awkward. PyPhi, the exact IIT 4.0 code the lab uses, first picks the past and next states that its system is "about". In a lot of cases two or more states are exactly equally informative, and PyPhi's own documentation says such ties are broken arbitrarily. My guess at its pick was wrong often enough that my score prediction failed in 43 of 412 tied cases.

This time I read the code instead of guessing. PyPhi works out a number for every state, finds the largest, keeps every state whose number is exactly equal to that largest, and takes the first one in a fixed order where the first person varies fastest (the states go 0000, 1000, 0100, 1100 and so on). "Exactly equal" matters. Two states that are equal on paper can differ in the very last digit of the computer's arithmetic, and then the one with the larger last digit wins, however tiny the difference. I wrote that down, committed 384 predictions for new noise levels and group sizes, and ran PyPhi.

## What happened

Five of six predictions held. One failed as I wrote it.

- **The rule is exactly right.** PyPhi's pick matched "the first state, in that order, among those whose number equals the largest" in all 768 checks (cause and effect in 384 cases), using PyPhi's own numbers.
- **My simple version mostly works.** Taking the first state in that order among those tied on paper matched PyPhi's pick in 269 of the 324 cases with a tie (83%). I had said at least 80%.
- **The misses are rounding.** In 55 cases the computer's numbers split a tie on paper by a hair, at most 0.0000000000000019, and PyPhi took the larger one. Every miss was one of these splits, and the rest of the tied cases were never split.
- **The prediction that failed.** I said that in those 55 cases PyPhi's own tie list would have one member. It had several in 40 of them, because rounding splits the tied states into groups, not into one winner and the rest. That part of the hypothesis was refuted, 15 of 55.
- **It did not change the answer here.** The whole system's score matched my prediction in all 384 cases, and the weakest cut matched in all 329 cases where the pick was right. In the earlier study, with my worse pick rule, 43 of 412 tied cases changed the score. All 55 misses happened with two or four people.

## Limits

Only the coordinator that counts yeses, two to five people, four noise settings. I did not try to predict which way the rounding falls; that would mean copying PyPhi's arithmetic step by step. I read the tie code before making the predictions, and ran the two-case quick check once before the full run.
