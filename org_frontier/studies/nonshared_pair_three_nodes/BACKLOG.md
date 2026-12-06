# Backlog after nonshared_pair_three_nodes

1. **Test the three-clause rule on five-party count profiles.** That family should be able to host K_{2,3} if a two-list rule is right. The stored `five_party_ties` rows do not include the tie tables, so a new PyPhi run is required.
2. **When does the intersection clause fire?** It was used once here (network 380, state 3) and once in `two_clause_three_nodes` (A-693, state 1), both times when one union list was all three parties. Pre-register that predictor on a new sample.
3. **Does the leftover-pair clause generalize when lists are larger than two?** At five parties an overlap might share one party among lists of size three; write down the exclusive-set version (the complete bipartite graph between U+ minus U- and U- minus U+) before looking.

Status: none of these has been started yet (as of the atlas pin a96b0a34 on PR #1215).
