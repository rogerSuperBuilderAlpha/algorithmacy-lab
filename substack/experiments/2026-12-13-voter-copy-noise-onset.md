# When the voters copy the hub a little badly, the point where tightness flips sign moves later, and our equation says how much

*2026-12-13 · study: `org_frontier/studies/voter_copy_noise_onset/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the hub mishears the voters, tightness (how strongly the setup is bound together) goes negative once the
mishearing passes a certain level. We already know that noise in what the hub says moves that level a little earlier. This time the noise is in the voters' copies: each voter copies the hub's last
decision wrongly with some chance q.

## What we found

- **It moves the flip point later, by an amount we could predict.** The earlier equation had a "+1" that came from the voters being perfect copies of the hub. With sloppy copies that "+1" shrinks, by an amount that depends on q and on the number of voters. We wrote down the new flip points for six rules and five levels of copy noise (1%, 5%, 10%, 20% and 30%) before running anything.
- **Every one of the 36 checks held.** In exact calculations, tightness is positive just below each predicted point and negative just above it, within one hundred-thousandth of the prediction, for every rule and noise level (including no copy noise, which repeats the earlier result).
- **How much it moves depends on the rule and on q.** At 10% copy noise the move is tiny (under 0.001 even with two voters). At 30% it is 0.013 with two voters and 0.001 to 0.008 for the other rules.
- **Fewer voters, bigger move.** Among the any-one-voter rules, at 20% and 30% copy noise the move is largest with two voters and smallest with four (we did not set this as a test in advance).
- **The sign flip is the same kind as before.** At each flip point the negative comes from the same side and the same cut as without copy noise, and its size matches the formula to the sixteenth decimal place.

## Why it matters

Sloppy copying by the voters does not create the breakdown, and it does not change what kind of breakdown it is; it only pushes the mishearing level where it happens a little higher. Our check is limited to
copy noise up to 30% and up to four voters. Next we will push copy noise toward 50% and put all three kinds of noise together.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/voter_copy_noise_onset/FINDINGS.md).
