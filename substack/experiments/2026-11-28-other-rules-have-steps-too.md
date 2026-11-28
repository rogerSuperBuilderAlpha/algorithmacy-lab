# Other three-voter rules have steps too, but our prediction that they wouldn't was wrong

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj3_other_rules/`.*

The three-voter majority rule has a sudden jump in its score along a line in the (misreading, flipping) plane. We asked whether other three-voter rules have one too: "any one yes is enough", "all three must say yes", and two rules where one voter counts double. We wrote six predictions first. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- Rules with one double-weight voter do have a clean jump, upward as flipping rises, at a level that depends on misreading: for example 0.4643 at misreading 0.25 and 0.4789 at 0.10. The jump is a factor of 1.5 to 1.8, smaller than the majority rule's 2.8 to 2.9.
- "Any one yes" and "all three yes" show no jump in the middle of the range, only a steady fall near flipping 0.5.
- "Any one yes" and "all three yes" give identical scores at every point (to 16 decimals), and the two double-weight rules do too.

## What we predicted, and what happened

- **Four predictions of "no step" for the four rules: refuted, all four.** We said none of them would jump anywhere between flipping 0.400 and 0.495. The two simple rules do show changes at 0.485 to 0.495, and the double-weight rules also jump mid-range. The simple rules failed our prediction because our definition of a "step" included the fall towards flipping 0.5, which we had already seen for the majority rule and should have excluded. That is our mistake in writing the prediction, not a surprise in the numbers.
- **Scores fall as flipping rises: held, for all four.**
- **Every score stays above a millionth: held** (240 of 240 points).

Of six predictions, two held and four were refuted.

## What we saw only after the run (post-hoc, not scored)

For the double-weight rules we located the jump to a millionth at seven misreading levels. All seven fit one simple formula: flipping = 0.5 − misreading × (1 − 2 × misreading) / (4 − 2 × misreading). We spotted the pattern in the seven numbers, so it is a candidate, not a result. Unlike the majority rule, it is not a mirror image around misreading 0.25.

## What it means

The line in the noise plane is not unique to the plain majority: a rule with one double vote has its own line, with its own formula, and two pairs of rules are exactly equal for reasons we do not know. Our "no jump anywhere" prediction was wrong because we defined a jump too loosely.

*Reproduce:* `python org_frontier/studies/maj3_other_rules/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
