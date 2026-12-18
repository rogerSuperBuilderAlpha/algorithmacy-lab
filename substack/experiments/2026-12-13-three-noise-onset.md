# Noise in what the hub says and noise in how the voters copy pull the flip point in opposite directions, and we can predict where they cancel

*2026-12-13 · study: `org_frontier/studies/three_noise_onset/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the hub mishears the voters, tightness (how strongly the setup is bound together) goes negative once the mishearing passes a certain level.
We had found two other kinds of noise that move that level: mistakes in what the hub says move it earlier, and mistakes in how the voters copy the hub move it later. This time we turned on all three at once.

## What we found

- **The two earlier equations combine as they stand.** We wrote down the flip points for six rules at many combinations before running anything, using the hub-noise correction from one study and the copy-noise correction from the other, with nothing new added. All 63 predictions held: in exact calculations, tightness is positive just below each predicted point and negative just above it, within one hundred-thousandth.
- **The two effects do not simply add.** Adding the two separate shifts gives the wrong answer in the cases where copy noise is large (30%): the combined flip point lands later than the sum says, by up to 0.0002, which is more than the width of our check. In the seven cases where the two answers differ by that much, the exact calculation sided with the combined equation every time.
- **They can cancel, and we predicted where.** For six rule and copy-noise combinations, there is a hub-noise level at which the flip point returns to exactly where it was with no noise at all. For example, with two voters and 10% copy noise it is 8.2% hub noise; with four voters and 30% copy noise it is 1.9%. Exact calculations put the no-noise flip point inside our check in all six.
- **Sometimes they cannot cancel.** With two voters and 30% copy noise, even hub noise near 50% leaves the flip point later than with no noise, and the exact check agrees at 45%.
- **The sign flip is the same kind as before.** At every flip point the negative comes from the same side and the same cut as without noise, and its size matches the formula to the sixteenth decimal place.

## Why it matters

Different kinds of noise do not just pile up: hub noise brings the breakdown sooner, voter noise delays it, and at the right mix the two hide each other, so a setup can look unchanged while both are present.
We checked up to four voters, copy noise up to 30% and hub noise up to 45%. Next we will push both much higher and try five voters.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/three_noise_onset/FINDINGS.md).
