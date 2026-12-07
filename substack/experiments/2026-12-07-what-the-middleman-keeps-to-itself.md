# What the middleman keeps to itself

*Experiment post, 7 December 2026. Study: `org_frontier/studies/opacity_hidden_state/`.*

Picture two people who can only reach each other through a platform. Each of them sees what the platform
shows them. But the platform may also keep something they cannot see: a memory of what it did last time, or
an internal step it runs before it answers. We wanted to know what that hidden part does to how tightly the
three-way exchange hangs together, using the same measure of integration (Φ) the lab uses elsewhere.

We built every possible simple rule for the platform's visible output: 256 rules that read the two people
and the hidden part. In one version the hidden part remembers the platform's last output. In the other it is
a hidden step that combines what the two people sent. Then, for each rule, we measured two things: how
integrated the visible three-way exchange is when the hidden part is treated as fixed background, and where
the most integrated piece of the whole system sits once the hidden part is counted.

What we found:

- **The whole system holds more than the visible exchange shows.** In 212 of the 240 rules that use the hidden
  part, the full system was more integrated than the part the two people can see. In none was it less.
  This held for both versions.
- **With memory, the core often moves into the platform.** In 94 of 232 cases with any integration (about 4
  in 10), the most integrated piece included the platform's hidden memory and left out at least one person.
  In 42 cases it was the platform alone, visible and hidden parts together. We predicted at least 1 in 4, so
  this held.
- **With a hidden step, it mostly does not.** Only 31 of 238 (about 1 in 8) did the same, and never the
  platform alone. Here the core usually shrank to one person plus the platform. Our prediction failed for
  this version.
- **Our test for whether the hidden part lowers what the people share failed.** We planned to compare
  middle values, but most rules give zero integration either way, so both middle values were zero. The
  averages did fall (from 0.56 to 0.15 with memory, and to 0.34 with a hidden step), but that is a
  description after the fact, not the result we set out to test.

A check came first: when the platform ignores its hidden part, the visible exchange scored exactly what the
plain three-person setup scores, in all 16 such rules in both versions.

The short version: a platform with hidden memory tends to pull the most integrated part of the exchange
toward itself, and away from the people using it. A platform with a hidden processing step mostly does not.
