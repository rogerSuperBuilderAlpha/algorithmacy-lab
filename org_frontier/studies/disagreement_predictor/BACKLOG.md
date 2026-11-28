# Backlog: disagreement_predictor

1. Find a rule that also catches the 211 missed disagreements: R's precision is 100% but its recall is 30%. Candidates: the reported cut's score against the smallest possible score for its phi, the number of cuts with fewer links than the reported cut, and the stop position together with the link count.
2. Refit the threshold per network size on a training set that has more four- and five-node networks and test on a new seed.
3. Prove why every ring network (and its state-independent phi) never stops the walk, and find structured non-hub networks (parity hub, two disjoint pairs, a chain) that do stop it.
4. Predict from the first few cut values alone (without PyPhi's reported cut), as in the original backlog item.

Status: items 1-4 open as of 2026-11-28 (none have been started).
