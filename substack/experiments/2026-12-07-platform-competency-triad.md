# Reading the verdict and stating your intent tie the worker in; keeping track only helps sometimes

*Experiment post, 7 December 2026. Study: `org_frontier/studies/platform_competency_triad/`.*

A platform has three parties: the automated system that decides (the arbiter), the worker, and the
client. The algorithmacy framework names three skills a worker needs: reading the arbiter's verdict,
stating what they want so it reaches the arbiter, and keeping track of what happened over repeated rounds.

We built the smallest exact model of this: three on/off parties with a little noise. In the bare platform
the arbiter acts only on the client's request and the client hears the verdict. The worker is connected to
nothing. Each skill adds one link: reading the verdict (arbiter to worker), stating intent (worker to
arbiter), keeping track (worker to its own past). We tried all eight combinations under two arbiter rules
and measured how much the three parties act as one system (Φ, integrated information).

We wrote down five predictions before running anything.

**What held.** With no skills, Φ is zero. Any one skill alone also leaves Φ at zero, and so does keeping
track paired with either of the other two. Only when the worker both states intent and reads the verdict does
the system hang together: Φ = 1.155 when the arbiter needs both inputs (AND), 0.377 when it flips on
either one (XOR). In those cases the weakest point of the system is not "the worker on one side, everyone
else on the other". The weakest cut splits all three parties apart.

**What failed.** We predicted that keeping track would add on top of the other two. It does under the XOR
arbiter (0.377 to 0.618) but adds exactly nothing under the AND arbiter (1.155 both ways). So keeping track
is not a general booster; whether it helps depends on how the arbiter combines its inputs.

**What it means.** In this model the worker becomes part of the platform only through a two-way exchange
with the arbiter: putting intent in and reading the verdict back. Either half alone does nothing. Memory
helps only some arbiters.

**Limits.** Three nodes, one noise level, two arbiter rules, and one choice for how keeping track combines
with reading the verdict (AND). The client never gains skills here.
