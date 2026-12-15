# A pull toward the hub's next move can be too weak to matter

*2026-12-14 · study: `org_frontier/studies/weak_interactions/`*

A hub listens to a few voters, and the voters copy the hub back with some noise. Last time we found setups that stay tight (the whole is more than its parts) even though the voters, taken as a group, pulled toward the hub's next move. The pull was just too weak. This time we asked exactly how weak is weak enough.

## What we found

- **The exact test is simple.** Take every possible group of voters. Ask: if these voters stop listening to the hub and answer at random, does the hub's next reading move toward where it is headed? If no group does that, the system stays tight. If any group does, it stops being tight. This test does not depend on how noisy the hub or the voters are; only the voter table and its noise matter.
- **Two voters who both need to say no (NOR) are the simplest case.** Each voter alone pushes away from the hub's next move, and the pair pulls toward it, but the pair's pull is always less than a quarter of the push the two singles give. So it can never win. PyPhi agreed at all 22 settings where the hub is headed to 1, and at both settings where it is headed to 0, where the sign flips and the system is not tight.
- **If every voter pushes the table's output the same way, the answer is known in advance.** Tables that only go up when a voter says yes (like "at least 4 of 5") are always tight, and the hub always heads to 0. We saw this at 156 of 156 settings, including "at least 4 of 5" at 12 of 12. Tables that only go down are tight only when the hub heads to 1: 134 of 134 yes, and all 18 settings with the hub headed to 0 were not tight.
- **If some voters push up and others push down, the system is never tight.** 184 of 184 settings.
- **For other tables it depends on the noise level.** In 17 cases the answer changed as the noise changed.
- **Our prediction that weak means tight was wrong at 40 settings.** There the system had exactly zero tightness, not more. In 24 of them a voter's push was exactly zero, a tie. In the other 16, which are all on the three-voter all-or-none rule, every group pushed away and the system still scored zero, and the zero came from the earlier-state side of the calculation, which the test does not look at. We did not work out that second case.
- **The software's quick answer still misses the true weakest cut at 149 of 932 settings,** always where the system is not tight. Where it is tight, or exactly zero, the two agree every time.

## Why it matters

We can now say, for any voter table where the voters push one way, whether a weak pull toward the hub's next move can break the system. For the rest, a short check decides it. Where that check is a tie, we found real exceptions and put them first on the list for next time.

Numbers, the proofs and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/weak_interactions/FINDINGS.md).
