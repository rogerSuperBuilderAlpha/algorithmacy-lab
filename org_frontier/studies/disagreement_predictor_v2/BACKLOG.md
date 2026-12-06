# Backlog: disagreement_predictor_v2

1. Recall is 60% at three nodes and the precision is 64% at five: look for the feature that separates the missed three-node disagreements (the post-hoc counts are in FINDINGS) and refit on this study's 597 + 677 networks, then test on a new seed.
2. A tighter control than shuffled labels: refit with the stop position and link count permuted among networks of the same size, or a constant-probability baseline fitted per size.
3. Derive (not fit) why a stop early in the list and a reported cut that severs many links make a later lower cut likely; the hint is that a cut with fewer links has a bigger score magnitude for the same phi.
4. Structured networks: the reported phi was 0 (or about 1e-16) in 146 of 384 (reducible: all 48 pairs, 98 line networks); v2 needs a negative reported score. Find a rule for those, and test parity hubs with more people.
5. Predict from the first few cut values alone (the original backlog item), without PyPhi's reported cut.

Status: items 1-5 open as of 2026-11-28 (none started yet).
