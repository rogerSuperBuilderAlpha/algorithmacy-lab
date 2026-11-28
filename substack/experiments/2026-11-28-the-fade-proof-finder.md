# A finder that ignores the fade confirms the double-vote formula at four new noise levels

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/r3r4_upstep_finder/`.*

For the two rules where one voter counts double, we have a formula for where the score jumps up as the flipping noise rises. Last time our test of it was fooled at two settings, because it picked up the slow fade near flipping 0.5 instead of the jump. This time we wrote the search method down in advance: look only for upward changes. Then we ran it at four misreading levels nobody had computed for these rules: 0.03, 0.07, 0.33 and 0.49. (We had planned 0.35 but swapped it for 0.33 before running, because 0.35 was one of the levels the formula was built on.) Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- The jump sits where the formula says at all four levels, each pinned down to a window about a millionth wide: 0.4928418 to 0.4928428 (predicted 0.4928426), 0.4844033 to 0.4844043 (predicted 0.4844041), 0.4664063 to 0.4664072 (predicted 0.4664072) and 0.4967549 to 0.4967559 (predicted 0.4967550).
- That includes misreading 0.49, where the predicted spot is among the fade steps and we had said the test might fail.
- The two double-weight rules gave the same scores at all 92 points we compared, to 10⁻¹⁶.
- At misreading 0.33 there is a second, smaller upward jump at 0.4779121 to 0.4779131, which we did not predict.

## What we predicted, and what happened

- **The formula's spot is inside a found jump, at each of 0.03, 0.07, 0.33 and 0.49: held** (4 of 4).
- **Exactly one jump at 0.03, 0.07 and 0.33: refuted.** One at 0.03 and 0.07, but two at 0.33.
- **The two rules agree everywhere we compared: held.**

Of six predictions, five held and one was refuted. A check on a case we had already measured (misreading 0.25) passed first.

## What we saw only after the run (post-hoc, not scored)

Second, smaller upward jumps also show up at misreading 0.25 (flipping 0.4765127), 0.33 (0.4779121) and 0.49 (0.4975898), plus one found earlier at 0.45 (0.4896025). They do not fit the formula for the first jump, and we have no formula for them yet. For the first jumps, the implied divisor equals 4 minus twice the misreading to four decimals at all five levels tested here.

## What it means

The formula for the first jump now holds at 14 misreading levels: seven it was built on, three checked after the fact, and these four tested in advance with a method that can't be fooled by the fade. The open question is the second jump.

*Reproduce:* `python org_frontier/studies/r3r4_upstep_finder/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
