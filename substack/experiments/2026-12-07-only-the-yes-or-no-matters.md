# Only the yes-or-no matters

*2026-12-07 · study: `org_frontier/studies/ergodic_phi_ladder/`*

This morning we reported that in a complete set of 4,096 small three-person setups, the ones with a
higher integration score (Φ) also tend to have more ways to settle down. A setup "settles" when it
falls into a pattern it then repeats forever; some setups have one such pattern, some have several.

That left a question. The integration score is not just on or off. It comes in levels: zero, then
about 0.4, 0.8, 1, 2 and so on. Did the link mean "the higher the score, the more ways to settle"?
Or did it only mean "a score above zero goes with more ways to settle", with the size of the score
not mattering?

We wrote down our guess before running anything: only the yes-or-no matters.

## What we did

We rebuilt all 4,096 setups from scratch and got the same numbers as this morning, row for row.
Then we looked only at the setups with a score above zero (2,288 of them) and asked whether a higher
score still meant more ways to settle.

## What we found

It barely does. Among the setups with a score above zero, the link between score and ways to settle
was 0.05 on one measure and 0.09 on the other, on a scale where our bar was 0.20. Both are small.

The averages by level show why. Setups with a score of zero had a settling-variety measure of 0.23.
At the lowest non-zero level (about 0.4) it jumped to 0.56. At the next level (about 0.8) it fell back
to 0.39. It does not climb steadily.

And a simple yes-or-no — is the score above zero? — lined up with settling variety a little better
(0.36) than the full score did (0.35).

## What it means

The honest summary of this morning's result is: setups with any integration settle in more ways than
setups with none. How much integration they have does not add to that. Our guess was right.

## Limits

This uses the same 4,096 setups as this morning, so it explains that result rather than testing it on
new ones. Three levels had too few setups (under 30) to score. These are small computer models, not
real organizations.
