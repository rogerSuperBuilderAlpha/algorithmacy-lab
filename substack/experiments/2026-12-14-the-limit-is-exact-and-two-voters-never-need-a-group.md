# The 0.2581 limit is exact, and two voters never need a group

*2026-12-14 · study: `org_frontier/studies/theta_two_voters/`*

A hub listens to voters, and the voters copy the hub back, with some noise. Last time we mapped when a *group* of three voters can move the hub even though no single voter can, and found a limit: for one of the two rules, that never happens once the noise passes 0.2581. We had only checked that limit on a grid of settings. This time we proved it, and we asked the same question for two voters.

## What we found

- **The limit is a proof, not a grid result.** The hub flips from reading 0 to reading 1 at a threshold. We showed that, measured as a share of the way from the hub's average output to one half, this threshold sits further out the closer the hub's own output flip rate gets to one half, and that it never gets past about 41% of the way. That is exactly what limits the first rule. The same fact settles the other rule: it works at every output flip rate as soon as voters copy the hub wrongly more often than a cut-off that we now have in exact form (about 0.32 at the start of its range and 0.49 at the end).
- **With two voters, a pair never helps when neither voter does.** We proved that for any two-voter rule, if each single voter pulls away from the hub's next move then the pair does too. We checked all 16 two-voter rules at 200 noise levels with exact arithmetic: no exception.
- **The software agrees.** We ran 144 settings with exact PyPhi on the four two-voter rules that fit our model. Not one had a group moving the hub without a single voter doing so. The rule where the hub says yes only if both voters say yes was tight at all 36 settings, as predicted.
- **A tight system does not need every voter to pull away.** The rule where the hub says yes only if both voters say no was tight at 33 settings even though the pair, taken together, pulled towards the hub's next move. The pull was just too weak.
- **This time the software's own answer matched the true weakest cut at all 144 settings.** With three or more voters it often did not.

## Why it matters

The limit we gave Roger last time is now settled, and the first of the two rules has an exact answer for every setting. Two voters are the simplest case and show that a group effect needs at least three voters.

Numbers, the proofs and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/theta_two_voters/FINDINGS.md).
