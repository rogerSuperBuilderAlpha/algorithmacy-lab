# Five votes break the formula

*We ran our vote formula on every small weighted vote we could list, 18 in all, and predicted
exactly which three would break it. Five broke it. The two surprises point to a simpler rule.*

## The question

Picture a coordinator who acts when the weighted yes votes reach a quota, and who mishears each
answer some fraction of the time. Our formula for the quiet-moment score held for most weighted
votes, but failed when a leader needed just one helper. We listed every distinct vote of three or
four people with weights from one to three, and predicted that it would fail only for votes shaped
like "these people, plus any one helper".

## What we found

**One of the three predictions failed.**

- The three "plus any one helper" votes all broke the formula, as predicted.
- Thirteen other votes matched it to nine decimal places.
- Two votes we expected to match did not. In one, either of two heavy voters plus any one other voter
  is enough. In the other, the top voter alone is enough, or the second voter plus any one light
  voter.
- In all five failures, the weakest link was the same: the heavy voters stay together with the
  coordinator, and each light voter is cut off on their own.

What the five failures share, as far as we can see: the light voters only count by joining a heavy
voter, and any one of them will do. That is a guess from these five cases, not yet a test.

A correction: the code that scored the first prediction had a typo in how it described the weakest
link. We fixed it and re-ran; the numbers did not change.

## Why it matters

The formula is still right for most small weighted votes, but the exceptions are more common than we
thought: five in eighteen.

## Limits

One noise level, up to four people, weights up to three.

*Study: [`org_frontier/studies/naive_law_census/`](../../org_frontier/studies/naive_law_census/). Numbers come from `results/run_output.txt` there.*
