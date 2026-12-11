# Two people making the same mistake is enough to break a majority vote

*Earlier today we found that when everyone's readings go wrong together, a majority vote stops hanging together. We wanted to know what happens when only two of three go wrong together. We expected the third, independent reading to keep it alive. It didn't.*

## The question

Picture a coordinator who listens to three people and does whatever at least two of them say. The
coordinator sometimes mishears. This morning we tried the case where all three are misheard
together, for example because of a bad phone line. Then the vote stopped hanging together as a group.

This time only the first two are misheard together. The third is still misheard now and then, but on
its own. We guessed that this independent third voice would keep the group connected.

## What we found

**The guess was wrong.** When the first two are always misheard together, the third voice does
not help. Our measure reads exactly zero in both noise settings, the same as when all three shared
their mistakes.

Afterwards we checked why. If the first two agree, they are misheard together and the vote follows
them. If they disagree, the third decides, and it is misheard at the same rate. Either way the
coordinator gets the vote wrong at the same rate, whatever the three actually said. That is the same
as a coordinator who counts perfectly and then sometimes slips. A perfect majority vote already reads
zero on our measure, so this one does too.

**On the way there, it fades steadily.** With a little noise, the measure goes from 0.027 with no
shared mistakes to 0.020, 0.013 and 0.007 as more mistakes are shared, then to zero.

**Rules of "anyone says yes" or "everyone must say yes" also lost something.** With fully separate
mistakes, those rules hold all four members together. Once any mistakes are shared, even a tiny
share, the third person drops out of the core group and the measure falls by about two-thirds
(1.85 to 0.64 at the lower noise level). We checked this afterwards with much smaller shares. It is
a sudden drop, not a slide.

## Why it matters

For a group that decides by majority, it is not enough for one channel to stay independent. When
two channels share a fault, the mistakes stop depending on what anyone said, and the group stops
hanging together.

## Limits

Tiny computer models with three members, two noise levels and five levels of sharing. The check on
very small shares and the explanation of why were both worked out after the fact and were not part of the written predictions.

*Study: [`org_frontier/studies/quorum_pair_errors/`](../../org_frontier/studies/quorum_pair_errors/). Numbers come from `results/run_output.txt`, `results/posthoc_output.txt` and `results/mechanism_output.txt` there.*
