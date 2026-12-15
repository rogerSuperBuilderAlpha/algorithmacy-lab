# The exact noise ranges for four-voter cases

*2026-12-14 · study: `org_frontier/studies/four_voter_eta_windows/`*

A hub listens to four voters through a rule, and the voters copy the hub back, with some noise. We measure how tightly the setup holds together with one number, Φ (tightness). Tightness turns negative when cutting some voters off would move the hub's own reading towards its next move. An earlier scan found 770 setups where no single voter, no pair and no triple does this but all four together do. That scan tried the hearing noise only in steps of 0.01. Last time we asked which of those the hub's own reading can match. This time we removed the steps: for each kind of setup, over exactly which range of the hearing noise does it happen?

## What we found

- **The 770 setups are 22 ranges.** Each kind of rule (kinds that differ only by renaming voters or swapping 0 and 1 count once) happens over one single range of noise, from 0.010 to 0.059 wide. The 0.01 steps missed none: every range holds at least one step. A separate scan at 1,000 noise values between the steps found exactly the points the ranges predict.
- **Every range starts at the same kind of place.** The group of four moves the hub's reading exactly when the hub's chance of saying 1, with all voters reading 0, lies on the far side of its average chance. So each range starts where those two chances are equal, which we can solve exactly.
- **The sign tells most of the story.** For a range to be one the hub can match, the rule must give the reading the hub says less often (after swapping 0 and 1 if needed). That rules out 10 of the 22 ranges, which hold 318 of the 770 setups on the steps. In the other 12 ranges (324 setups on the steps) the hub can match it, up to a limit: once the hub's chance of saying 1 is more than 41% of the way from its average to one half, no setting makes it read 0.
- **How far the ranges reach.** Seven of the 12 end at that limit (five different noise values: 0.168, 0.181, 0.196, 0.201 and 0.219). The other five end because a smaller group starts to move the hub first; one of them ends at exactly 1/3. The hub can match a four-voter-only setup from noise 0.0804 up to 1/3, and the step scan's highest value, 0.33, was just below the true top.
- **The software agrees.** We ran 452 settings with exact PyPhi. At all 130 settings inside a range the hub could match, a group of four moved the hub and no smaller group did. Just past a start, no group moved the hub, and tightness turned positive at every one of the 52 settings. Just past an end, a smaller group moved the hub, or the hub's reading flipped to the other value. Tightness was negative exactly when some group moved the hub, at all 452 settings.
- **The software's quick answer did not always match the true weakest cut.** Its sign was right at all 452 settings and its value was equal at 216; at the other 236 it was less negative than the true minimum, never more. We report this but did not study why.

## Why it matters

The steps in the earlier scan did not hide any four-voter case, and the exact top of the matchable range is 1/3, not 0.33. The next question is where tightness itself crosses zero, and how that compares with the start of each range.

Numbers, the formula and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_eta_windows/FINDINGS.md).
