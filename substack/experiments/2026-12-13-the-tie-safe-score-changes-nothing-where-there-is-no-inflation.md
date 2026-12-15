# The tie-safe score changes nothing where there is nothing to fix

*2026-12-13*

## The question

Last week we proposed a fix for a quirk in how the software scores even groups. When several cuts
tie, the software reports the biggest raw number among them; our fix reports the smallest. In
"anyone says yes" groups that removes a score that was three or five times too high.

A fix is only safe if it leaves alone the cases that were never broken. Groups with a middle rule,
such as "two of three" or "three of five", were already fine. Does the fix leave them alone?

## What we predicted

- In four such groups, the fixed score equals the software's score.
- In each, the tied cuts are exactly the cuts that set one person apart.

## What we found

**Both predictions held.** The scores matched: 0.027 for two of three, 0.032 for two of five,
0.004 for three of five and 0.032 for four of five. The largest difference was about
0.00000000000000003, which is rounding noise. In every group the tied cuts were the 3 or 5 cuts that
put one person alone.

## Why it matters

Together with last week's result, the fixed score now matches the software everywhere it was
already right and differs only where the software's tie rule inflated the number. It is safe to
print next to the software's score.

## Limits

Four small groups, one state each, equal weights.

*Study: [`org_frontier/studies/tie_robust_threshold/`](../../org_frontier/studies/tie_robust_threshold/). Numbers come from `results/run_output.txt` there.*
