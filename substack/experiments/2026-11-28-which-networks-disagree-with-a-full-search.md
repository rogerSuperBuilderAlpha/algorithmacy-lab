# Which networks does PyPhi's early stop get wrong?

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/disagreement_predictor/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a fixed list of ways to cut a system and quits at the first cut that does not count. It then reports the best cut among those it looked at. A full search that looks at every cut sometimes finds a better cut, with a lower score: in my last study that happened in 103 of 300 random networks. This time I tried to predict which networks.

## What I knew and what I guessed

Two things are certain. If PyPhi never quit early, it looked at everything and cannot disagree with the full search; so only networks where it quit can disagree. And a cut's score is its value divided by the number of links it severs, so a reported cut that severs many links has a score close to zero, and a later cut with fewer links and a similar value would score lower.

From that I fitted a rule on the old 300 networks: predict a disagreement when the reported cut severs at least twice the fewest links any cut severs (2 x (nodes - 1)). On the old networks it was never wrong when it said yes (43 of 43) but it said yes for only 43 of the 103 disagreements. I also wrote a baseline with no fit: if the best cuts were scattered along the list at random, the chance of a better cut later is the share of the list PyPhi did not read. I expected that baseline to fail.

I wrote bars for both, plus a control: when PyPhi does read every cut it must equal the full search. Then I tested on 1,068 fresh networks.

## What happened

- **Said yes, was right:** every time the rule said yes, the full search was lower: 92 of 92 random three- and four-node networks, and 8 of 8 at five nodes (too few to count as a test).
- **Accuracy: refuted as written.** Over the 596 random three- and four-node networks where PyPhi quit early, the rule was right in 385 (64.6%) against my 65% bar. All 211 errors were disagreements it did not call. It was right in 73% at three nodes and only 56% at four, where it caught 17% of the disagreements.
- **The baseline failed, as I expected:** it predicted 522 disagreements and 303 happened.
- **Share:** 50.8% of the early-quitting networks disagreed (my window was 35% to 60%).
- **Control:** in all 391 networks where PyPhi read every cut, it equalled the full search.
- **Rings:** I tried 168 ring networks (each node copies its neighbour, with noise) as a first network that is not a hub. PyPhi never quit early in any of them, so there was nothing to predict. After the run I saw that the score is the same for every starting state at a given size and noise level; I did not explain that.

## Limits

Random networks of three to five nodes and one kind of ring. The rule is a fit that is precise when it speaks and misses most disagreements; the question of which networks disagree has no good predictor yet.
