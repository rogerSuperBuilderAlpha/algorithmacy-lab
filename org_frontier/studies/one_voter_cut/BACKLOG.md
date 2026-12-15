# one_voter_cut — backlog

1. **Test the sign-aware edge rule on fresh points.** Post hoc, φ/E with the most edges for φ > 0 and the fewest for φ < 0 matches the all-cuts minimum at 180/180. Pre-register it and test it on new rules, including more tables with t(0) = 1 and negative Φ, and on non-symmetric tables where the one-voter cut depends on which voter.
2. **Which of the one-voter cut and the hub cut wins.** The hub cut gets an n-fold discount from the edge count, so it wins iff φ_hub < n·φ_iso. In the data it wins at the parity-like tables (XOR2, XNOR2, W02OF3, XOR4: 12 of 12 each) where randomising one voter already erases the table (τ_j = f). Derive the winner from the table alone and test it on tables with more than one weight class.
3. **The q → ½ regime.** There φ/E is the same for every |M| to rounding and PyPhi's tolerance-based comparison picks the largest φ (sia = tie rule at 180/180; a plain-float key differs at 17 points). Pre-register the winner and the size of Φ in that regime.
4. **Two-voter cuts.** ALLSAME4 at η = 0.22 is won by a cut of two voters (k = 2). Derive when classes with 1 < |K| < n win.

