# Are the no-symmetry binders only tie artefacts? Predictions

Fixed before any tie-choice scoring for this study.

## Gap
`lockstep_four_parties` found that every one of the 3,072 four-party commits with no renaming symmetry at all that
bind does so only under the luckiest tie choice (0 of 43,008 bind under every tie choice). Its BACKLOG item 1 asks
whether those are artefacts of how PyPhi breaks ties, i.e. whether most tie choices give Φ = 0.

## Family
Same as `lockstep_four_parties`: four parties copy S, S' = h(P1..P4). The 3,072 commits fall into 128 renaming
classes (from `results.json`, no Φ re-run; `run.py --quick`). For one commit per class, and for every reachable
state, every (cause state, effect state) tie choice is scored with PyPhi's SIA (pin `b78d0e342`). Control: 60
classes drawn with seed 2811 from the 298 classes of commits with exactly one nontrivial renaming symmetry that bind
under some but not every tie choice.

Definition fixed now: the "best state" of a commit is the reachable state with the largest Φ over its tie choices;
its "binding share" is the fraction of that state's tie choices with Φ > 1e-9. A commit is a "tie artefact" if its
binding share is below one half.

Disclosure of what I have seen: only the totals in `lockstep_four_parties` FINDINGS (3,072 binders; none under every
tie choice; 2,052 of the 3,600 no-swap binders bind under PyPhi's default choice; 4,882 tables bind by default
overall). I have not looked at any per-choice Φ.

## Predictions
- H1: there are exactly 128 no-symmetry binder classes and 298 control classes (class counts, checked first).
- H2: at least 75% of the 128 classes are tie artefacts (binding share < 0.5).
- H3: the median over the 128 classes of the share of all (state, choice) pairs that bind is below 0.10.
- H4: PyPhi's default choice binds (default Φ > 1e-9) in between 40% and 80% of the 128 classes.
- H5: the median of Φ under the luckiest choice is below 0.5 across the 128 classes.
- H6: in at least 90% of the 128 classes the best state has more than one tied cause state (the cause side carries
  the tie).
- H7: the control classes are also mostly artefacts: at least 50% of the 60 have binding share < 0.5.
- H8: the median binding share at the best state is lower for the 128 no-symmetry classes than for the 60 control
  classes.
