# Where the score flips sign

*Last time, our score jumped from positive to negative in one small step of noise. We found where
the jump happens and which "weak point" the software reports on each side.*

**Correction (same day).** The first version of this post said the jump came from the software
switching weak points while each one's value stayed smooth. Our next run showed that was wrong.
The two weak points always have the same value, and that value itself jumps. The switch of weak
point is a side effect of the sign change, not the cause.

## The question

The score works by looking for the weakest way to cut the group into pieces, and reporting how much
is lost by that cut. For a coordinator who acts if anyone says yes, the score of the quiet moment
flipped sign as the chance of mishearing rose. We pinned down the exact point for groups of two,
three and four, and looked at which cut was reported on each side.

## What we found

- **It is a real jump.** For two people, the score goes from 0.168 to −0.133 across a change in noise
  smaller than one in ten million. For three people, 0.286 to −0.184. For four, 0.376 to −0.198.
- **The reported cut changes at the jump.** Just before it, the weakest cut separates everyone. Just
  after, it separates the coordinator from everyone else.
- **The software did not miss a cut.** We checked every possible cut. The one reported after the
  jump is the true weakest by the software's own ranking, and its value is negative.
- **The jump points do not follow the simple rule we guessed.** They are at about 41%, 36% and 32%
  mishearing for groups of two, three and four.

One of our four predictions failed only on the size we set in advance. For two people we expected
the score just before the jump to be above 0.2, and it was 0.168.

## Why it matters

A score that can jump from clearly positive to clearly negative with almost no change in the group
needs care when it is read. We first blamed the way the software picks among cuts. That turned out
to be wrong (see the correction above). The cause of the jump is the next question.

## Limits

Groups of two to four, one rule, the quiet moment only.

*Study: [`org_frontier/studies/or_sign_jump/`](../../org_frontier/studies/or_sign_jump/). Numbers come from `results/run_output.txt` there.*
