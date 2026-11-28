# Which tied state does PyPhi's default pick, and does the default verdict depend on how parties are numbered? Predictions

Fixed before the full run of this study.

## Gap
`lockstep_tie_choices` BACKLOG item 3 asks whether a fixed rule predicts whether PyPhi's default tie choice binds (72 of
128 no-symmetry classes did). `tie_symmetry_orbits` found that tie choices related by a renaming of the parties give the
same Φ. If PyPhi's default is "the first tied state in index order", it is not renaming-invariant: renumbering the
parties would change which state is picked, so the default verdict could change while "binds under some tie choice"
cannot.

## Family
Same as `lockstep_four_parties`: four parties copy S, S' = h(P1..P4), pin `b78d0e342`.
- **Part A:** the 676 classes that bind under some tie choice (class counts from the stored results, `run.py --quick`),
  every reachable state. Compare the cause and effect state used by PyPhi's default analysis (`sia.system_state`) with
  the first entry of its tie list (`system_intrinsic_information(...).cause.ties`), with the lowest-index tied state
  (state index = sum of bit_i * 2^i, bit i = node i), and check the tie list is in ascending index order.
- **Part B:** 48 of the 128 no-symmetry classes, drawn with seed 2814. Each has 24 distinct tables (the 24 renamings of
  the parties). Score all 1,152 tables with `org_frontier.tie_aware.classify_rules_ties` and compare `phi_default`,
  `phi_every` and `phi_some` across each class's 24 tables. "Binds" means Φ > 1e-9.

Disclosure of what I have seen: the results of `lockstep_tie_choices` (including the default verdict of one table per
class), and a single debug run of Part A on the class of four-party AND (rep 1) and Part B on one table of it; I printed
only the timing and the number of reachable states. In an earlier exploratory call on another commit I saw that the
default cause state was the first entry of a tie list that was in ascending index order.

## Predictions
- H1: the counts are 676 and 128.
- H2: in at least 99% of the (class, reachable state) cases the default cause state is the first entry of its tie list,
  and likewise the default effect state (checked separately).
- H3: in 100% of cases the tie lists are in ascending index order, so "first" and "lowest index" coincide.
- H4: phi_some is identical (within 1e-9) across the 24 tables of every one of the 48 classes (48 of 48).
- H5: phi_every is identical across the 24 tables of every one of the 48 classes (48 of 48).
- H6: in at least 60% of the 48 classes the default verdict (phi_default > 1e-9) differs between some of the 24 tables
  (renumbering the parties changes whether the default binds).
- H7: the share of all 1,152 tables that bind by default is between 0.40 and 0.70.
