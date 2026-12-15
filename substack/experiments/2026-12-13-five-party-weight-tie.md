# The weak link changes only when the state changes

*We gave one voter double weight and four voters single weight, and tried every quota. Then we went back to
the three-voter case and found the exact noise level where its weak link seemed to change.*

## The question

A coordinator acts when the weighted yes votes reach a quota, and it misreads each vote some of the time.
Earlier runs found that with three voters weighted 2, 1, 1, the weakest link was either light voter at low
noise and both light voters together at high noise. We asked two things. With one heavy voter and four
light ones, which link is weakest at each quota? And where exactly does the three-voter switch happen?

## What we found

**All nine predictions held.**

- "Anyone" and "everyone" (quotas 1 and 6) show the usual fivefold inflation: the scorer reports five
  times the cheapest break. Score 2.503668 at 10% misreading, 1.110953 at 20%.
- Every other quota has no inflation, and its weakest link is any one light voter on its own. The heavy
  voter alone is never the weakest link, and no group of light voters breaks off together.
- Mirror quotas score the same: 2 and 5 (0.026632 at 10%, 0.028658 at 20%), 3 and 4 (0.004771, 0.006674).
- More noise raises the score of the weighted rules and lowers it for "anyone" and "everyone".
- In the three-voter case, the switch happens between 22.793% and 22.803% misreading. It is the same
  point at which a different state of the system starts to score highest.
- Each state keeps its own weak link at every noise level we tried, from 2% to 40%. In one state either
  light voter breaks off alone. In the other, both break off together.

## Why it matters

The weak link did not change because noise reshaped the system. It changed because a different state
became the best-scoring one. A claim about which voter is the weak link has to say which state it is
about.

## Limits

One five-voter weighting at two noise levels, and one three-voter weighting on a fine grid. We have not
checked whether the five-voter hub also changes state at higher noise.

*Study: [`org_frontier/studies/five_party_weight_tie/`](../../org_frontier/studies/five_party_weight_tie/). Numbers come from `results/run_output.txt` there.*
