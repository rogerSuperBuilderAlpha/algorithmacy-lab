# weighted_cut_predicate_six_party — backlog

- **Six voters (seven nodes).** Five voters are now exhausted (90 rules). One seven-node run took
  133.5 s, so a six-voter test needs a small pre-chosen set (≈10 rules × 2 η ≈ 22 min at --jobs 2).
  Pick six-voter rules where the formula's I* has two or more voters of different weights.
- **Second-order P_v2.** Replace the leading-order ranking with the formula evaluated at a fixed small
  η, or add the next term, so ties and mixed-weight groups are decided structurally.
- **Other states and normalizations.** As in #1455's backlog: all-on state (duality), and a cut scheme
  without the per-link normalization.

