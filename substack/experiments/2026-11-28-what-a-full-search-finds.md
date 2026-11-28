# What a full search of every cut finds that PyPhi's shortcut does not

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/full_search_cut/`.*

Two studies back I found that PyPhi, the exact IIT 4.0 code the lab uses, does not try every way of cutting a system in two. It tries them in a fixed order, quits at the first cut that does not count (one whose score is zero or negative), and reports the best of the cuts it has seen. The obvious question was: how often does that shortcut give a different answer from trying every cut? This study does both and compares them.

I wrote down predictions first. For the coordinator model (a hub that counts yeses, a few people who copy it) I predicted the answer in each of 384 cases from a short rule. For networks with no structure at all I made 300 random ones (three or four nodes, random odds for each node, random current state) and wrote down only claims that need no model, plus one guess.

## What happened

Nine of ten predictions held. One failed as I wrote it.

- **The shortcut and the full search disagree a lot when the answer is negative.** In the coordinator model, PyPhi's reported score is higher than the best score any cut gives in 316 of 384 cases. I had predicted 316 exactly. In 306 of them the reported strength of the cut differs too. For example, with three people who all must say yes and the present state 1101, PyPhi stops at the third cut and reports -0.0895; trying every cut finds one at -0.7554.
- **"Exactly zero" is often a trap.** In 50 of the 384 cases PyPhi reports exactly 0 because it stopped on a cut whose value is zero, while a full search finds a strictly negative value. I had predicted 50.
- **The yes-or-no verdict never changes.** Whether the score is positive was the same under both methods in all 384 coordinator cases and all 300 random networks. Those checks are close to a proof: if nothing makes PyPhi stop it has looked at every cut, so it IS the full search, and if something does make it stop, the answer is already not positive. I count them as consistency checks, not tests.
- **Random networks disagree on the size, too.** In 103 of 300 (34%) the full search finds a lower score than PyPhi reports. My range guess was 2% to 40%, with no model behind it; it held, but near the top. Every one of the 103 is a network where PyPhi's score is zero or negative.
- **The prediction that failed.** I said that the cut a full search picks would be in the set my rule predicted in at least 90% of the coordinator cases. It was in 329 of 384 (85.7%). All 55 misses are cases where PyPhi's chosen past state is not the one my tie rule picked, from the rounding noise found in the study before. After the run I re-ran my rule with the states PyPhi really chose, and it then covered 384 of 384. That is a fit made after seeing the result, not a new test.

## One slip in my own run

My first run compared the scores as plain numbers, but PyPhi treats two scores that agree to its precision as equal and then takes the stronger cut. In one case that made my answer differ from PyPhi's. I fixed the script to use PyPhi's own comparison and re-ran everything; the first run's numbers are kept in the results folder. Predictions were not changed.

## Limits

Only the coordinator model with two to five people and random networks of three or four nodes. The full search is over the same list of cuts that PyPhi walks, at the state PyPhi specifies. I printed every cut's value for two cases after the first run to find the cause of the misses, and ran a two-case quick check once before the full run.
