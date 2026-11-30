# Experiment backlog after absdiff_core_loss

1. **Finer grid.** Place the two thresholds more tightly: uniform between 0.20 and 0.22, ordinal
   between 0.22 and 0.24.
2. **Why so early under uniform noise?** Compare the cause and effect repertoires at r = 0.20 and
   r = 0.22, especially at states 020, 121 and 222, where 121 still has the whole trio at 0.22 and
   the other two already have a pair.
3. **The min triad.** The min rule still had a full core at r = 0.4 in `ternary_ordinal_noise`.
   Does it ever lose it, and at what rate?

None of these had been started when this study's PR was opened.

PR note: CI nudge after the atlas snapshot pin and resync.
