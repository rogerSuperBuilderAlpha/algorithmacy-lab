# Experiment backlog after absdiff_fine_grid

1. **Why so early under uniform noise?** Compare the cause and effect repertoires at r = 0.200 and
   r = 0.202, especially at states 020, 121 and 222, where 121 still has the whole trio at 0.202 and
   the other two already have a pair. This tightens item 2 of the `absdiff_core_loss` backlog.
2. **Why ordinal holds to 0.224.** The same comparison at r = 0.224 and r = 0.226, both top states
   020 and 222.
3. **The min triad.** Still open from `absdiff_core_loss`: the min rule still had a full core at
   r = 0.4 in `ternary_ordinal_noise`. Does it ever lose it, and at what rate?

A still-finer grid between 0.200 and 0.202 would only narrow an already 0.002 window and is not the
next question.

None of these had been started when this study's PR was opened.
PR note: CI nudge after the 4daf3048 atlas snapshot pin, and again after the b17ff96c pin that followed the catalog-stale README row, and after the ab81b6cb pin that followed the catch-up to #1239.
PR note: CI nudge after the 4b503b45 atlas pin (catch-up to #1242).
