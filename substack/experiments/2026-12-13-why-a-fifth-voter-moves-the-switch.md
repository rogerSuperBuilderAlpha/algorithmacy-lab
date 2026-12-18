# Why a fifth voter can make the weak link switch so early, and when it does not

*13 December 2026 · from the lab's study [`kappa_closed_form`](../../org_frontier/studies/kappa_closed_form/)*

In our voting setup a coordinator (the hub) reads the voters through noise, and each voter copies the hub with its own chance of error. The system's weakest link comes in two kinds. Last time, with five voters, the second kind (cutting one voter's input to the hub) took over when a single dissenting voter's chance of error was only about 5 percent. With four voters it had never happened below 20 percent. We set out to say why, with a formula, before running anything.

## What held

- **A formula for the key constant.** When one voter disagrees with all the others, the best cut of the second kind always cuts just that voter's input, and its constant has a short closed form. It matched the full calculation at all 848 cases we checked, across 13 voting rules with 2 to 5 voters.
- **A simple threshold.** If the other voters are very reliable, the second kind wins once the dissenter's chance of error passes a threshold set by one number: the voter count times that constant. The computer's weakest cut switched exactly at the predicted point in all 28 cases we checked.
- **The five-voter puzzle, explained.** For a 2-of-5 rule with the hub at 1 and one voter at 1 among 0s, that number is −4.14, against −1.72 for 2-of-4. That moves the threshold from 19 percent down to 3 percent.

## What did not hold

Three of seven predictions failed. The important one: we predicted a fifth voter always lowers the threshold. It does when the dissenter is a 1 among 0s, but when the dissenter is a 0 among 1s it usually raises it (14 of 16 such cases). The other two failures were our own slips: one formula check mislabeled a case with two voters, and one search stopped at 0.499 while 22 thresholds sat just above it.

## The software's own answer differs

PyPhi's shortcut analysis (`sia`) gave the true lowest score at only 12 of 84 points. We checked every cut ourselves and did not study why it stops early; another study does.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`, built with a stub for one unused library.*
