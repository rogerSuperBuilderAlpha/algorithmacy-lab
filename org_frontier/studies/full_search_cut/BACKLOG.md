# Backlog: full_search_cut

1. Predict which networks have a full-search score below PyPhi's from the first few cut values alone (the random networks: 34% of 300).
2. Check whether a different cut order (for example cheapest cuts first) gives PyPhi's reported cut equal to the full search more often, using the closed form of `early_stop_rule`.
3. Run the full search on larger random networks (5 nodes) and on structured networks other than threshold hubs (parity hub, ring).
4. Examine how the verdict "phi positive or not" would change if PyPhi did not stop early: it never changed here, and there is a short argument for why; test it on networks where some cut has phi exactly 0 and others are negative.

Status: items 1-4 open as of 2026-11-28.
