# Where a group of voters can move the hub when no single voter can

*2026-12-14 · study: `org_frontier/studies/set_only_reach/`*

A hub listens to three voters, and the voters copy the hub back, with some noise. We measure how tightly the setup holds together with one number, Φ (tightness). Tightness turns negative when cutting some voters off would move the hub's own reading towards its next move. Last time we found two three-voter rules where *no single voter* does this but *a group* does. We called them X and Y. The open question was where, exactly, in the settings (how often the hub's own output is flipped, how often a voter copies the hub wrongly, and how noisily the hub hears the voters) these two cases really occur.

## What we found

- **There is a simple rule for the settings.** One number, built from the hub's settings, tells us which way the hub reads. It is a cut-off on how often a voter copies the hub wrongly. Rule X needs the hub to read 0, which happens when voters copy wrongly less often than the cut-off. Rule Y needs the hub to read 1, which happens when they copy wrongly more often than its cut-off.
- **Rule X stops at a noise level of 0.2581.** Past it, no setting makes the hub read 0 and also let the group of three move it. This holds for any output flip rate and any voter copying error. The reason is simple: the group case needs the hub's chance of saying 1 to be above its average, yet still below the line where the hub starts reading 1. That gap is narrow, and the hub's chance climbs through it as the noise grows. The widest the gap can ever be is about 41% of the way from the average to one half; the hub's chance reaches that point at noise 0.2581.
- **Rule Y never stops.** Its whole noise range works, but it needs voters that copy the hub wrongly almost half the time: more than 32% at the start of its range and more than 49% at the end.
- **The software agrees.** We ran 82 settings with exact PyPhi. At all 35 settings the rule says should work, a group moved the hub and no single voter did. At the 35 settings just on the other side of the line, and at 12 settings past 0.2581, a single voter moved the hub instead.
- **The software's own answer did not always match the true weakest cut.** It had the right sign at all 82 settings and the same value at 41. At the rest it was less negative than the true minimum. We report this but did not study why.

## Why it matters

Our last report said rule X worked only up to 0.256 and Y up to 0.3815. Those came from a coarse scan and were too low. The real limits are 0.2581 for X and the end of the range, 0.382, for Y.

Numbers, the formula and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/set_only_reach/FINDINGS.md).
