# When a group of voters moves the hub and no single voter does

*2026-12-13 · study: `org_frontier/studies/set_flips/`*

A hub listens to four voters, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). Last time we found that tightness is negative exactly when cutting some set of voters would nudge the hub towards its own next move. We also found that checking voters one at a time is not enough. This time we asked: when does a set of voters do something that no single voter does, and can that be read off the decision rule? We wrote the test down first and ran it on 13 new decision rules and 278 settings.

## What we found

- **There is a short test for pairs.** Take two voters who each, alone, push the hub away from its next move. Together they push it towards that move exactly when (½ − noise) times their joint effect is bigger than the sum of their two single effects, counted the other way. Only the decision rule and the noise level go in. This matched the software's answer for all 1,119 pairs we tried, and 45 of those pairs did flip the sign.
- **The joint effect has to be big.** Because (½ − noise) is under a half, a flipping pair needs a joint effect more than twice as large as the two single effects together. In the 45 cases it was between 2.6 and 14 times.
- **Larger sets follow the same pattern.** For any set of voters, add up the effects of each of its sub-groups, each weighted by (½ − noise) to the power of the group's size. If the total pushes towards the hub's next move, tightness is negative. That matched the software for all 4,170 sets we checked.
- **How often it matters.** At 56 of the 278 settings a set of voters pushes the hub towards its next move while no single voter does, so the one-voter-at-a-time check gives the wrong sign. At 34 of them a pair is enough; at 22 it takes three voters. We never needed four. These are on 7 of the 13 rules, which we picked because they showed the effect, so 56 of 278 is not a rate for all rules.
- **When one-at-a-time is exact.** If no group of two or more voters pushes the hub towards its next move, then no set can do what no single voter does. That held at the 6 settings where it applies. It almost never applies: two of 1,547 untested four-voter rules had any such setting.
- **It held at the edge.** At 44 settings we set the noise so that a pair's effect lay just above or just below the flip point. The sign of tightness followed it at all 44, as close as 0.00005.
- **The software's own answer did not always match the true weakest cut.** It had the right sign at all 278 settings, and the same value at 160. At the other 118 it reported a different value. We report this but did not study why.

## Why it matters

When voters interact, you cannot judge each voter alone. The test says exactly how much the pair has to interact, and how much weight a set carries as it grows. We tested four voters, one starting state and equally reliable voters; three-voter rules produced no such case on our settings, so we do not know whether they can.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/set_flips/FINDINGS.md).
