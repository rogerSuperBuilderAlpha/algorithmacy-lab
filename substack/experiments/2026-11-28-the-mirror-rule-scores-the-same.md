# Flip every vote and you get the mirror rule, which scores exactly the same

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/dual_quota_symmetry/`.*

Earlier we saw that "any one yes is enough" and "all three must say yes" give identical scores, and that two rules with one double-weight voter do too, and we did not know why. Our guess: swap every yes for a no and every no for a yes, and "any one yes" turns into "all three yes". If the whole setup treats yes and no evenly, the mirror rule should score exactly the same. We wrote five predictions first, then ran them. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- The guess is right as algebra: for every voting rule we tried, the mirror rule's whole table of transitions equals the original with every yes and no swapped, to 4 × 10⁻¹⁶.
- Mirror rules score the same: 22 of 22 mirror pairs match (to 8 × 10⁻¹⁶) across three-voter and four-voter rules with different weights, at two noise settings. For example with misreading 0.25 and flipping 0.43: "any one yes" and "all three yes" both 0.044307; the two double-weight rules both 0.021846; with four voters, "two of four" and "three of four" both 0.058928.
- It is not only about voting thresholds: 12 random three-voter rules, each against its mirror, matched in all 24 tests.
- It needs the noise to treat yes and no evenly. If a yes can be lost but a no never flips, "any one yes" and "all three yes" differ a lot: 0.567429 against 0.137106 (for the double-weight pair the gap is tiny, 0.023329 against 0.023593).

## What we predicted, and what happened

- **The tables are exact mirrors for every rule: held** (52 of 52 cases).
- **Mirror rules score the same: held** (22 of 22 pairs).
- **The same holds for random rules, not only thresholds: held** (24 of 24).
- **One-sided noise breaks it: held** (both pairs differ).
- **At least 10 different scores among the 15 distinct rules we tried: refuted.** There are 8. We forgot that the three voters are interchangeable in this setup, so a rule and its copy with voters swapped also tie. That is our mistake in writing the prediction.

Of five predictions, four held and one was refuted.

## What we saw only after the run (post-hoc, not scored)

Group the rules into families that are the same under swapping voters and mirroring. Within every family, the score was the same in all cases (0 of 38 families had two different scores; largest gap 8 × 10⁻¹⁶). Two families share the score 0 ("voter 1 alone" and "voters 1 and 2 both"). One random rule and its mirror have a slightly negative whole-system score, −0.002925, which is what PyPhi reports.

## What it means

The exact ties are a symmetry, not a coincidence: swap every yes and no and the rule becomes its mirror with the same score, as long as the noise treats the two evenly. We tested this rather than proved it; the table identity is exact, the score identity is tested on the cases above.

*Reproduce:* `python org_frontier/studies/dual_quota_symmetry/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
