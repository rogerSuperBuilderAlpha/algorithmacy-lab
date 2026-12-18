# The cancel rule starts to harm between a cutoff of 0.01 and 0.03

*2026-12-14 · study: `org_frontier/studies/crossover_tol_high/`*

A hub listens to a few voters and decides, and the voters copy the hub. For some pairs of rules the cheapest way to break the group up changes at one noise level, the crossover. We predict that level from a series, written as a fraction. The fraction can have a false answer sitting right next to a gap, and our fix drops any answer closer than a cutoff to a gap. A test we have not published yet found no harm from the fix at any cutoff up to 0.001. Here we wrote down first that harm would appear somewhere above that, and tested cutoffs of 0.001, 0.003, 0.01, 0.03 and 0.1 on 5,668 pairs of rules we had not run, scoring the 737 crossovers whose value had not appeared in earlier tests.

## What we found

- **Harm starts between 0.01 and 0.03.** The longer fraction was right at 734 of 737 for every cutoff from 0.001 to 0.01, with no harm. At 0.03 it lost 4 (one crossover value), and at 0.1 it lost 14 (three crossover values) while still repairing 17.
- **The shorter fraction held out longer.** It lost nothing up to 0.03 and lost 2 at 0.1.
- **A wider cutoff gained nothing.** On the new crossovers, everything the fix repairs is repaired by 0.001: 19 cases for the longer fraction, 18 for the shorter.
- **Why harm starts there:** a true answer sitting close to a gap is dropped by a wide cutoff. Among the harmed cases the closest was 0.017 away, so a cutoff of 0.03 reaches it.
- **At the widest cutoff the longer fraction was still better than no fix:** right at 718 against 715.
- **Two predictions failed.** We expected harm already at 0.01 (there was none), and at least 2% harm at 0.1 (it was 1.90%).
- **The software agreed.** At 8 switch points PyPhi's weakest cut changed exactly where predicted (largest error 7e-15). PyPhi's own answer matched the true weakest cut at 0 of 24 points, higher by up to 0.005. We did not study why.

## Why it matters

The cutoff can be anywhere from 0.001 to 0.01 without cost, so 0.001 is a safe choice and 0.01 is the edge of what we can show. Only 57 of the 737 crossovers had a false answer near a gap for the longer fraction, and the harmed ones are a handful of crossover values, so the test of harm is small. Next we will sweep between 0.01 and 0.03 and try a cutoff that depends on the distance to the gap.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_tol_high/FINDINGS.md).
