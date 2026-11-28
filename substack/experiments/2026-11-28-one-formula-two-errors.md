# One formula explains why two kinds of error give the same number

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/noise_formula/`.*

An earlier post found that, in a group of people who all agree on "no", a coordinator that misreads people and people who miscopy the decision can give the same forward-looking number. It also noticed a pairing and said it was not a claimed rule: the coordinator's backward-looking number equals the people's forward-looking number. This study turns that into a formula, writes the formula down first, and tests it on cases that had never been computed. The numbers are integrated information (Φ), computed exactly with IIT 4.0 in PyPhi.

## The formula

Take an "any yes" rule among n people, an error rate r, and the all-"no" state. Let a = (1 − r)^n. The formula is:

n × a × (1 + log2(1 − r))

I read the pieces of this formula off eight stored rows from the earlier study, then predicted what it would do for two, three, four, five and six people at seven error rates from 0 to 0.45. The people's forward number matched in 28 of 28 cases, and the coordinator's backward number matched in 28 of 28. That is the pairing: both come from the same formula. The people's backward number also followed a formula, the same one multiplied by a/(a + r^n), the chance that the all-"no" past, not the all-"yes" past, produced the all-"no" present. It matched in 28 of 28 cases. With six people at error rates of 0.1 and 0.3, all six predicted values matched. At an error rate of 0, every version gave exactly n.

For three people at a 20% error rate, the formula gives 1.041518, which is the number from the earlier posts. The "all yes" rule gave the same values as "any yes" in all 42 comparisons.

## What was refuted

I predicted that the coordinator's forward number would stay on the formula up to a 20% error rate and fall below it at 40% and 45%. That held in 12 of 12 cases at or below 20%, but only 7 of 8 cases at 40% and 45%. The miss was two people at 40%, where it still equals the formula (0.189385).

I also predicted that the cut PyPhi finds as the weakest seam would be "every node alone" up to 20%, and "the coordinator versus all the people" at 40% and above. That failed in two-person cases: at an error rate of 0 the seam has two parts, and at 40% it still has three. A formula I tried for the coordinator's forward number once the seam has two parts held in 8 of 9 cases. The miss was an error rate of 0, where the formula is undefined.

## Found after the scoring

These were not predicted, and I label them as after-the-fact findings.

Adding one more person raises the people's forward number only when the error rate is below 1/(n + 1), where n is the group size before adding. At exactly 1/(n + 1) it changes nothing. Above it, a new person lowers the number. At an error rate of 0, each added person adds exactly 1. At 20%, going from four people to five changes nothing: 1.110953 both times. This follows from the formula, and the signs matched in all 21 comparisons on the grid, which was computed for another purpose.

The error rate at which the weakest seam changes from "every node alone" to "coordinator versus everyone" falls as people are added: between 0.40 and 0.41 for two people, 0.35 and 0.36 for three, 0.32 and 0.33 for four, 0.29 and 0.30 for five. I do not have a formula for it. That scan was exploratory and was not pre-registered.

## Limits

The formula was matched to PyPhi's output, not derived from its definitions. It covers only "any yes" and "all yes" rules with independent errors, in the unanimous state.

*Reproduce:* `python org_frontier/studies/noise_formula/run.py --write`
