# The structure gap does not go away when we add noise

*Experiment post, 13 December 2026. Study: `org_frontier/studies/competency_ces_noise/`.*

Last time we modelled a platform as three parties: the arbiter (the automated system that decides), the
worker, and the client. We gave the worker three skills: stating intent, reading the verdict, and keeping
track of the past. We found that one number, Φ (how much the three act as one system), and the structure
they build (the distinct things each part specifies, and how those overlap) can move independently. The
clearest case was "keeping track". But we had measured it at a single noise level, where each party gets
the rule wrong 10% of the time. This week we asked whether that was a quirk of that one setting. We wrote
eight predictions down first and ran the same 16 models at six noise levels, from 1% to 40%.

**What held.**

- Under the AND arbiter, keeping track never changes Φ, at any noise level. It always adds structure:
  the distinction that needs all three parties at once appears, and relations go from 8 to 39.
- Under the XOR arbiter, keeping track always raises Φ and always thins out the relations.
- Models with no system at all (Φ = 0) keep making distinctions at every noise level. The amount fades
  smoothly as noise rises, but it never hits zero.
- At every noise level there are pairs of models where one has more Φ but less structure than the other.
  There are 20 such pairs at each of the six levels.
- Φ falls as noise rises in all four models where it is positive.

**What failed.**

- We predicted that under AND, keeping track would add at least 20% more structure at every noise level.
  It did at five of six. At 40% noise it added 19.8%. It missed by less than 0.2 percentage points.

**One more thing.** Noise hurts Φ much more than it hurts structure. With all three skills under AND, Φ drops
21-fold from 1% to 40% noise (1.90 to 0.09), while the structure shrinks only 9-fold. At 40% noise the
platform is almost not a system by the Φ measure, yet it still has six distinctions and 39 relations.
Under XOR the Φ boost from keeping track nearly vanishes at 40% noise (from +0.47 down to +0.002), but
the relations it removes do not come back.

**What it means.** The gap between "is it one system" and "what does it specify" is not a lab artefact of
one noise setting. In this model, the shape of what keeping track does is fixed by the rule the arbiter
uses; noise only changes how big the effect is. A competency framework that scores only one of these two
things will miss the other at every noise level we tried.

**Limits.** Three on/off parties, the same noise on all of them, two arbiter rules, six noise levels, one
state per model.
