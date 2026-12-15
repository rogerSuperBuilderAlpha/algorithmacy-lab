# Keeping track changes the shape, not the score

*Experiment post, 13 December 2026. Study: `org_frontier/studies/competency_ces/`.*

Last week we modelled a platform as three parties: the arbiter (the automated system that decides), the
worker, and the client. We gave the worker three skills one at a time: stating intent, reading the
verdict, and keeping track of the past. We measured one number, Φ, which says how much the three act as a
single system. Only stating intent plus reading the verdict made Φ positive.

Integrated information theory gives more than one number. It also gives a structure: a list of the
distinct things each part, or group of parts, specifies about the system's past and future, and how those
overlap. This week we asked whether that structure tells the same story as Φ. We wrote five predictions
down first and ran the same 16 models.

**What held.**

- Parts keep making distinctions even when there is no system. All 12 models with Φ = 0 still had some.
  So a rich-looking structure is not proof that the platform hangs together.
- Where the worker states intent and reads the verdict under an AND arbiter, the three-party system
  carries more structure than the worker–arbiter pair alone (3.35 vs 1.49).

**What failed.**

- We expected the one distinction that needs all three parties at once to show up whenever Φ was
  positive. It appeared in just one model: all three skills under the AND arbiter.
- We expected memory to leave the structure alone where it left Φ alone, and to grow it where it grew Φ.
  It did the opposite. Under AND, memory leaves Φ at 1.155 but the structure grows (from 4 to 6
  distinctions, and from 8 to 39 relations). Under XOR, memory raises Φ from 0.377 to 0.618 while the
  structure shrinks slightly and its relations nearly disappear.

**One more thing.** Last week's follow-up found one model where the worker–arbiter pair has more Φ than the
whole triad: all three skills under AND. That same model has the richest three-party structure of all 16
(4.35 vs the pair's 1.86). Φ says the pair is the core; the structure says the client still shapes a lot of
what the system is.

**What it means.** Φ and structure answer different questions. Φ asks whether the parties form one
system. Structure asks what that system specifies. A skill can change one without the other, so a
competency framework that tracks only one of them will miss part of what the skill does.

**Limits.** Three on/off parties, one noise level, two arbiter rules, one state per model.
