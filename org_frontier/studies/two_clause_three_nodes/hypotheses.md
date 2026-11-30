# Hypotheses: two_clause_three_nodes (written before any run of run.py)

Question from `why_five_shapes`'s backlog: does the two-clause rule that reads a state's determining pair set from its tied cause states also hold for three-node networks? (The stored `three_node_state_patterns` results have verdicts only, so this run also stores the tie tables.)

Reading tested here. The rule was formed on four-party lockstep networks (`why_five_shapes` and its post-hoc repair) and has not been applied to any three-node network.

Definitions. A network is a random deterministic three-node system, as in `three_node_state_patterns`. A renaming p is a permutation of the three nodes. A cause state c is a 3-bit number; its bit-string is bits 0..2. After renaming p the index of c is `move_state(c, p, 3)` (bit m moves to position p[m]). The support of a bit-string is the set of positions at which the bit is 1.

For a reachable state s with tied cause states T and binding subset B_s (tied cause states whose tie choice has Φ > 1e-9):
s is in scope if T has at least two distinct cause states and B_s is non-empty.
There is no distinguished mediator, so the relevant tied states T_rel are all of T.
A bit-string of T_rel is support-minimal if no other bit-string of T_rel has a strictly smaller support.
Possible winners are the bit-strings that, for at least one of the 6 renamings, are the unique minimum-index tied cause of s after that renaming.
U+_union is the union of the supports of the support-minimal strings of T_rel that belong to a cause in B_s; U-_union is the same union for the support-minimal strings that do not. If those two unions are disjoint, U+ and U- are those unions; if they overlap, U+ is the intersection of the supports of the support-minimal binding strings and U- is the intersection of the supports of the support-minimal non-binding strings. This is the two-clause rule. A "both-sides" state has U+ and U- both non-empty.
The feature set of s is its unique minimal determining set of pairwise orders o_ab(p) = [p[a] < p[b]] among the three pairs {0,1}, {0,2}, {1,2}, defined as in `state_pattern_shapes` (a set F determines the 6-renaming verdict if the verdict is a function of those orders; it is minimal if no proper subset does).
The network binds under p if some in-scope state's picked tied cause lies in that state's B_s. The network is numbering-sensitive if it binds under some but not all of the 6 renamings. An always-true state is an in-scope state whose verdict is true under all 6 renamings.

Networks. The same 58 numbering-sensitive networks of `odd_counts_three_nodes` (seed 6101, the "A" set of `three_node_state_patterns`) and the same 1,000 networks of seed 6102 (the "B" set). Exact IIT 4.0 Φ via PyPhi pin `b78d0e342`, threshold 1e-9, one tie table per network. Networks with effect-side ties are out of scope for H1–H7 (the one-run numbering model does not apply); they are counted separately.

Disclosure of earlier peeks. I know from `three_node_state_patterns` that, on these same networks, all 116 non-constant per-state patterns are pair-order or single-node position classes, that 110 networks are numbering-sensitive, and that 0 of 2,058 tabulated networks had effect-side ties. I know from `why_five_shapes` that on four-party lockstep networks the union rule matched the feature graph in 858 of 864 in-scope states and failed on six overlapping-support states, and that a two-clause repair (unions when disjoint, intersections when they overlap) matched 864 of 864, post hoc. I have not computed possible winners, support-minimal strings, U+, U-, or a feature graph read from tied cause states on any three-node network. I have not opened any unpublished three-node tie table.

H1. For every in-scope state, the possible winners equal the support-minimal bit-strings of T_rel (100%).
H2. For every in-scope state, U+_union and U-_union are disjoint (100%).
H3. For every in-scope state, the two-clause predicted feature set equals the unique minimal determining feature set (the complete bipartite graph between U+ and U-: the set of unordered pairs {a, b} with a in U+, b in U-, a ≠ b) (100%).
H4. For every in-scope state, the unique minimal feature set is empty, a single pair, or two pairs that share a node (100%). This restates, in graph language, the pair-or-position finding already held in `three_node_state_patterns`; it is a consistency check, not a new claim.
H5. Every numbering-sensitive network in the study has at least one both-sides in-scope state.
H6. Every network in the study that has an always-true in-scope state binds under all 6 renamings.
H7. Every network in the study with no always-true in-scope state and no both-sides state binds under none of the 6 renamings.

Scoring rule: a prediction either holds or is reported refuted; 100% means every case. Anything else is post hoc.
