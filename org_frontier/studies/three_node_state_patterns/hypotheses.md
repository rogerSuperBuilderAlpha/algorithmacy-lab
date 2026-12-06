# Hypotheses: three_node_state_patterns (written before any run of run.py)

Question. `odd_counts_three_nodes` found that 57 of 58 numbering-sensitive random 3-node networks have a verdict pattern over the 6 renamings that is a "pair order" (binds iff node a is
numbered before node b: 3 of 6) or a "single-node position" class (binds iff node a sits at position j, or iff it does not: 2 or 4 of 6). One network (582) binds under 5 of 6 (all but the identity) and fits neither.
Reading: the verdict is the OR over the states with tied cause choices of a per-state pattern, and each per-state pattern is already a constant, a pair order, or a single-node position
class (or its complement). A network that binds through two states with different pattern types can then give counts the global classes cannot (5 = a pair class and a position class that barely overlap).

Definitions. One tie table per network (`numbering.tie_table`); for renaming p (node m -> position p[m]) and a state s, `v_s(p)` = (Φ of the lowest-moved-index tied cause state of s) > 1e-9, using `numbering.move_state`. The
network verdict is `binds(p) = OR_s v_s(p)`. A per-state pattern over the 6 renamings is "constant" (all equal), "pair" (equal to [p[a] < p[b]] for an ordered pair), "position" (equal to [p[a] = j] or its complement),
or "other". A network is numbering-sensitive if binds(p) is not constant. Networks with effect-side ties are set aside.

Networks. (A) the 58 numbering-sensitive networks of `odd_counts_three_nodes` (seed 6101, 1,000 random 3-node networks from the `flag_beyond_family` generator). (B) 1,000 new random 3-node networks, seed 6102.

Disclosure of earlier peeks. I know the global pattern class and count of all 58 networks of (A) (29 pair, 28 position, 582 other), and that 582 binds under all renamings but the identity, and that the other count-5-or-1 case is
the only one. I had not looked at any per-state pattern or tie table of any of them, and had not run seed 6102.

H1. Over all non-constant per-state patterns in the sensitive networks of (A) and (B) together, at least 95% are "pair" or "position".
H2. Every per-state pattern of network 582 is constant, pair or position, and at least two of its states are non-constant.
H3. Every sensitive network whose global pattern is "other" (in A and B together) has at least two states with non-constant per-state patterns.
H4. Every sensitive network that has exactly one non-constant state has a global pattern that is "pair" or "position" (100%).
H5. In (B), the number of sensitive networks is between 25 and 70 inclusive.
H6. No network in (A) or (B) has effect-side ties.

Scoring rule: a prediction either holds or is reported refuted; ranges inclusive; anything else is post hoc.
