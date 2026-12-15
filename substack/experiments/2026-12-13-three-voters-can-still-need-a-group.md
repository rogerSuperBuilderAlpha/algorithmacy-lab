# Three voters can still need a group

*2026-12-13 · study: `org_frontier/studies/three_voter_sets/`*

A hub listens to voters, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). Last time we found that tightness can be negative because a group of voters, and no single voter, would nudge the hub towards its own next move. All our examples had four voters. This time we asked whether three voters can do it too, and wrote the answer down before running anything.

## What we found

- **Yes, for two decision rules out of 26.** We checked all 256 three-voter rules by exact algebra. Only two kinds of rule (and their mirror images) ever have a setting where a group matters and no single voter does. In one, the rule says yes when exactly one voter says yes; there all three voters are needed. In the other, the rule says yes when the first two voters say yes together, or when all three say no, or when all three say yes; there a pair is enough.
- **The windows are narrow.** For the first rule it happens when the voters' noise is between 0.191 and 0.333, for the second between 0.314 and 0.382. The first can only be reached for noise up to about 0.26, because past that the hub's own next move changes.
- **The software agreed everywhere.** Each of the 29 settings we predicted for these two rules was a case of a group moving the hub when no single voter does. None of the other 792 three-voter settings was. The sign of tightness followed our formula for every voter group at all 1,171 settings.
- **Cutting all voters at once has a one-line test.** It pushes the hub towards its next move exactly when the hub's chance of yes lies above the average chance and below the threshold that decides the next move. That held at all 164 settings that fit and at none that did not.
- **Triples have a shorter test.** Three numbers decide it: the three single effects, the three pair effects and the triple effect. The triple pushes the hub when u²·(triple) + u·(pairs) > (singles), with u = ½ − noise. When no single and no pair pushes, the pair effects always add up to a positive number: 35 of 35 software settings and 8,552 of 8,552 cases over all four-voter rules.
- **The check for when voters can be judged one at a time now has two sides.** Last time we could only show it works when something pushes the hub. Now it also works the other way: where nothing pushes towards the hub's next move, tightness is positive, in all 80 such settings. Those settings exist for only two rules, AND (everyone says yes) and its mirror image.
- **The software's own answer did not always match the true weakest cut.** It had the right sign at all 1,171 settings and the same value at 911. At the other 260 it reported a different value. We report this but did not study why.

## Why it matters

Three voters are enough for a group to matter, but only for two rules and only in narrow windows. The triple test needs three sums instead of seven, and the one-line test for cutting all voters says when the hub's own chance of yes is in the gap that makes tightness negative. We tested three and four voters, one starting state and equally reliable voters.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/three_voter_sets/FINDINGS.md).
