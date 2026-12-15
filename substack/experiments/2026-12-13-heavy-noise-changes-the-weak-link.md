# Heavy noise changes the weak link

*We tried every way to weight three voters, at five levels of noise. The earlier tie pattern held
up to 20% noise, then broke in two places.*

## The question

A coordinator acts when the weighted yes votes reach a quota, and it misreads each vote some fraction
of the time. Earlier runs at 10% and 20% misreading found a pattern. When everyone must agree, or
anyone is enough, the scorer reports three times the cheapest break. For every other rule it reports
the cheapest break itself. With one heavy voter, the weakest link is either light voter. We tested
whether this holds for every weighting and up to 40% misreading.

## What we found

**Three of five predictions held and two failed.**

- All 60 weight-and-quota combinations reduce to 8 rules, and the rule alone fixes the score.
- A voter who can never change the outcome makes the score exactly zero, at every noise level.
- Mirror rules always score the same. "Anyone" matches "everyone", and the two heavy-voter rules match
  each other.
- **Failed:** at 30% and 40% misreading, the heavy-voter rules move to a different state. Their weakest
  link becomes a split of *both* light voters at once (score 0.021711 at 30%, 0.013087 at 40%).
- **Failed:** at 40% misreading, "anyone" and "everyone" stop showing the threefold inflation. Their
  top-scoring state is no longer the unanimous one, and the score falls to 0.023283.

## Why it matters

Results about which voter is the weak link hold only at moderate noise. Under heavy noise the answer
changes, so any claim about weak links has to state the noise level.

## Limits

Three voters, weights up to 3, five noise levels. We have not yet found the exact noise levels where
the changes happen.

*Study: [`org_frontier/studies/three_party_weight_sweep/`](../../org_frontier/studies/three_party_weight_sweep/). Numbers come from `results/run_output.txt` there.*
