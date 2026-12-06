# Hypotheses: twin_effect_ties (written before any run of run.py)

Background: `effect_side_ties` found no effect-side tie in random noisy 3-node networks, and ties only when a node is a
fair coin, where the tie never changed Φ. Backlog: look for an effect-side tie that does change Φ, using twin nodes.

Design: 3 nodes A, B, C. A and B are twins: each next value is a noisy copy of C's current value (flips with probability e).
C's next value follows one of all 256 Boolean rules of (A, B, C), also flipped with probability e. 256 networks at each of
e = 0.1, 0.25, 0.4 (768 runs). All reachable states; every (cause, effect) tie choice scored with the tie-aware method,
tolerance 1e-9. Pinned PyPhi b78d0e342. A tied pair of effect states is a "mirror pair" if it differs only by swapping the
values of A and B.

Disclosure of earlier peeks: I know effect_side_ties results (0 effect ties in random noisy networks; fair coin ties with
no Φ change). No pilot of this design has been run.

H1. At e = 0.25 at least 5% of the 256 networks (13 or more) have an effect-tied state.
H2. Across all 768 runs at least one effect-tied state has a Φ spread above 1e-9 across its tie choices.
H3. Among effect-tied states (pooled), fewer than 50% have a Φ spread above 1e-9.
H4. Every effect-tied state has exactly 2 tied effect states.
H5. In 100% of effect-tied states the tied pair is a mirror pair.
H6. The share of all states with a cause-side tie is at least 30% at each noise level.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. If there are no effect-tied states,
H2-H5 are reported untestable (H2 refuted). Anything beyond these six is post hoc.
