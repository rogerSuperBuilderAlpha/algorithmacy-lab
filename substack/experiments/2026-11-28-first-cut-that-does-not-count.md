# PyPhi stops at the first cut that does not count, so its answer depends on the order of its list

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/system_phi_any_state/`.*

Until now every study in this stream looked at one starting situation: everybody says yes. This time I looked at all of them. For a coordinator who says yes when at least k people said yes, with noise on the coordinator and on each person, I took every possible present state (who said yes and who said no, and what the coordinator said) and asked PyPhi, the exact IIT 4.0 code the lab uses, for the whole system's score and for the cut it names as the weakest point.

Two facts about PyPhi, both read from its source before I ran anything, did the predicting. First, it does not analyse the state you give it. It analyses the past and next states that the system itself picks as the most informative, and those can differ from the present state. Second, it goes down its list of cuts in a fixed order and stops at the first cut whose score is not above zero. It then reports the best cut among those it has looked at so far, which is not necessarily the best cut overall. I wrote both rules into a short program, with no PyPhi score in it, and committed 512 predictions before the run.

## What happened

Five of the six predictions held. One was refuted by a hair.

- **In the 100 cases where the system's two picked states are unambiguous, everything matched.** The picked states, the system's score and the reported cut were right in 100 of 100, including 22 cases where the score is negative (a negative score means the picked state is less likely with the system intact than with a link cut).
- **The early stop is real.** In 64 cases I predicted PyPhi would stop at a cut that is not the best one. In all 64, when I evaluated every cut myself, a better one existed. Example: three people, need all three, coordinator error 0.07, people error 0.20, present state coordinator yes and people yes/no/yes. PyPhi reports -0.337344 (a score per cut cell of -0.084336). The lowest over all cuts is -0.230872 per cell, a raw score of -0.692616. For the state coordinator yes, people no/yes/yes, PyPhi reports exactly 0 while the true lowest is -0.230872.
- **Positive scores are rare.** Across all 512 PyPhi runs: 272 negative, 224 exactly zero, 16 positive. The positive ones are the states that are their own picked states: everybody on when all are needed (0.968612 for three people, 1.033186 for four), or everybody off when one is enough.
- **Mirror states give the same score.** Flip every yes to no, and change the number needed from k to one more than the people minus k: the score is unchanged in 100 of 100 cases.
- **Where my prediction failed.** In the other 412 cases two states are tied for most informative, and PyPhi says it breaks such ties arbitrarily. I guessed the first state in a fixed order and hoped for 90% right. I got 369 of 412, which is 89.6%, so that prediction is refuted.

## After the run (labelled as such)

PyPhi's choice was always one of the tied states (412 of 412), and for some choice among the tied states my formula gave PyPhi's score in 412 of 412 cases. So the formula is right and only the tie choice is unpredictable from the numbers. None of the four simple orderings I tried explains the picks everywhere; the best matched 355 of 412.

## Limits

Only the coordinator that counts yeses, two to five people, three noise settings for up to four people and one for five. I ran PyPhi on 48 three-person states during development (at coordinator error 0.05, people error 0.10) and saw the negative scores that led me to the early-stop rule; those cases are not in the counts above.
