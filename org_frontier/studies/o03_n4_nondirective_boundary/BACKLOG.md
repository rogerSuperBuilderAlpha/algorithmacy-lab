# o03_n4_nondirective_boundary — backlog

1. Test whether adding weak noise (`η ∈ (0, 0.1]`) breaks the `{S1, S2}` sub-core capture in `B-Dir-Facing`
   (20/22 captured deterministically) or reinforces it.
2. Extend Architecture A partial binding (`A-D1`, `A-D2`) across all 6 `G2_RULES` (not only `AND` and `XOR`)
   to map the exact boundary where partial binding loses the maximal complex to a 3-node sub-core.
3. Compare asymmetric mediator stacks in Architecture B (where `S1` and `S2` have different fan-in or only one
   mediator faces both parties) against the symmetric `B-Dir-Facing` and `B-Dir-Broadcast` baselines.
4. Upstream PR to PyPhi: fix `if partitions == "GENERAL":` -> `if partition_scheme == "GENERAL":`
   (`pyphi/new_big_phi/__init__.py:352`), fix `maximal_complex()` null default to
   `NullSystemIrreducibilityAnalysis()`, and propose a tie-aware `maximal_complexes()` helper.
