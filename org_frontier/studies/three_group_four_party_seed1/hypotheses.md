# Hypotheses: three_group_four_party_seed1 (written before any run of run.py)

Question from `three_group_four_party`. On the seed-0 sample of 128 one-sided four-party rules, the three-group rule matched all 182 disjoint-union states and missed the one overlapping state, keeping every true pair and adding two extras. No containment state appeared, so the containment reading of the rule was not tested on that family. Does the same rule still hold on a fresh four-party sample that shares no rules with seed 0, and does a containment state appear this time?

Networks. 128 one-sided four-party rules, drawn by the same procedure as `four_party_ties.sample` and `three_group_four_party`, but with seed 1 rather than seed 0. Four parties P0..P3 copy a mediator S; S' = h(P0..P3), where every party is pivotal at exactly one of the two consensus states (all off, or all on). Node numbering: parties are bits 0..3, S is bit 4. Renamings are the 24 permutations of the four parties, with S held fixed. Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one new tie table per rule. Rules with effect-side ties are out of scope for H1–H7; they are counted separately.

A state is in scope if it has at least two distinct tied cause states and a non-empty binding set. Unions, leftover sets, the unique minimal feature set, and "overlapping" are as in `exclusive_set_one_sided`, `revised_exclusive_set`, and `three_group_four_party`. The three-group rule predicts the feature set as the complete three-group diagram on (U+ minus U-, U- minus U+, U+ ∩ U-): every unordered pair that joins two of those three groups. Empty groups are allowed. A containment state is an in-scope overlapping state in which one of the two unions is a nonempty proper subset of the other. On a containment state the three-group rule reduces to pairing the leftover of the larger list with the smaller list.

Disclosure of earlier peeks. I know the published seed-0 four-party results of `three_group_four_party` in full: 183 in-scope states, 182 disjoint-union matches, 1 overlapping miss (rule 1113356928, state 31) that was a strict superset, and 0 containment states. I also know the five-party three-group results of `revised_exclusive_set` and `three_group_fresh_overlaps` in full. Before writing these hypotheses I ran only the sampling procedure, with no PyPhi: the seed-0 sample of 128 four-party rules and the seed-1 sample of 128 four-party rules share no rules. I have not computed any seed-1 four-party tie table, union list, leftover set, feature set, or three-group diagram.

H1. For every in-scope overlapping state of the seed-1 sample, the three-group predicted feature set equals the unique minimal feature set (100%).
H2. For every in-scope disjoint-union state of the seed-1 sample, the same equality holds (100%).
H3. For every in-scope state of the seed-1 sample, the same equality holds (100%).
H4. For every in-scope containment state, the three-group predicted feature set equals the unique minimal feature set (100%). If no containment state appears, H4 holds vacuously and is reported as not tested.
H5. At least one in-scope overlapping state appears.
H6. If H1 is refuted, then on every overlapping miss the three-group prediction is a strict superset of the true feature set: it contains every true pair and adds at least one extra pair. (If there are no overlapping misses, H6 holds vacuously.)
H7. At least one in-scope containment state appears.

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. H4, if vacuous, is reported as not tested rather than as a positive confirmation of the containment reading. Anything else is post hoc.
