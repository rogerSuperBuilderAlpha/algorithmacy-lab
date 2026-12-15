# What kind of loop in the rules explains why togetherness tracks long cycles

*Algorithmacy lab, experiment notes — December 13, 2026*

Last round we found that one count in the rules, the number of "negative mutual pairs", explained about a third of the link between togetherness (Φ) and long repeating loops.
A negative mutual pair is two parts where one switches the other on and the other switches it off. This round opens that count up, using the four batches we already have (5,780 systems, no new
calculations).

## What we found

- **Only that kind of pair does the work.** Pairs where both parts switch each other on, or both switch each other off, rise with togetherness but fall with long loops, so holding them fixed makes
  the link larger, not smaller. Pairs involving a mixed effect add nothing. Holding the negative pairs fixed removes 0.028 of a 0.074 link.
- **It is the count, not which parts.** Knowing exactly which two parts form the pair adds nothing beyond how many such pairs a system has.
- **It also works for loops in general.** The same count removes 0.015 of the 0.056 link between togetherness and all repeating loops (27%), a smaller share than for long loops (37%).
- **The other three rule features add nothing.** How many parts are "canalizing", how biased they are, and how many are one-directional leave the link where it is.
- **A link remains.** After all of this, 0.040 is left (range 0.009 to 0.071).

## A caution

The combined "all four kinds of pair" check removes less than the negative pairs alone, because the same-sign pairs push the other way. So the result is not that the negative pairs explain everything;
it is that they are the one type that moves with both togetherness and long loops.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_f9_parts/`](../../org_frontier/studies/ergodic_n4_f9_parts/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
