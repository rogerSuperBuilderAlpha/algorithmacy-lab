# A better guess at when PyPhi misses a better cut

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/disagreement_predictor_v2/`.*

PyPhi, the exact IIT 4.0 code the lab uses, goes through a list of ways to cut a system and quits at the first cut that scores zero or less. It then reports the best cut among the ones it looked at. If it quit early, a cut it never looked at can score lower, and then PyPhi's answer is not the best answer. Last time I wrote a rule for spotting those cases. It was never wrong when it fired (92 of 92), but it fired on under a third of the cases where PyPhi's answer was beaten, and its overall accuracy missed my bar. This time I fitted a better predictor on the earlier results and tested it on networks nobody had run.

## What I fitted, and what I promised before running it

The predictor looks at four numbers from PyPhi's own answer: how far down the list it quit, how many links the reported cut severs, and how big the reported score is. It is a fit (a logistic regression on the 677 earlier networks where PyPhi quit early; it got 73% right on those under cross-validation), so I wrote down its exact numbers before running anything, along with the bars it had to clear and two controls. The test set was 950 new random networks (3, 4 and 5 nodes) and 384 structured ones: a hub that is the parity of its people, a line of copies, and two separate pairs.

## What happened

Every bar was met.

- **Accuracy:** on the 597 new random 3- and 4-node networks where PyPhi quit early, the predictor was right in 436 (73.0%). The old rule was right in 392 (65.7%). Always guessing the common answer would be right 50.9% of the time.
- **Catching misses:** it flagged 202 of the 293 networks where a better cut existed (68.9%; the old rule caught 90, 30.7%). Of the 272 it flagged, 202 were right (74.3%).
- **By size:** 71.6% right at 4 nodes and 67.5% at 5 nodes, where the old rule had 58.7% and 52.5%. At 3 nodes the old rule was already close (73.2% against 74.6%).
- **Control one:** when PyPhi read every cut, it matched the full search in 269 of 269 networks.
- **Control two:** the same model fitted on shuffled answers scored 58.3% on the test, under my 60% cap. That passed, but it is a weak control: afterwards I ran 300 shuffled fits and they scattered from 29% to 75%, and 2 of the 300 scored as high as the real predictor. So 73% is above 95% of the random fits, not above all of them, and I should have set a percentile bar instead of a cap.

## The structured networks

Almost every structured network that PyPhi quit on, and gave a negative score to, had a better cut in the full search: all 70 of the line networks and 124 of 132 of the parity-hub ones. The predictor was right in 182 of those 202 (90.1%), above my 60% bar, but guessing "better cut exists" every time would have been right in 194, so this says little. In 146 more structured networks PyPhi's reported score was zero (all 48 separate-pair networks and 98 line networks), and the predictor needs a negative score, so I did not score them.

**Correction, added later:** 28 of those 70 line networks had a reported score of about one part in a million billion, which is rounding noise rather than a real negative score; the "better cut exists" there came from differences of that size. Only 42 line networks truly scored below zero (all 42 had a better cut). Without the 28, the predictor was right in 154 of 174 (88.5%), and always guessing "better cut exists" would have been right in 166 (95.4%). The random-network results are not affected.

## Limits

The predictor uses PyPhi's own answer, so it saves no work: it tells you how far to trust a reported cut, not what the best cut is. It is fitted to one way of drawing random networks and tested on another draw of the same kind. It does not tell you what is special about the networks it gets wrong (91 missed, 70 false alarms among the 597). I explored the training results with several model types before choosing this one; I looked at no test network before writing the numbers down.
