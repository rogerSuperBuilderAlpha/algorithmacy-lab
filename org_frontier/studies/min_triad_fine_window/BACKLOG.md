# Experiment backlog after min_triad_fine_window

1. **Why the return is only at r = 1.** At r = 0.99 both top states (010, 020) have the pair {W,S};
   at r = 1.00 those same states have the whole trio. This tightens item 1 of the
   `min_triad_core_loss` backlog.
2. **A still-finer loss window.** The loss sits in (0.72, 0.73]. A 0.001 grid would only narrow
   an already 0.01 window and is not the next question.
3. **The exact matches and the non-monotone ordinal score** remain open from `min_triad_core_loss`.

None of these had been started when this study's PR was opened.
PR note: CI nudge after the b65a1970 atlas snapshot pin.
PR note: CI nudge after the a732bb3b pin that followed the catalog-stale README row.

PR note: CI nudge after the 73886e78 atlas snapshot pin.

PR note: CI nudge after the d3d39bc9 atlas snapshot pin.

PR note: CI nudge after the bb2ee246 atlas snapshot pin.

PR note: CI nudge after the 546d8855 atlas snapshot pin.

PR note: CI nudge after the af3b623f atlas snapshot pin.
