# Touchiness as a whole hides tightness's link to resting points; no single piece does the job alone

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_f4_parts/`*

Last time we found that touchiness (how often a small change flips an outcome) is what hides the link between tightness
(how strongly a four-person setup is bound together) and the number of resting points. For a four-person setup, touchiness is
the sum over the four people of how touchy each person's rule is. So which person's rule matters: the most touchy one, the
least touchy one, how many people are touchy, or something else? We took touchiness apart, held each piece steady on its own
in the same 2,629 setups, and wrote down our guesses first.

## What we found

- **No single piece does as well as touchiness as a whole.** Holding touchiness steady brings the link from 0.04 up to 0.09.
  Holding any single piece steady brings it up less, or not at all.
- **The middle pieces come closest.** Holding the third most touchy person's rule steady gives 0.08, and holding the number
  of touchy people steady gives 0.07. Both are clearly above not holding anything steady. They recover about three quarters and
  three fifths of the full effect.
- **The second most touchy person's rule lands in between.** It gives 0.07, but not clearly above the starting 0.04.
- **The extremes do not help.** Holding the most touchy person, the least touchy person, the spread between them, or the number
  of connections steady does about nothing (0.03 to 0.06, none clearly above the starting 0.04). We had guessed the least touchy
  person would matter. It did not clearly.
- **The earlier second clue does not add anything.** For the number of settling patterns, the number of loops and how long
  the loops are, holding touchiness alone steady gives the same answer as holding touchiness and the opposing-pairs
  clue together (0.11 and 0.11, 0.04 and 0.04, 0.06 and 0.05).
- **A cleaner answer on loop length.** With touchiness held steady, tightness's link to how long loops are is 0.06, and the
  plausible range (0.01 to 0.11) now stays above zero. Before, with both clues held steady, the range just touched zero.
  The two answers are not different enough to claim a change.

## Why it matters

The part of tightness that predicts resting points is separate from touchiness as a whole, and no single person's rule
explains that separation. We want to test pairs of pieces next, for example the two most touchy people against the two least.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_f4_parts/FINDINGS.md).
