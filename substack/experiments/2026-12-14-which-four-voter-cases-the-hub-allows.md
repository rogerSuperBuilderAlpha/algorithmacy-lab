# Which four-voter cases the hub's own reading allows

*2026-12-14 · study: `org_frontier/studies/four_voter_sigma_reach/`*

A hub listens to four voters, and the voters copy the hub back, with some noise. We measure how tightly the setup holds together with one number, Φ (tightness). Tightness turns negative when cutting some voters off would move the hub's own reading towards its next move. A recent scan found 770 setups (a voting rule, a noise level and a direction) where no single voter, no pair and no triple does this but all four together do. It did not check whether the hub can actually read the way those setups need. The hub's reading depends on how often its own output is flipped and how often a voter copies it wrongly. So we asked: for how many of the 770 is there some choice of those two numbers that works, and which choices?

## What we found

- **324 of the 770 can work; 446 cannot.** The 324 are 32 of the 73 distinct kinds of case (kinds that differ only by renaming voters, or by swapping 0 and 1, count once).
- **Two numbers are enough to tell.** For a rule, count how often it says 1 across all inputs (f), and how often it says 1 when all four voters read 0 through the hub's hearing noise (τ0). Take the rule in the form that says 1 at most half the time (swap 0 and 1 if needed). Every one of the 324 then needs the hub to read 0, and the hub can do that only if τ0 sits less than 41% of the way from f up to one half. Nothing else about the rule matters. A brute-force search over 150 settings agrees with this on all 770.
- **Why 446 fail.** In 282 the rule says 1 less often than average when all voters read 0, so the hub always reads 0 but the case needs 1. In 128 it says 1 so often that the hub always reads 1 but the case needs 0. In 36 the rule says 1 exactly half the time and τ0 is on the wrong side of half.
- **Where the 324 work.** When voters copy the hub wrongly less often than a cut-off, which is between 0.29 and 0.50 depending on the rule and hardly changes with how often the hub's output is flipped. Past the cut-off the hub reads the other way, and the same rule becomes a case where a single voter is enough.
- **The software agrees.** We ran 604 settings with exact PyPhi: just inside the cut-off, all 128 settings needed all four voters and nothing smaller; just outside, and at corner settings of the 446, none of the 476 did, and a single voter was enough. The software's tightness had the sign the formula predicts for every group of voters at all 604 settings, and swapping 0 and 1 in the rule gave the mirror image at all 302 pairs.
- **One of our predictions was wrong.** We predicted the software's quick answer (`sia`) would at least agree in sign with the true weakest cut. At 8 settings of one rule it reports exactly zero while the true weakest cut is negative. At 12 other settings it reports a more negative number than our weakest cut. We report this but did not study why.

## Why it matters

The question left open by the last report is closed for four voters: a case that needs the whole group is real for 42% of them, and the test for which ones is two numbers. The next step is to replace the 0.01 grid of noise levels by exact ranges, as we did for three voters.

Numbers, the formula and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_sigma_reach/FINDINGS.md).
