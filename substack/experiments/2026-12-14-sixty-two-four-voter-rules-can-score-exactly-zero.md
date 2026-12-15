# Sixty-two four-voter rules can score exactly zero

*2026-12-14 · study: `org_frontier/studies/four_voter_zeros/`*

A hub listens to four voters, and the voters copy the hub back with some noise. Last time we found two reasons a system can score exactly zero instead of above zero, and we checked every three-voter rule. This time we checked every four-voter rule.

## What we found

- **There are 25,988 four-voter rules that fit our model, and 993 of them can score exactly zero.** That is under 4%. Rules that differ only by renaming the voters count as one, and the 993 collapse to 62 kinds.
- **The two reasons are the same as before.** In 28 kinds both reasons apply, in 22 only the forward-looking one (a group's push is exactly zero), and in 12 only the backward-looking one (some voter can be swapped without changing the odds of the earlier state).
- **Every kind really does score zero.** We ran one rule from each of the 62 kinds through PyPhi at 292 settings. The rule predicted zero at 249 of them and the score was exactly zero at all 249. At the other 43, where a push is toward the hub's next move, the score was negative, as predicted.
- **The all-agree rule is not on the list.** With four voters it never scores zero, as we found last time.
- **The software's quick answer still sometimes misses the true weakest cut.** At 5 of the 292 settings, always where the score was negative. Where the score was zero, the two agree every time.

## Why it matters

We can now say, for any four-voter rule, whether it can score exactly zero, and which of the two reasons applies. All the checks are exact, not simulated.

Numbers, the proofs and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_zeros/FINDINGS.md).
