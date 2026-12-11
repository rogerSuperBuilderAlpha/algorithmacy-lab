# One equation for the tipping point

*Votes tip over at a certain level of mishearing: the score of the quiet moment suddenly drops below
zero. We wrote down one equation that says where this happens, and tested it on eight votes we had
never run. All four predictions held.*

## The question

Picture a coordinator who acts when at least k of n people say yes, and who mishears each answer some
fraction of the time. Earlier we found that some votes tip over at a sharp noise level, and located
the tipping points by computer search. This time we worked out an equation on paper, comparing the
two things the coordinator could most tellingly do next: stay quiet, or act. The vote tips where
the two are equally telling. We used it to predict three new tipping points, and five votes that
should never tip.

## What we found

**All four predictions held.**

- "Two of seven" tips at 36.27% mishearing, "three of six" at 46.72%, and "three of seven" at
  44.10%, each exactly where the equation said, to within a thousandth of a percent.
- "Two of three", "three of four", "three of five", "four of six" and "four of seven" never tip,
  even at 49.9% mishearing, as predicted.
- The program's own measure of how telling each next step is matched the equation to twelve decimal
  places.
- For "three of six", the score drops from +0.0007 just before the tipping point to −0.086 just
  after.

## Why it matters

The same equation covers the "anyone says yes" votes we studied before and the "k of n" votes here.
Anyone can now tell, with a calculator, whether a simple vote will tip and at what noise level,
without running the program. In the votes we tested, only those that need about half the group or
fewer tip before mishearing reaches 50%.

## Limits

Only votes where everyone counts equally, up to seven people, the quiet moment only. The "about
half" rule of thumb comes from ten examples, not from the equation.

*Study: [`org_frontier/studies/switch_point_formula/`](../../org_frontier/studies/switch_point_formula/). Numbers come from `results/run_output.txt` there.*
