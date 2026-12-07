# The flip is a change of cut

*Last time, our score jumped from positive to negative in one small step of noise. We found where
the jump happens and why. The group does not change suddenly. The software switches which "weak
point" it reports.*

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
- **This is what the software is designed to do, not an accident.** We checked every possible cut.
  The one reported after the jump is the true weakest by the software's own ranking, and its value
  is negative.
- **The jump points do not follow the simple rule we guessed.** They are at about 41%, 36% and 32%
  mishearing for groups of two, three and four.

One of our four predictions failed only on the size we set in advance. For two people we expected
the score just before the jump to be above 0.2, and it was 0.168.

## Why it matters

The sudden flip is not something the group does. It comes from how the score picks among cuts.
When one cut's value dips below zero, that cut wins, and the whole score drops with it. Anyone
reading these scores should know they can jump for this reason.

## Limits

Groups of two to four, one rule, the quiet moment only.

*Study: [`org_frontier/studies/or_sign_jump/`](../../org_frontier/studies/or_sign_jump/). Numbers come from `results/run_output.txt` there.*
