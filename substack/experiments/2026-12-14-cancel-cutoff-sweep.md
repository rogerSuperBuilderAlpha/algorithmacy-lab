# A wider cutoff repaired more predictions and harmed none, up to the largest we tried

*2026-12-14 · study: `org_frontier/studies/crossover_tol_sweep/`*

A hub listens to a few voters and decides, and the voters copy the hub. For some pairs of rules the cheapest way to break the group up changes at one noise level, the crossover. We predict that level from a series, written as a fraction. The fraction can have a false answer sitting right next to a gap, and our fix drops any answer closer than a cutoff to such a gap. The cutoff was 0.0001, chosen from earlier data, and our last test found one case where a false answer 0.00027 from a gap slipped through. Here we wrote down first how the results would change at cutoffs of 0.00001, 0.0001, 0.0003 and 0.001, and tested them on 19,900 rule pairs, scoring only the 502 crossovers whose value had not appeared in either earlier test.

## What we found

- **No cutoff made a single prediction worse.** Harm was 0 at every cutoff, for both fractions, on the 502 new crossovers and on all 4,466.
- **The longer fraction was within 0.002 at 481 of 502 with no fix, 495 with a cutoff of 0.00001 or 0.0001, 497 with 0.0003 and 498 with 0.001.** The shorter fraction went 468, 476, 476, 478, 478.
- **Most of the gain came from the smallest cutoff.** 14 of the 17 repairs happen at 0.00001. Going to 0.0003 repaired two more (gaps of 0.00014 and 0.00019) and 0.001 one more (0.00076).
- **Two predictions failed.** We expected 0.001 to be too wide and to harm something; it did not, so we have not found the upper limit. We also expected the longer fraction to be right at 99% of the new crossovers at 0.0001; it was 98.61% (at 0.0003 it was 99.00%).
- **The four that remain wrong have no false answer near a gap,** so no cutoff can fix them; they are two function pairs at noise 0.2171 and 0.2001.
- **The software agreed.** At 8 switch points PyPhi's weakest cut changed exactly where predicted (largest error 9e-15). PyPhi's own answer matched the true weakest cut at 8 of 24 points, higher by up to 0.005. We did not study why.

## Why it matters

A wider cutoff is safe for every pair we built, so the 0.0001 we fitted was slightly too cautious. Only 27 of the 502 new crossovers had a false answer near a gap, so the test of harm is small, and we have not tried cutoffs above 0.001. Next we will sweep above it to find where harm begins.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_tol_sweep/FINDINGS.md).
