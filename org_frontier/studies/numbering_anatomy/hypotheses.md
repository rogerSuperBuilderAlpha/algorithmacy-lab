# Hypotheses: numbering_anatomy (written before any run of run.py)

Family and tools as in `default_tie_rule` (four parties copy S; S' = h(P1..P4); pinned PyPhi b78d0e342).
Question from that study's backlog: what separates the 12 of 48 classes whose default verdict depends on how the parties
are numbered from the 36 that do not?

Method (to be run): for each of the 128 no-symmetry binder classes, score the canonical numbering only. For every
reachable state record every tied cause state and the Phi of each tie choice. Then *predict* the verdict under each of the
24 renamings without running PyPhi again: a renaming moves cause-state bits to new positions, the default pick is the
tied state with the lowest index in the new numbering, and phi_default is the best state's Phi at that pick.
Compare the prediction with the 1,152 directly computed tables stored by default_tie_rule.

Disclosure of earlier peeks: the stored default_tie_rule counts are known to me (renamings that bind by default: 0 in 10 of
the 48 classes, 4 in 2, 8 in 3, 10 in 3, 12 in 3, 14 in 1, 24 in 26). A "partial state" is a reachable state whose
tied cause states include both binding and non-binding choices.

H1. The model reproduces the binds/does-not-bind verdict for 1,152 of 1,152 stored tables, and phi_default to within
    1e-6 in at least 1,150.
H2. In the 48 sampled classes the model's per-class count of binding renamings matches the stored one in 48 of 48 classes
    (so 12 numbering-sensitive classes).
H3. Every one of the 12 numbering-sensitive classes has a partial state (12 of 12); every class that has a state where all
    tie choices bind binds by default under 24 of 24 renamings (100% of such classes).
H4. Of the 10 sampled classes that never bind by default, all 10 have no state where all tie choices bind, and at least
    8 of the 10 have a partial state.
H5. Over all 128 classes, the number of numbering-sensitive classes is between 24 and 40 (point guess 32), and the number
    that never bind by default is between 18 and 36 (point guess 26).
H6. Over all 128 classes, the count of binding renamings is even in 128 of 128 classes (suggested by the 48 stored counts,
    which are all even; untested on the other 80).
Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
