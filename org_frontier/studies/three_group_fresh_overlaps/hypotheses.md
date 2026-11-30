# Hypotheses: three_group_fresh_overlaps (written before any run of run.py)

Question from `revised_exclusive_set`. A single three-group rule on the two union lists — split the people into those only on the first list, those only on the second, and those on both, and take every pair that joins two of those three groups — was written after the eight published overlapping records of `exclusive_set_one_sided` had already been opened. It matched four of those eight, including the containment case the older leftover-set rule missed, and it matched all 163 states whose lists do not overlap. On the four misses it kept every true pair and added extra pairs. Does the same rule still hold on a fresh sample of overlap states it has not seen?

Networks. 128 one-sided five-party rules, drawn by the same procedure as `five_party_ties.sample` and `exclusive_set_one_sided`, but with seed 1 rather than seed 0. Five parties P0..P4 copy a mediator S; S' = h(P0..P4), where every party is pivotal at exactly one of the two consensus states (all off, or all on). Node numbering: parties are bits 0..4, S is bit 5. Renamings are the 120 permutations of the five parties, with S held fixed. Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one new tie table per rule. Rules with effect-side ties are out of scope for H1–H5; they are counted separately.

A state is in scope if it has at least two distinct tied cause states and a non-empty binding set. Unions, leftover sets, the unique minimal feature set, and "overlapping" are as in `exclusive_set_one_sided` and `revised_exclusive_set`. The three-group rule predicts the feature set as the complete three-group diagram on (U+ minus U-, U- minus U+, U+ ∩ U-): every unordered pair that joins two of those three groups. Empty groups are allowed. When the two unions are disjoint, this is the old pairing-across-the-lists rule. When one union sits inside the other, this pairs the leftover of the larger list with the smaller list.

Disclosure of earlier peeks. I know the published seed-0 results of `exclusive_set_one_sided` and `revised_exclusive_set` in full, including the eight overlapping records, the four matches, and the four strict-superset misses. Before writing these hypotheses I ran only the sampling procedure, with no PyPhi: the seed-0 sample of 128 rules and the seed-1 sample of 128 rules share no rules. I have not computed any seed-1 tie table, union list, leftover set, feature set, or three-group diagram.

H1. For every in-scope overlapping state of the seed-1 sample, the three-group predicted feature set equals the unique minimal feature set (100%).
H2. For every in-scope disjoint-union state of the seed-1 sample, the same equality holds (100%).
H3. For every in-scope state of the seed-1 sample, the same equality holds (100%).
H4. If H1 is refuted, then on every overlapping miss the three-group prediction is a strict superset of the true feature set: it contains every true pair and adds at least one extra pair. (If there are no overlapping misses, H4 holds vacuously.)
H5. The seed-1 sample has at least one in-scope overlapping state.

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
