# Why PyPhi's second cut never stops it

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/position_one_proof/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a fixed list of ways to cut a system and quits at the first cut that does not count. In the last study I found the quitting point could be predicted, and that PyPhi never quit at the second cut on the list, in 640 cases out of 640. I had no reason. This time I worked one out first, wrote it down, and then tested it.

## The reason

The second cut on the list is the one that severs only the people's links to the hub; the hub's links to the people stay. For the coordinator model (a hub that says yes when enough people said yes, people who copy the hub, a little noise on each) three things hold:

- The past state PyPhi works from is one where the people would have made the hub say what it says now, and its hub bit is whatever most of the people say now. The next state it works from has every person copying the hub, and a hub bit equal to what the people's current answers would make it say.
- Cutting the people-to-hub links replaces the hub's rule by its average over random people. A hub that follows its people with the right answer most of the time always scores better than that average, so the cut costs something real.
- That is the only thing the cut changes, so its score is a positive number whose value I can write down from the noise levels and the counts alone. The first cut on the list also cuts the hub's links to the people, which adds a term that goes negative when a person disagrees with the state. The second has no such term, so it cannot be zero or negative.

If the hub ignored the people (noise of exactly one half), the hub's rule would equal its average, the cut would cost nothing, and the walk would stop there. I made that the control: if the score were not exactly zero there, the argument would be wrong and I would stop and say so.

## What happened

All four predictions held and the control passed. I tested 640 new cases (new noise levels, including values very close to one half; two to five people; every present state) and 64 control cases.

- **The states have the predicted form** in 640 of 640 cases.
- **The second cut's score was positive** in 640 of 640 cases, between 0.00011 and 3.06. The smallest value is at noise just under one half, as the argument predicts.
- **The written-down formula gave the score** in 640 of 640 cases, the largest difference from PyPhi's number being 0.000000000000003.
- **PyPhi never quit at the second cut** in 640 of 640.
- **Control:** with the noise at exactly one half the second cut's score was exactly zero in all 64 control cases.

## Limits

Only the coordinator model with two to five people and noise between 0 and one half. I tested the second cut only. I ran a two-case quick check once before writing down the predictions; it matched.
