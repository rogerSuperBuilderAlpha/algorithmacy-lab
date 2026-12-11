# The sudden drop was the software breaking a tie

*Earlier today, a "yes if anyone says yes" group lost two-thirds of its score the moment two members' mistakes became even slightly linked. We looked inside the calculation. The drop comes from how the software chooses between two equally good answers.*

## The question

In an earlier experiment, a coordinator acts if any of three people says yes, and sometimes
mishears them. With every mistake independent, the group scored 1.85. When two of the three were
misheard together even 0.1% of the time, the score fell to 0.62. A tiny change in the setup gave a
huge change in the score, and we wanted to know why.

Our score works by finding the cheapest way to cut the group apart. We predicted that the cheapest
cut changes at the moment the drop happens.

## What we found

**The cut does change.** With independent mistakes, the software splits the group into four
separate pieces. Once any mistakes are shared, it splits off only the third person, whose mistakes
are still independent.

**After the fact, we found why.** The software compares cuts on a fair, size-adjusted scale. On
that scale, the four-piece cut and the one-person cut come out equal when all mistakes are
independent. The software picks the four-piece cut and reports its unadjusted score, which happens
to be exactly three times the one-person score: 1.85 against 0.62. As soon as the setup is even
slightly lopsided, the one-person cut wins outright and the reported score drops to a third.

An earlier study in the project had already shown that the software settles such ties by reporting the larger score; we had not checked it before running this one.

So nothing dramatic happens to the group itself. The software simply stops breaking a tie one way
and starts breaking it the other.

## Why it matters

Several of our earlier experiments used perfectly symmetric groups as their starting point. Their
starting scores may be the larger of two tied answers. We have not re-checked them yet. That is
next on the list.

## Limits

One small group, two noise levels. The tie is read from numbers printed to six decimal places.

*Study: [`org_frontier/studies/pair_error_jump/`](../../org_frontier/studies/pair_error_jump/). Numbers come from `results/run_output.txt` and `results/posthoc_output.txt` there.*
