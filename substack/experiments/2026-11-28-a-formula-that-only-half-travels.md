# A formula that only half travels, and a simpler one hiding in the rest

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/floor_formula_holdout/`.*

Some voting groups lose value when members abstain, and some don't. Last time we found a formula for one particular state of the group, the one where everybody says yes, and we only saw it after the results were in. A formula found that way proves nothing until it faces new cases. So we gave it new cases: eight voting rules with five voters that no earlier study had used (checked by truth table, zero repeats), and nine older rules at two noise levels we had never tried. We wrote our predictions down first. Φ is computed exactly with IIT 4.0 in PyPhi. That is 26 setups, each run at six abstention rates, 156 full runs in all.

## What we predicted, and what happened

- **The floor never moves: held, 130 of 130.** The "floor" state (coordinator says no, every voter says yes) kept exactly the same Φ at every abstention rate in every setup.
- **A floor tie stops the all-yes state from dropping early: held.** At rates 0.1, 0.2 and 0.3 the formula matched all 42 floor-tie points. At 0.4 the all-yes Φ was never below the formula (14 of 14), and strictly above it in 5. It never rose (130 of 130). Six of those 42 points belong to one rule whose Φ is zero everywhere, so they are trivial.
- **The formula for the all-yes state: refuted, 40 of 48.** All eight misses are setups where neither the all-yes state nor the floor state is the strongest one to begin with. In each miss the all-yes Φ did not change at all, while the formula said it should fall. For example one five-voter rule sat at 0.000057739 at rates 0.3 and 0.4, where the formula said 0.000048521 and 0.000022449.
- **The whole group's Φ is the larger of the formula and the floor: refuted, 61 of 62.** The one miss is odd. For one rule at noise 0.1 and abstention 0.2, whole Φ is 0.005822233 against a predicted 0.004763787. A different state, where the coordinator says yes and every voter says no, has Φ 0.004763787 at abstention 0 and 0.1, then **rises** to 0.005822233 at 0.2, then falls to 0.002986275 at 0.3 and 0.001381643 at 0.4.
- **At abstention 0.5 the whole group equals the floor: refuted, 19 of 26.** The seven misses are exactly the seven setups with no all-yes or floor strength.
- **Most new rules would be led by the all-yes or floor state: refuted, 5 of 8** (we said at least 6).

Of six predictions, two held and four were refuted.

## What we saw only after the run (post-hoc, not tested yet)

First, the formula is a good law only for one kind of setup. Where the all-yes state starts out among the strongest, it matched **56 of 56** points. Where it does not, it matched when the formula says "flat" (35 points) and failed in all 13 points where the formula says "fall": the all-yes Φ simply did not move. That is not a clean split either. In last time's study two rules of the second kind did fall exactly by the formula.

Second, the seven setups with no all-yes or floor strength all have the same strongest state: coordinator no, every voter no. For those seven, whole Φ at abstention a is exactly its value at zero divided by (1 + a^n), where n is the number of voters. That held at **35 of 35** points. At abstention 0.5 it is 32/33 = 0.969697 for the five-voter rules and 16/17 = 0.941176 for the four-voter ones. The same test on the other setups fails at all 85 points.

This is the same formula that failed when we predicted it in the last study, now fitting a different group of rules. We found it after seeing the results, and seven rules is a small set.

## What it means

The all-yes formula is a partial law, not a general one. The 1/(1 + a^n) shape is the cleaner lead, and it needs a fresh test on new rules before anyone should trust it. One thing we can't explain yet: PyPhi reports a negative raw φ for 4,504 of the 5,224 stored states, nearly all of them low-probability states. Whole Φ takes the maximum, so none of the scores above uses a negative value.

*Reproduce:* `python org_frontier/studies/floor_formula_holdout/run.py --quick`, then `--phase sweep --write`, `--phase score --write`, and `posthoc.py --write`.
