# A rule found after the fact predicted 32 new numbers exactly, then failed on the extreme votes

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/factor_branches/`.*

The last post described a pattern we only noticed after seeing the numbers. When some people's copies of a
coordinator's result are flipped with probability ε, the group's integrated information (Φ, computed exactly
with IIT 4.0 in PyPhi) follows the lower of two curves. One is the old error formula, 1 / (1 + (ε/(1 − ε))^n)
for n people. The other is a counting number R times (1 − ε)^n, where R counts the groups of voters too small to
settle the vote alone. A rule found after the fact fits the numbers it was found in, so it proves little. This study
wrote down every predicted number first, for votes that were not in that run, and then ran them.

## What we found

For the ordinary votes the rule was right on every number. Four votes, 32 predictions, all hit to fourteen
decimal places:

- "3 of 4" gave the same six numbers as "2 of 4": 0.999848, 0.996109, 0.967365, 0.934207, 0.738817 and 0.648000 at
  error rates 0.1, 0.2, 0.3, 0.34, 0.38 and 0.4.
- Two weighted votes, weights (1,2,2,2) passing at 3 and (1,1,2,3) passing at 3, gave those same six numbers,
  because they have the same counting number, 5.
- (1,1,2,3) passing at 4 (counting number 8) stayed on the old formula all the way to 0.4 (0.835052), as predicted.
- (1,1,3,3) passing at 4 (counting number 6) stayed on the old formula up to 0.38 (0.876337) and dropped to 0.777600
  at 0.4, as predicted.
- "4 of 5" gave 0.985748 at 0.3 and 0.696174 at 0.35, the same as "2 of 5".
- For each of these votes, the old formula matched exactly below the predicted crossover and missed above it.

For the extreme votes, where one person is enough ("any one yes") or everyone is needed, the rule failed. It
predicted (1 − ε)^n from the smallest error rate. That was exactly right at 0.1 and 0.2 (for three people: 0.729000
and 0.512000; for four people with "any one": 0.656100 and 0.409600). From 0.3 on the measured values were far
below the prediction: for three people, 0.245551 against 0.343000 at 0.3 and 0.083790 against 0.216000 at 0.4.
Six of the eighteen extreme-vote predictions held.

Overall 38 of 50 predicted numbers held.

## What we saw only after the run (post-hoc)

For the three extreme votes, the measured number divided by (1 − ε)^n is the same for all of them, even though two
votes have three people and one has four: 1.000000 at 0.1 and 0.2, then 0.715893, 0.590701, 0.457680 and 0.387915
at 0.3, 0.34, 0.38 and 0.4. So there is an extra factor that depends only on the error rate. We do not know what it is.

## What it means

The two-curve rule describes the whole's weakness for ordinary votes across counting and weighted rules, and it
predicts where the old formula stops working. The extreme votes, which have the most coupling, are a third
regime. We do not have a derivation for either.

*Reproduce:* `python org_frontier/studies/factor_branches/run.py --write`, then
`python org_frontier/studies/factor_branches/posthoc.py --write`
