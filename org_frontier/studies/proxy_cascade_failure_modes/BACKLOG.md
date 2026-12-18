# Backlog — Proxy & Cascade Failure Modes (O06)

1. Test whether `max_state_min_dircut_tv` and `frac_jac_sc_reach` transfer to $n=6$ unconstrained Boolean forms and to stochastic (noisy) TPMs where exact zero-TV cuts generalize to small-TV cuts.
2. Open upstream PyPhi issue/PR fixing `pyphi/new_big_phi/__init__.py:352` (`if partitions == "GENERAL":` → `if partition_scheme == "GENERAL":`) with a regression test on the 3-node conjunctive triad.
3. Prototype a cheap directional-cut ordering/short-circuit PR for `pyphi.new_big_phi.sia` and benchmark speedup on strongly-connected $n=5$ and $n=6$ dyads.
