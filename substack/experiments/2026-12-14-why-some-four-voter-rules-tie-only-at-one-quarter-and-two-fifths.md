# Why some four-voter rules score zero only at one-quarter and two-fifths

*2026-12-14 · study: `org_frontier/studies/four_voter_ties/`*

A hub listens to four voters, and the voters copy the hub back with some noise. Last time we found 20 kinds of four-voter rule that score exactly zero only when the noise is 0.25 or 0.40, and nowhere else we looked. We did not know why. This time we do.

## What we found

- **A zero needs a small equation to balance.** Each tie is the point where a short polynomial in the noise level crosses zero. Its coefficients are small whole numbers, so the noise level has to be a simple fraction. Across all 25,988 four-voter rules that fit our model, the only simple fractions that work are 1/6, 1/5, 1/4, 1/3, 3/8, 2/5 and 5/12.
- **Only four of those ever give a zero score.** We checked every fraction with a denominator up to 40. Zeros that no simple rule explains appear only at 1/6, 1/4, 1/3 and 2/5. At 1/5, 3/8 and 5/12 the tie always comes with a push toward the hub's next move, so the score is negative.
- **That explains the 20.** They are the 15 kinds that tie at 1/4 and the 5 that tie at 2/5, because those are the only grid points (we had used steps of 0.01) that are on the list.
- **We had missed 55 more.** 1/6 and 1/3 are not multiples of 0.01. Two kinds tie at 1/6 and 53 at 1/3, so there are 117 kinds that can score zero, not 62.
- **PyPhi agrees.** We ran 175 settings. All 94 where we predicted zero were zero, including every one of the 55 new kinds. At the other 81, including every rule at a slightly different noise level, the score was never zero.
- **One thing we got wrong again.** When several earlier states are exactly equally likely, we expect PyPhi to pick the lowest-numbered. It did at 58 of 59 such ties and picked another at one. The score was still zero.
- **The software's quick answer still sometimes misses the true weakest cut.** At 8 of 175 settings, always where the score was negative. Where the score was zero, the two agree every time.

## Why it matters

The 62 kinds were an artifact of looking only at multiples of 0.01. Fractions with denominator up to 40 are now covered. Irrational noise levels are not, and neither are more voters.

Numbers and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_ties/FINDINGS.md).
