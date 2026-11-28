# We tested the double-vote formula at three new noise levels: it holds, but our way of scoring the test missed twice

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/r3r4_formula_test/`.*

Last time we found, after the fact, a formula for where the score of two "one voter counts double" rules jumps as the flipping noise rises. It fitted seven noise levels, but we had spotted it in those seven numbers, so it was only a candidate. This time we wrote down its predicted jump positions for three noise levels we had never computed (misreading 0.05, 0.12 and 0.45), then ran them. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- At misreading 0.12 the jump is at flipping 0.4757441 to 0.4757447, right on the predicted 0.4757447.
- At misreading 0.05 and 0.45 our scored method did not find the predicted jump (it landed on a different change, about 0.0085 higher). A closer scan afterwards found the jump inside a millionth-wide window on the predicted value in both: 0.4884609 to 0.4884619 (predicted 0.4884615) and 0.4854834 to 0.4854844 (predicted 0.4854839).
- The two rules gave identical scores at every point we checked.
- Every jump goes upward as flipping rises, by a factor of 1.5 to 1.9 across one 0.001 step.

## What we predicted, and what happened

- **Jump at the predicted spot for misreading 0.05: refuted** as scored (our search ended at 0.4969).
- **Same for 0.12: held** (both rules).
- **Same for 0.45: refuted** as scored (our search ended at 0.4941).
- **A real jump (factor above 1.3) at the predicted spot, in all six cases: held.**
- **The jump goes up, in all six: held.**
- **The two rules agree to nine decimals everywhere: held** (12 of 12 points each).

Of six predictions, four held and two were refuted. A check on a case we had already measured (misreading 0.25) passed before anything else was scored.

## Why the two refutations are our fault

Our search looked for where the score crosses a halfway level between its values 0.01 below and 0.01 above the predicted spot. At misreading 0.05 and 0.45 that window also contains the steady steps down near flipping 0.5, and the search locked onto one of those instead of the upward jump. We built the test badly. It says nothing against the formula, but we scored it as written.

## What we saw only after the run (post-hoc, not scored)

A scan from flipping 0.400 to 0.499 in steps of 0.001 shows the formula's value sits inside the jump's window at all three levels, two of them outside the 0.10 to 0.40 range it was fitted on. Because that scan was designed after our scored method missed, we call this supported after the fact, not confirmed in advance. The same six steps down near flipping 0.5 appear at every misreading level, at the same positions (0.4935186, 0.4945215, 0.4955264, 0.4965352, 0.4975498, 0.498585). At misreading 0.45 there is also one extra upward step at 0.4896025 that we cannot explain.

## What it means

The formula for the double-vote rules survives its first test away from the numbers it was built on, but the clean prospective confirmation still needs a better-built search. Next we ask why "any one yes" and "all three yes" give exactly equal scores.

*Reproduce:* `python org_frontier/studies/r3r4_formula_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
