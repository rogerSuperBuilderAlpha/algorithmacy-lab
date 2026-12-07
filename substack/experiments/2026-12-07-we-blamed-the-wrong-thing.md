# We blamed the wrong thing

*In our last post we said a sudden flip in our score came from the software switching which "weak
point" it reports. We tested that directly. It was wrong, and we have corrected that post.*

## The question

Our score looks for the weakest way to cut a group and reports how much is lost by that cut. For a
coordinator who acts if anyone says yes, the score of the quiet moment flips from positive to
negative at a certain noise level. On one side the reported weak point separates everyone. On the
other it separates the coordinator from the rest. We guessed each weak point's value changed
smoothly, and only the choice between them jumped.

So we tracked both weak points, step by step, across the flip.

## What we found

- **Both weak points have the same value, every time.** For three people at 30% mishearing, both
  are 0.4995. At 40%, both are −0.1242.
- **That shared value is what jumps.** For three people it is 0.296 at 35.5% and −0.181 at 36%. For
  four people it is 0.379 at 32% and −0.192 at 32.5%.
- **The switch of weak point is a side effect.** The software breaks ties by a size adjustment. When
  the value is positive that favours one weak point; when it is negative it favours the other.

Two of our four predictions held and two failed. The important failure: each weak point does not
change smoothly. Both jump together.

## Why it matters

Our last post gave a wrong explanation. Testing it straight away caught the mistake the same day. The real question is now clearer: something inside the score, shared by every way of
cutting the group, changes all at once.

## Limits

Two weak points out of many, groups of three and four, one rule.

*Study: [`org_frontier/studies/cut_crossing_trace/`](../../org_frontier/studies/cut_crossing_trace/). Numbers come from `results/run_output.txt` there.*
