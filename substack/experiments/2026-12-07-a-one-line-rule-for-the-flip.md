# A one-line rule for the flip

*We had found that our score flips from positive to negative at a certain noise level. Now we have
a short formula that says where. We worked out where it should happen for larger groups before
computing them, and it was right each time.*

## The question

A coordinator acts if anyone in a group says yes, and mishears each person with some chance. From
the quiet moment, the score has to pick the group's most likely next moment. It chooses between
two: "everyone stays quiet" and "the coordinator acts". When these two are equally strong, the
score flips. We wrote down how strong each one is, which takes one line of algebra. That gave us a
rule for the flip point.

## What we found

**All three predictions held.**

- The rule matched the flip points we had already measured for groups of two, three and four.
- For five people, we predicted a flip at 29.16% mishearing. Just below that the score was 0.449;
  just above it was −0.195.
- For five, six and seven people, the score's choice of next moment switched exactly at the
  predicted point. Its strength matched the formula to twelve decimal places.

The flip point falls as the group grows: about 41% for two people, 36% for three, 32% for four,
29% for five, 27% for six and 25% for seven.

## Why it matters

The sudden flip is not a mystery any more. A short formula predicts it, and the formula depends
only on group size and noise. For anyone using this score, that means flips can be predicted in
advance instead of being found by surprise.

## Limits

Only "anyone says yes" groups, the quiet moment only. We worked out the formula after looking
closely at one case, so only the larger groups were true out-of-sample tests.

*Study: [`org_frontier/studies/flip_point_formula/`](../../org_frontier/studies/flip_point_formula/). Numbers come from `results/run_output.txt` there.*
