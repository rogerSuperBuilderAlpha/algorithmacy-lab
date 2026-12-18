# A longer series fixed almost every remaining miss, and showed the cancel rule's cutoff is too tight

*2026-12-14 · study: `org_frontier/studies/crossover_pade55/`*

A hub listens to a few voters and decides, and the voters copy the hub. Adding a voter can raise or lower the noise level at which the cheapest way to break the group up changes, and for some pairs of rules the effect flips at one noise level, the crossover. Our last test left 156 cases where the series version of the prediction, with its cancelled-root fix, was still wrong, mostly at low noise. Here we wrote down first that using a longer series (11 terms instead of 9) with the same fix would repair most of them, and tested it on those 156 cases and on 2,165 crossovers of rule pairs we had not run.

## What we found

- **It repaired 140 of the 156 leftover misses** (89.7%; we had predicted at least 75%). The 16 that remain are two function pairs at noise 0.2007 and 0.2012, right at the edge of the range we scan.
- **On fresh pairs the longer series was within 0.002 at 2,153 of 2,165 crossovers (99.45%)**, against 2,024 for the 9-term version. Below noise 0.25 it missed 12 of 417 where the shorter version missed 126; above 0.25 it missed none of 1,748.
- **The cancel rule is still needed:** without it the longer series was right at 2,119, with it at 2,153.
- **Two predictions failed.** We expected the longer series to be closer than the shorter one on at least 90% of the leftover cases, and it was closer on 89.5%. We also expected it to lose nothing the shorter one had right, but it lost one function pair (2 rows): a false answer and a gap in the fraction sat 0.00027 apart, and our rule only drops pairs closer than 0.0001. Another 63 crossovers had such pairs, the widest 0.000098 apart, so the cutoff is on the edge.
- **How new are these cases?** Most of the 2,165 crossovers are the same function pairs as before under other labels: 469 (323 distinct values) are new, and the longer series was right at 467 of them.
- **The fraction-based formula held again:** within 0.002 at 2,321 of 2,321 crossovers (largest error 0.00044).
- **The software agreed.** At 8 switch points PyPhi's weakest cut changed exactly where predicted (largest error 7e-15), and the order of the two switch points reversed across the crossover at both pairs. PyPhi's own answer matched the true weakest cut at 0 of 24 points, higher by up to 0.0017. We did not study why.

## Why it matters

The longer series plus the cancel rule predicts the crossover to within 0.002 at almost every case we built, but the fraction-based formula is still the one to use right at the edge of our range (noise 0.20 to 0.21), and the cutoff of the cancel rule needs its own test. Next we will sweep that cutoff.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_pade55/FINDINGS.md).
