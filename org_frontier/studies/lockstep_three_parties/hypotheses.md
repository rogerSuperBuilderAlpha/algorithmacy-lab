# Lockstep symmetry with three parties: what is the extra condition?

Fixed before any computation of Φ in this study.

## Gap

`lockstep_symmetry` found on the 256 three-node strict-mediation forms (W' = f(S), C' = g(S), S' = h(W, C))
that a form binds iff both parties track the mediator and the commit h, read in the parties' aligned
orientation, is symmetric and depends on both inputs. Its BACKLOG item 2 asks about three parties reading S:
"is the condition full symmetry of the aligned commit, or symmetry within each aligned block? Quorum interiors
(symmetric but factoring) say symmetry alone is not enough at n >= 3; find the extra condition."

## Family

Four nodes: S and parties P1, P2, P3. Each party reads S through one of the four one-input tables (constant 0,
copy, NOT, constant 1); S' = h(P1, P2, P3) for any of the 256 three-input tables. By renaming a party's two
values, any form in which every party copies or negates S is equivalent to the form in which every party
copies S, with h composed with the matching input flips, so the 2,048 all-tracking forms reduce to 256
all-copy forms (one per h; this is the identity checked at n = 3 by `lockstep_symmetry` H4 and is re-checked here
by H5). In an all-copy form every reachable state has P1 = P2 = P3, so h's "aligned" reading is h itself.

Classes of h by how h treats swapping inputs (counted by enumerating the 256 tables; no Φ computed):
- depends on fewer than three inputs: 38 tables;
- depends on all three and is symmetric under every swap of inputs ("full"): 14 tables;
- depends on all three and is symmetric under some swap but not all ("pair only"): 120 tables;
- depends on all three and is symmetric under no swap ("none"): 84 tables.
(38 + 14 + 120 + 84 = 256.)

## Test

Score all 256 all-copy forms with `org_frontier.tie_aware.classify_rules_ties` (binds = under some tie choice,
threshold 1e-9; also record under every tie choice). Controls: 24 forms drawn at random (seed 310) from the
2,048 all-tracking forms (random copy/NOT polarity for each party, random h) are scored and compared with their
all-copy counterpart; 20 forms (seed 311) in which at least one party reads a constant are scored.

## Predictions

- H1: no h that depends on fewer than three inputs binds (0 of 38).
- H2: no "none" h binds (0 of 84).
- H3: symmetry is not sufficient: among the 14 "full" h, the number that bind is between 4 and 13 (at least
  one factors).
- H4: among the 120 "pair only" h, the binding share is in [0.05, 0.60].
- H5: renaming control: verdict and Φ (to 1e-9) agree with the all-copy counterpart in 24 of 24 forms.
- H6: among the binding h (all classes), at least 25% are tie-dependent (bind under some but not every tie
  choice).
- H7: all 20 constant-read forms factor (0 of 20 bind).

I have not looked at any four-node form or its Φ. A refuted H2 would mean asymmetric commits can bind with three
parties, unlike at n = 3, and is reported as such.
