# When everyone is misread the same way, the majority vote falls apart again

*A go-between that misreads people makes a majority vote hang together a little. We found that the effect depends entirely on the mistakes being separate: the more they are shared, the weaker it gets, and when they are fully shared it is gone.*

## The question

Picture a go-between that collects yes/no signals from three people and decides by majority: go if
at least two say yes. Each person then follows the decision. With perfect information, the lab's
measure of how tightly a setup is bound together (integrated information, Φ, computed exactly) says
this majority setup is not bound at all: Φ is zero, and it splits cleanly into pieces.

An earlier experiment let the go-between misread each person's signal 10% of the time, each mistake
separate from the others. Then the majority setup was no longer zero: Φ became 0.027. Small, but not
nothing.

Real mistakes are often shared. A bad connection, a glitch, or a misleading form can make the
go-between misread everyone at once. So we asked: what happens as the mistakes become more shared?

## What we ran

Five decision rules: "anyone says yes" (OR), majority, "everyone says yes" (AND), and two weighted
rules with four people where two people count double. Two mistake rates per person, 10% and 20%.
Five settings for how much of the mistake is shared, from not at all to completely. Each person's own
chance of being misread stays the same throughout; only how often the mistakes happen together
changes. That is 50 exact calculations. We published the predictions before running anything.

## What we found

**Majority slides to zero as mistakes become shared.** At a 10% mistake rate:

| how much of the mistake is shared | none | a quarter | half | three quarters | all |
|---|---:|---:|---:|---:|---:|
| majority | 0.027 | 0.020 | 0.013 | 0.007 | 0 |
| OR / AND | 1.85 | 2.03 | 2.20 | 2.38 | 2.56 |

The drop is close to a straight line. When every mistake is shared, a misread is just the go-between
flipping its whole decision, and that never binds a majority vote. A separate study on the lab's main
branch had already found the two end points; this sweep fills in the path between them.

**OR and AND go the other way.** Shared mistakes hurt them less than separate ones, so their Φ rises
as mistakes become more shared, and all three people stay in the bound group throughout.

**One prediction failed.** We expected the two weighted rules to keep the same bound pair of heavy
voters in every setting. They did, until the mistakes were fully shared. Then the bound group shrank
to the go-between and one heavy voter. (The two heavy voters are interchangeable, so which one is
named may just be how the software breaks a tie.)

## Why it matters

The earlier finding said that misreading people can make a majority hang together. This one says
why it matters what kind of misreading it is: only mistakes that differ from person to person do it.
A go-between that gets everyone wrong in the same way leaves a majority vote just as split as a
perfect one.

## Limits

Small yes/no models on a computer, not real organizations. One way of sharing mistakes, two mistake
rates. The people themselves never make mistakes.

*Study: [`org_frontier/studies/quorum_correlated_errors/`](../../org_frontier/studies/quorum_correlated_errors/). Every number above is printed in `results/run_output.txt` in that folder.*
