# The structure shrinks toward zero but never snaps

*Experiment post, 13 December 2026. Study: `org_frontier/studies/competency_ces_relations/`.*

Last week's result looked odd. We modelled a platform as three parties: the arbiter (the automated system that decides), the worker and the client. When each
party got its rule wrong 40% of the time, the whole system's score (Φ, how much the three act as one) had dropped 21-fold. Yet the structure the platform
specifies, six distinct things and 39 overlaps between them, was still all there. This week we asked where it finally breaks. We wrote ten predictions down first
and ran the model at 18 noise levels, from 1% up to a coin flip (50%), plus four levels even closer to 50%.

**Where it breaks.** It does not, until the noise is exactly 50%. At 49.9% noise the score is 0.000544, about 1/3,500 of its value at 1% noise. The platform
still has six distinct things and 39 overlaps, including the one that needs all three parties together. We went on to 49.9999999% noise, where the score is
5 in ten billion, and nothing had gone missing. Only at exactly 50%, where every party is a pure coin flip, are the score and the structure both zero.

**How fast it shrinks.** Close to 50%, everything shrinks in proportion to one number: how far the noise is from a coin flip. Halve that distance and the score,
the six things and the overlaps all halve. In the middle of the range the score falls faster than the structure does (the structure is 12 times the score at 1% noise,
25 times at 40%). At the limit the two fall at the same rate, and the structure settles at 31.5 times the score.

**What the overlaps are made of.** Of the 39 overlaps, 6 are a thing with itself, 13 link two things, 13 link three, 6 link four and 1 links five. The same
39 combinations of things appear at every noise level. The thing that needs all three parties is part of 20 of them. As noise rises it is the one that gives up the most:
it is the weakest of the six from 40% noise up, every one of the 15 weakest overlaps includes it, and the share of the overlap total that it touches falls
from 51% to 25%. The worker-and-arbiter pair stays the strongest thing at every level and touches a steady 42% of the overlap total.

**What held and what failed.** Seven predictions held. Three failed.

- We said the same 39 overlaps would appear at every noise level, including where each one overlaps. The same 39 combinations did, but one overlap moved: the arbiter's
  link with the all-three thing overlaps on the worker alone up to 20% noise and on worker and client together from 30%.
- We said at least 31 overlaps would include the worker-arbiter pair or the all-three thing. 28 do.
- We said the ranking of the six things would stay the same from 30% to 49.9% noise and that one overlap would be the weakest. The all-three thing drops from fourth to last
  between 35% and 40%, and 15 overlaps tie for weakest.

**Limits.** Three on/off parties, the same noise on all of them, two arbiter rules, one state per model. These are results about a small exact model, not about real platforms.
