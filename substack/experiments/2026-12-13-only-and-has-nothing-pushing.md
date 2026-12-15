# Only one rule has nothing pushing the hub forward

*2026-12-13 · study: `org_frontier/studies/all_away/`*

A hub listens to voters, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). Tightness turns negative when some voter, or some group of voters, would nudge the hub towards its own next move if it were cut off. Last time we noticed that a rule where nothing at all pushes that way — no voter and no group — showed up only for one rule: AND, where the hub says yes only when every voter says yes. This time we proved it for any number of voters and tested it with five.

## What we found

- **It is a theorem.** For any number of voters and any noise below one half, the only rule where every voter and every group pulls away from the hub's next move is AND (or its mirror image). The proof fixes one voter at "yes", notices that what is left is the same kind of rule with one voter fewer, and works down to a single voter. The noise limit matters: above one half, even two voters have a second such rule ("both agree").
- **The algebra checks agree.** All rules with up to four voters, at 20 noise levels, and about 200,000 five-voter rules: only AND and its mirror image.
- **Five voters with the software.** For AND, tightness was positive at all 15 settings, and so was every partial measure for each group of voters. For six other five-voter rules close to AND, something always pushed towards the hub's next move. Adding just one extra "yes" to AND made tightness negative at all 45 settings.
- **Nothing pushing is enough, not needed.** Two rules ("at least 4 of 5" and a mix of AND and OR) had positive tightness at all 30 settings even though some voter or group did push the hub's way. The push was just too weak.
- **The software's own answer did not always match the true weakest cut.** It had the right sign at all 105 settings and the same value at 81. We report this but did not study why.

## Why it matters

The check from two studies ago — "if no group pushes the hub's way, look at voters one at a time" — has a positive side only for AND. For every other rule, at every setting, something pushes towards the hub's next move, and whether tightness turns negative depends on how strong that push is.

One correction to our own write-up: we predicted positive tightness at 54 settings; at 9 of them it was exactly zero instead. Details in the findings.

Numbers, the proof and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/all_away/FINDINGS.md).
