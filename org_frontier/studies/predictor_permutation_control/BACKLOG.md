# Backlog (from predictor_permutation_control)

1. Pre-register a two-feature v3 (N_reported/(n-1), log10(-score)) and test it on a new seed against the same permutation nulls; the 70.6% here is a single post-hoc look.
2. Why N_reported/(n-1) and the score size carry the prediction and the stop position does not: derive it from how the full search can find a lower key after a late stop.
3. Four nodes is the weak size (65.1%, interval 59.9% to 69.9%): a size-specific check on a larger fresh four-node set (pre-registered).
