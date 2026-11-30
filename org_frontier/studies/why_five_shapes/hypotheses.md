# Hypotheses: why_five_shapes (written before any run of run.py on the 548 classes)

Question from `state_pattern_shapes`'s backlog: why are the per-state determining pair sets only five graph types (empty, one pair, two pairs sharing a party, a star of three, a four-cycle), and can numbering-sensitivity be read off the tied cause states?

Reading tested here, formed on the 128 no-symmetry classes of `numbering_anatomy` (168 in-scope states) and not yet applied to the 548: the pairwise orders that a state's verdict depends on are exactly the complete bipartite graph between two sets of parties read from the tied cause states.

Definitions. Four parties (nodes 0..3) copy S (node 4); S' = h(P1..P4) (`lockstep_four_parties`). A renaming p is a permutation of the four parties and keeps S at position 4. A cause state c is a 5-bit number; its party-bit string is bits 0..3 and its S-bit is bit 4. After renaming p the index of c is `moved(c, p)` (party bit m goes to position p[m], S stays at 4), as in `numbering.move_state`. The support of a party-bit string is the set of party positions at which the bit is 1.

For a reachable state s with tied cause states T and binding subset B_s (tied cause states whose tie choice has Φ > 1e-9):
s is in scope if T has at least two distinct cause states and B_s is non-empty (same scope as `state_pattern_shapes`).
The relevant tied states T_rel are the cause states in T whose S-bit is 0, if any such exist (they always have lower index than those with S-bit 1); otherwise the cause states in T with S-bit 1.
A party-bit string of T_rel is support-minimal if no other party-bit string of T_rel has a strictly smaller support.
Possible winners are the party-bit strings that, for at least one of the 24 renamings, are the unique minimum-index tied cause of s after that renaming.
U+ is the union of the supports of the support-minimal strings of T_rel that belong to a cause in B_s; U- is the same union for the support-minimal strings that do not. A "both-sides" state has U+ and U- both non-empty.
The feature set of s is its unique minimal determining set of pairwise orders o_ab(p) = [p[a] < p[b]] among the six pairs, as in `state_pattern_shapes` (a set F determines the 24-renaming verdict if the verdict is a function of those orders; it is minimal if no proper subset does).
The class binds under p if some in-scope state's picked tied cause lies in that state's B_s. The class is numbering-sensitive if it binds under some but not all of the 24 renamings. An always-true state is an in-scope state whose verdict is true under all 24 renamings.

Networks. The 548 binder classes of `lockstep_four_parties` that have a party symmetry: the same held-out set as `state_pattern_shapes`. Analysis only: the stored tie tables of that study (exact IIT 4.0 Φ, PyPhi pin `b78d0e342`, threshold 1e-9); no new PyPhi run.

Disclosure of earlier peeks. On the stored `numbering_anatomy` results of the 128 no-symmetry classes I computed, for each of the 168 in-scope states, the possible winners, the support-minimal strings, U+, U- and the feature set: possible winners equalled the support-minimal strings in 168 of 168, U+ and U- were disjoint in 168 of 168, and the feature set equalled the complete bipartite graph between U+ and U- (every pair with one party in U+ and one in U-) in 168 of 168. On those 128 classes, every class with an always-true state bound under all 24 renamings, every sensitive class had a both-sides state, and every class with neither never bound. I know from `state_pattern_shapes` (including its post-hoc note) and `default_flag` that the 548 classes contain 864 in-scope states, that their feature graphs are only the five types named above, and that 78 of the 548 are numbering-sensitive, 340 bind under all 24 and 130 under none. I have not computed possible winners, support-minimal strings, U+ or U- on any of the 548 classes, and I have not compared those sets to the feature graphs of the 548.

H1. In the 548 classes, for every in-scope state, the possible winners equal the support-minimal party-bit strings of T_rel (100%).
H2. For every in-scope state, U+ and U- are disjoint (100%).
H3. For every in-scope state, the unique minimal determining feature set equals the complete bipartite graph between U+ and U- (the set of unordered pairs {a, b} with a in U+, b in U-, a ≠ b) (100%).
H4. Every class among the 548 that has an always-true in-scope state binds under all 24 renamings (not numbering-sensitive).
H5. Every numbering-sensitive class among the 548 has at least one both-sides in-scope state.
H6. Every class among the 548 with no always-true in-scope state and no both-sides state binds under none of the 24 renamings.

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
