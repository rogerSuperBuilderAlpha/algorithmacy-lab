# Noise on the output never flips the sign; noise on the input does

*2026-12-13 · study: `org_frontier/studies/output_noise_onset_equation/`*

Picture a hub that listens to a few voters and decides, while the voters copy the hub. Last time we found an equation for the exact
noise level where this setup's tightness (how strongly it is bound together) first turns negative, when the noise is in how the hub
**hears** the voters. This time we asked: what if the noise is in what the hub **says**, or in how the voters copy it?

## What we found

- **It never turns negative.** We worked it out on paper before running anything. With noise on the output, the hub's next move from
  "everyone says no" stays "no" as the most telling outcome, at every noise level. The sign flip we saw before needs the hub to be more
  likely to say "yes" than "no", and output noise below one half can never make that happen.
- **The computer agrees.** We checked eight voting rules with up to four voters, at 25 noise levels each, for both kinds of output noise:
  400 checks. Tightness was never below zero.
- **Two kinds of rules behave differently.** When any one voter can carry the vote, tightness stays positive, and is smallest at the highest
  noise we tried. For the five rules that need more than one ordinary voter, tightness is exactly zero at every noise level.
- **Where the noise sits matters.** Under input noise those same rules were positive and then turned negative. Under output noise they
  are simply zero.

## Why it matters

Where the noise enters a decision changes what kind of breakdown you get. Noise in how a coordinator hears people can push the setup
into a negative, self-undermining state. Noise in how it speaks, or in how people copy it, cannot. Next we want exact formulas for the
rules that stay positive, and to see what happens when both kinds of noise are present at once.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/output_noise_onset_equation/FINDINGS.md).
