# With equal numbers of each kind, the yes-or-no answer carries the link again

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_balanced/`*

We keep asking one question about four-person setups: do the ones that cannot be split into independent
parts have more ways to settle down? And if so, is it the yes-or-no fact of being unsplittable that
matters, or how strongly the setup is bound together?

Last time, with 1,200 random setups, the answer to the second part was a shrug. The yes-or-no answer
did slightly worse than our bar, but our uncertainty ran from clearly worse to clearly better. The
reason was simple: only about 1 in 12 random setups can be split. With so few of them, any test of
"split versus not split" is shaky.

So this time we drew setups until we had equal numbers of each kind: 100 splittable and 100
unsplittable, all new. We also built a larger set of 201 of each by adding the splittable setups we
already had. We wrote down our guesses and the exact sampling rule before writing any code.

## What we found

- **The link is real on both measures.** In the new balanced set, how strongly a setup is bound
  together tracks how many settling patterns it has (0.31) and how evenly it spreads across them (0.22).
- **The yes-or-no answer does almost all of the work.** Knowing only whether a setup can be split gets
  you 0.30 on the number of patterns and 0.20 on the spread. Our bar was 80% of the full measure; the
  yes-or-no answer clears it on both.
- **Inside the unsplittable group, strength barely matters.** Among unsplittable setups, being more
  strongly bound does not reliably mean more settling patterns.
- **Certainty needs the bigger set.** With 200 new setups, our uncertainty still just touches zero. With
  the larger set of 402, it clears zero on both measures. The larger set reuses earlier splittable
  setups, so a second fully fresh sample is the next step.

## Why it matters

Last round's "no" came from having too few splittable setups to compare against, not from a real
gradient. Once both kinds are equally represented, the picture is clear: what predicts more ways to
settle is whether a group can be split at all, not how tightly it is bound.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_balanced/FINDINGS.md).
