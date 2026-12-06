# Hypotheses: default_flag (written before any run of run.py)

New code under test: `org_frontier/tie_aware/numbering.py` (`tie_table`, `default_phi_under`, `numbering_flag`). It predicts a
network's default verdict under any renumbering of the nodes from one tie-aware run of the original numbering. It was
validated implicitly on 128 no-symmetry classes in `numbering_anatomy`; this study tests it on classes it was not built on and
applies it to all 676 four-party classes that bind under some tie choice.

Design. Part A: `tie_table` for all 676 classes (canonical numbering), 5 worker processes. The flag over the 24 renamings of the
four parties (node 4, the copied mediator S, fixed) says whether a class's default verdict depends on the numbering.
Part B (held-out check): 12 classes drawn at random (seed 2816) from the 548 binder classes that are not among the 128
no-symmetry classes (so they have a symmetry), all 24 renamings scored directly with `classify_rules_ties` (288 tables).
Pinned PyPhi b78d0e342; threshold 1e-9.

Disclosure of earlier peeks: I know that for the 128 no-symmetry classes the flag matches 1,152 of 1,152 stored tables and that
64 / 26 / 38 of them bind under all / some / no renamings. I have not looked at the 548 other classes.

H1. For the 288 held-out tables the flag's binds-by-default verdict equals the direct verdict in 288 of 288.
H2. The flag's default Φ equals the direct phi_default to within 1e-6 in 288 of 288.
H3. The flag's per-class "sensitive" label equals the direct label in 12 of 12 held-out classes.
H4. Over all 676 classes the share flagged numbering-sensitive is between 10% and 30%.
H5. Of the 114 classes that bind under every tie choice (phi_every above threshold), 0 are flagged sensitive (derived: such
    a class has a state where every choice binds).
H6. Part A over all 676 classes finishes in under 60 minutes wall-clock on 5 cores.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
