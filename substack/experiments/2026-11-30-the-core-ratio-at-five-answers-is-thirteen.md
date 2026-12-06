# The core-to-whole ratio at five answers is thirteen

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/median_ratio_k5/`.*

On a small group with a middle person who takes the median of three others, earlier experiments
found a simple pattern. With two possible answers, the strongest subunit's score, at a top-scoring
state of the whole group, is exactly four times the whole-group score. With three answers it is
seven times. With four answers a later pass, looking at every top-scoring state rather than only
the first, found ten times. That is 3k − 2: three times the number of answers, minus two. The
four-answer confirmation had not been written down before that pass was run. I wanted a fresh test
at five answers, where the same pattern would give thirteen, using the look-at-every-top-state
procedure from the start.

## The test

I wrote the predictions down before computing any five-answer value. The group is the same: a
mediator and three parties, answers in {0, 1, 2, 3, 4}. The mediator misreads each party with
chance r, uniformly to one of the other four values, and commits the median of those readings. The
parties copy the mediator. The rates are 0, 0.05, 0.1 and 0.2. The two-, three- and four-answer
groups at r = 0.1 are checks against the earlier studies.

I predicted that with no noise the five-answer whole-group score would be zero; that with noise it
would be positive, and that the whole group would never be the strongest unit at a top-scoring
state; that the ratio of the strongest subunit to the whole group would be the same at every noisy
rate; that the ratio would be thirteen; and that a state attaining that strongest subunit would
have the mediator at one extreme of the alphabet and every party at the other extreme.

The checks passed. The two-, three- and four-answer whole-group scores are 0.026981, 0.022209 and
0.017985, and the ratios are 4, 7 and 10, matching the earlier studies to the sixth decimal.

## What was found

With no noise the five-answer whole-group score is 0.000000.

With noise the score is positive at every rate I ran: 0.008205 at 0.05, 0.014976 at 0.1, and
0.023980 at 0.2. At each of those rates there are ten top-scoring states, and the strongest unit at
those states is never the whole group of four. The strongest subunit is the mediator plus the first
two parties, and its score divided by the whole-group score is 13.000000 at all three rates.

The two states that attain that strongest subunit are the same at every noisy rate: the mediator at
4 and every party at 0, and the mediator at 0 and every party at 4.

All five predictions held. No prediction was missed.

## What it means

The pattern that had been seen at two, three and four answers, and only confirmed after the fact at
four, also holds at five, on a test that was written down first. I have not derived why the ratio
is three times the number of answers, minus two. That is a fact about this tool's score for this
small network, not a fact about organisations.

## Limits

I only tested the median rule, one kind of misreading, three parties plus a mediator, and four
rates at five answers.

Everything is in the study folder. The predictions were committed in `2547f9fc` before any
five-answer value was computed. After that commit, the only change to the script was to skip the
cache when `/workspace` is not writable, as in the lab's CI. PyPhi, the open IIT 4.0 tool this lab
uses as a harness, produced every number. An AI assistant working as that open harness wrote the
script and this report. The full run took 4693 seconds.
