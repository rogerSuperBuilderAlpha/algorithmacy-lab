# Platform tree: a platform that answers parties through other platforms

Fixed before this study's computation.

## Gap

`multihoming_platforms` (this series) found that two platforms sharing one party bind as a whole only when
the shared party's rule matches the platforms' rule (AND/AND, OR/OR; whole Φ 2.0), and that mismatched rules
give 0. That is ten forms with one shared party. A different topology question is hierarchy: a root platform
that does not talk to the leaf parties at all, only to middle platforms that do. `mediator_hierarchy_census`
(Q144) found depth holds Φ at the chain constant while breadth grows it; this study asks the matching-rule
question on a tree.

## Model

Five nodes: R (root), M1, M2 (middle platforms), L1, L2 (leaves). R' = op_R(M1, M2); M_i' = op_M(R, L_i);
L_i' = M_i (answered leaf) or L_i' = L_i (leaf keeps its own state, "keep"). op_R, op_M ∈ {AND, OR}. 2 × 2
rules × 2 leaf modes = 8 forms. Exact IIT 4.0 φ of every reachable subset in every reachable state; whole Φ
= largest full-group φ over states; top = largest subset φ; top ties pooled over the states that attain the
top value (within 1e-9).

Controls: the conjunctive triad has whole Φ 2.0; the four-party AND hub of `two_sided_platform` /
`who_hears_back` (r = t = 4) has whole Φ 4.0.

## Outcomes (threshold 1e-6)

- H1: (AND, AND), leaves answered: whole Φ = 2.0 and the full group is in the pooled top ties.
- H2: (OR, OR), leaves answered: same as H1.
- H3: the mixed rule pairs (AND, OR) and (OR, AND), leaves answered: whole Φ = 0.
- H4: matching rules, leaves "keep": whole Φ = 0, top φ = 2.0, and no leaf (L1, L2) is in any pooled top tie.
- H5: the (AND, AND) answered tree has whole Φ strictly below the 4.0 of the flat four-party hub.

H1–H5 are guesses carried over from `multihoming_platforms` and `who_hears_back`, not derivations; any that
fail will be reported as refuted.
