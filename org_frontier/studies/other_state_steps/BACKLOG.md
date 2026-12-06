# Backlog: other_state_steps

1. Why does state 01111's step sit about 4.8 × 10⁻⁵ earlier than the ones-class formula at η = 0.15, but match it exactly at η = 0.30 (#1181) and η = 0.40? Derive a state-specific correction and test it at new η.
2. Bisect state 10000 at η = 0.15 between 0.4791247 and 0.4959177 (post-hoc: it is a 2-part cut at the first and a 5-part full partition at the second). Report the position and jump; then try to derive it from the table before any further η.
3. Joint-cut structure of state 00000: the MIP at the zeros-class windows is a 4-part cut of the three weight-1 parties (rows 2, 3, 4). Derive the step position for that joint cut (see also `weighted_step_test` backlog 1) and find where 00000 actually steps, if it does.
4. Five-party weighted rules.

Status: open as of 2026-11-30.

Nudge (2026-11-30): trigger CI after the atlas pin; no new results.
