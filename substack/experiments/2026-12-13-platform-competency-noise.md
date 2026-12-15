# The worker joins the system at every noise level, and keeping track never helps an AND arbiter

*Experiment post, 13 December 2026. Study: `org_frontier/studies/platform_competency_noise/`.*

Last week's experiment (`platform_competency_triad`) tested a platform with three parties: an automated
arbiter, a worker and a client. The worker only became part of the system when it did two things together:
told the arbiter what it wanted, and read the arbiter's verdict. Keeping track of earlier rounds added
something only when the arbiter combined its inputs with XOR (it switches on when exactly one input is on),
not with AND (it needs both). That was at one noise level, where each party gets its answer wrong 10% of the time.

The question here: was that an accident of the 10% noise level? We reran the same eight combinations of
worker skills, under both arbiter rules, at noise levels from 1% to 40%. We wrote down five predictions before running.

**All five held.**

- Without both of the two core skills, the system never hangs together: Φ (integrated information) is zero in
  all six other combinations at every noise level.
- With both, Φ is above zero everywhere. Under AND it falls steadily from 1.899 at 1% noise to 0.090 at 40%.
- Keeping track added exactly nothing under the AND arbiter at all six noise levels.
- Under the XOR arbiter keeping track always added something, but less as noise rose: +0.468 at 1% noise,
  +0.242 at 10%, +0.002 at 40%.

**What it means.** The earlier result is not a quirk of one noise level. Stating intent and reading the verdict
are both needed, at any noise. Whether memory helps depends on how the arbiter combines its inputs, and when
the platform is very noisy memory helps almost not at all.

**Limits.** Same three-party model as before, one way of combining memory with reading the verdict, and no
noise above 40%.
