# Recommender exploration helps niche creators a little — but rarely makes the whole system one piece

*Algorithmacy lab, experiment notes — December 18, 2026*

A new, niche creator has no engagement history, so a recommender that ranks by popularity never shows them. Two common fixes are to make the recommender explore more, and to let creators reach users directly through subscriptions or RSS. We asked what each fix does to the causal structure of the recommender ecosystem.

We modeled four parts — User (`U`), Niche Creator (`C`), Recommender Bandit (`R`), and Popularity Prior (`P`) — and swept the bandit's exploration rate (`e_exp`) and the strength of a direct creator–user subscription channel (`d`), each from `0` to `1`, under three ranking rules (`AND`, `XOR`, `MAJ`), plus five noise levels. That is 147 exact systems and 9,888 exact IIT 4.0 calculations. All six predictions were written down before running anything.

## What we found

- **At cold start the niche creator is always left out, but the rest usually settles into a user–recommender pair.** With no exploration and no subscription, creator inclusion is **0%** in all three rules. Only `XOR` locks into the popularity triad `{U, R, P}` (100% of positive states); `AND` and `MAJ` mostly pick `{U, R}` (75% of positive states each). Our prediction that the popularity triad would dominate was refuted.
- **Moderate exploration gives a small interior peak.** With no subscription, four-part integration peaks at `e_exp = 0.5` in every rule (`AND 0.011561`, `XOR 0.038458`, `MAJ 0.007015` bits) and is zero at both `e_exp = 0` and `e_exp = 1`. But the four-part whole is never the strongest complex along this line: the ecosystem splits into pairs and triples around the recommender.
- **Direct subscription rescues the creator only sometimes.** With full subscription and no exploration, creator inclusion reaches `75%` in `MAJ` and `50%` in `XOR`, but only `43.75%` in `AND`. Subscription builds a direct `{U, C}` pair in `AND` (`43.75%` of states) and `MAJ` (`75%`), but in `XOR` it pulls the recommender in too: `{U, C, R}` wins all positive states. The four-part whole never wins here.
- **Parity (`XOR`) integrates most.** Across the grid, `XOR` has the highest average four-part integration (`0.042260` bits vs `AND 0.011822`, `MAJ 0.005926`). The four-part whole is the unique strongest complex only in `XOR`, at low exploration plus strong subscription (`(0.25, 0.75)`: `18.75%` of states).
- **The patterns hold under noise** up to `eps = 0.30`, and everything collapses at `eps = 0.50`, as the controls required.

## PyPhi notes

Running these experiments surfaced six reproducible PyPhi 4.0 issues, logged with file and line references in `results/pyphi_audit.json`. Examples: omitting the connectivity matrix makes PyPhi assume every node is connected and run `23.7x–38.2x` slower on decoupled cold-start cases (`pyphi/network.py:94-106`); a tiny `1e-6` exploration weight is treated as a real connection and slows the calculation `39.5x–81.3x` (`pyphi/tpm.py:473`); and `PRECISION = 6` turns `2` positive states into `14` on `MAJ` at that tiny weight. No PyPhi source file was modified.

## A caution

This is a minimal four-part binary model, not a fitted recommender. Two of six pre-registered predictions were refuted, which is useful: the cold-start lock and the subscription rescue both depend on the ranking rule more than we expected.

*Method details, code and every number:* [`org_frontier/studies/recommender_exploration_cold_start_n4/`](../../org_frontier/studies/recommender_exploration_cold_start_n4/).  
The calculation uses exact IIT 4.0 PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`); one unused helper library (`graphillion`) is replaced by a stub, disclosed in the study.
