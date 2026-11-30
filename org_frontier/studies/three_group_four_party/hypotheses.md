# Hypotheses: three_group_four_party (written before any run of run.py)

Question from `revised_exclusive_set`'s backlog. The three-group rule, and the containment reading it includes — when one union list sits inside the other, pair the leftover of the larger list with the smaller list — have been scored only on one-sided five-party rules. Do they still hold on another family, the one-sided four-party rules of `four_party_ties`?

Networks. The 128 one-sided four-party rules drawn with seed 0 by the same procedure as `four_party_ties.sample`: four parties P0..P3 copy a mediator S; S' = h(P0..P3), where every party is pivotal at exactly one of the two consensus states (all off, or all on). Node numbering: parties are bits 0..3, S is bit 4. Renamings are the 24 permutations of the four parties, with S held fixed. Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one new tie table per rule. Rules with effect-side ties are out of scope for H1–H6; they are counted separately.

A state is in scope if it has at least two distinct tied cause states and a non-empty binding set. Unions, leftover sets, the unique minimal feature set, and "overlapping" are as in `exclusive_set_one_sided` and `revised_exclusive_set`, with four parties in place of five. The three-group rule predicts the feature set as the complete three-group diagram on (U+ minus U-, U- minus U+, U+ ∩ U-): every unordered pair that joins two of those three groups. Empty groups are allowed. A containment state is an in-scope overlapping state in which one of the two unions is a nonempty proper subset of the other. On a containment state the three-group rule reduces to pairing the leftover of the larger list with the smaller list.

Disclosure of earlier peeks. I know from `four_party_ties` that these 128 one-sided four-party rules exist, that 116 of 128 are tie-dependent, and that Rule R matched "triadic under some tie choice" on that family. Those stored rows do not include the tie tables, union lists, leftover sets, or feature sets. I have not opened `four_party_ties` results for this study, and I have not computed any four-party exclusive-set or three-group table, union list, leftover set, or feature set. I know the five-party seed-0 three-group results of `revised_exclusive_set` in full.

H1. For every in-scope overlapping state, the three-group predicted feature set equals the unique minimal feature set (100%).
H2. For every in-scope disjoint-union state, the same equality holds (100%).
H3. For every in-scope state, the same equality holds (100%).
H4. For every in-scope containment state, the three-group predicted feature set equals the unique minimal feature set (100%). If no containment state appears, H4 holds vacuously.
H5. At least one in-scope overlapping state appears.
H6. If H1 is refuted, then on every overlapping miss the three-group prediction is a strict superset of the true feature set: it contains every true pair and adds at least one extra pair. (If there are no overlapping misses, H6 holds vacuously.)

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
