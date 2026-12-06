# Hypotheses: state_pattern_shapes (written before any run of run.py)

Question from `swap_mechanism`'s backlog. In the 26 numbering-sensitive four-party lockstep classes with no party symmetry, the set B of renamings under which the class binds by default is mapped to itself
by a swap g (38 pairs), and the post-hoc check found the invariance holds state by state (each state's own verdict is the same for p and p∘g) even though g never preserves a state's tied set.
Reading tested here: for a state s with tied cause states T_s and binding subset B_s, the state's verdict f_s(p) = [lowest tied state after renaming p lies in B_s] over the 24 renamings p depends
only on a small set F_s of pairwise orders (o_ab(p) = [p[a] < p[b]], six features), and g leaves f_s unchanged because g maps F_s onto itself.

Definitions. Four parties P1..P4 (nodes 0..3) copy S (node 4); S' = h(P1..P4) (`lockstep_four_parties`). Renaming p moves party bit m to position p[m] and keeps S at position 4 (as in `numbering.move_state` with the identity on S).
One tie table per class (`numbering.tie_table`), no further PyPhi. For each reachable state with at least two tied cause states and a non-empty B_s (B_s = tied cause states whose tie choice has Φ > 1e-9):
f_s over the 24 renamings; a feature set F is "determining" if f_s is a function of (o_ab)_{ab in F}; "minimal" if no proper subset determines. "Unique" = exactly one minimal determining set.
The class verdict B = {p : some state's pick lies in its B_s}; the class is numbering-sensitive if 0 < |B| < 24; the right stabiliser is {g != id : {p∘g : p in B} = B}, with composition (p∘g)[m] = p[g[m]] as in swap_mechanism.
Shapes: a state's shape is (number of renamings p with f_s(p) true, size of its minimal determining set). The nine shapes seen on exploration: (0,0), (24,0), (4,4), (6,3), (8,2), (10,3), (12,1), (12,4), (14,3).

Networks. The 548 binder classes of `lockstep_four_parties` (phi_some > 1e-9) that have a party symmetry, i.e. all binder classes except the 128 no-symmetry classes of `numbering_anatomy`: not looked at in my exploration.
Classes with effect-side ties would be set aside.

Disclosure of earlier peeks. On the stored `numbering_anatomy` results of the 128 no-symmetry classes (26 sensitive, 102 not) I computed, for every state with non-empty B_s and at least two tied states, f_s, its minimal determining sets and their count: always exactly one, sizes 0 to 4,
the nine shapes above and no others (168 states). I know there are 104 numbering-sensitive binder classes in all (so 78 among the 548). I have run no tie table for any of the 548 classes in this study.
Runs are chunked and cached in /workspace/gaps-notes/sps_cache (execution detail).

H1. In the 548 classes, every state in scope has a unique minimal determining feature set (100%).
H2. Every such minimal set has size at most 4.
H3. At least 95% of the states in scope have one of the nine shapes.
H4. The number of numbering-sensitive classes among the 548 is exactly 78.
H5. For every (sensitive class, right-stabiliser element g) pair, every state in scope has f_s(p) = f_s(p∘g) for all 24 p (per-state invariance, 100%).
H6. For every such pair, g maps every state's minimal determining set onto itself as a set of unordered pairs of parties (100%).
H7. No class among the 548 has effect-side ties.
H8. The mean tie-table time per class (results `seconds`, one worker, shared machine) is under 20 seconds.

Scoring rule: a prediction either holds or is reported refuted; ranges inclusive; anything else is post hoc.
