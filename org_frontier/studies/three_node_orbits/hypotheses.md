# Three-node family, symmetry orbits: does the alignment-symmetry idea extend past strict mediation?

Fixed before this study's computation.

## Gap

`lockstep_symmetry` sorted the 256 strict-mediation forms with one rule (both parties track the mediator and
the aligned commit is symmetric) and invariance under renaming a node's two values. Its BACKLOG item 1 asks
whether this extends to the full 4,096-form three-node family, where W' = f(S, C), S' = h(W, C),
C' = g(W, S) are any two-input Boolean functions and parties can read each other. The family is closed
under the 48 symmetries "relabel the three nodes (6) × rename each node's two values (8)". IIT does not
see labels, so a verdict that is a property of the structure must be constant on each orbit. PyPhi's
tie-break is not label-free (`mixed_reads`), so the check is made with the tie-aware classifier
(`classify_rules_ties`: binds under some / every tie choice). `tie_audit` found 0 tie-dependent forms in
this family and 2,288 binding under the default.

## Instrument

`org_frontier.classifier.classifier.classify_rules_ties`, all 4,096 codes, threshold 1e-9, max over
reachable states. The orbit and reads-graph facts below were enumerated without PyPhi before writing this
file; no per-form Φ was read.

## Predictions

- H1: the 48 symmetries map the family to itself and give exactly **112 orbits** (sizes 2, 6, 8, 12, 16,
  24, 48).
- H2: "binds under some tie choice", "binds under every tie choice" and max Φ (to 1e-6, both some and
  every) are constant on every orbit: 0 orbits with a disagreement.
- H3: reads-graph strong connectivity is necessary: of the 2,576 strongly connected forms (the other 1,520 reads graphs are not
  strongly connected), every form that binds under some tie choice is
  strongly connected: 0 exceptions. With the published 2,288 binding forms, exactly 288 strongly connected
  forms do not bind.
- H4: the family has 0 tie-dependent forms, 2,288 bind under the default, some and every, and
  phi_some = phi_every within 1e-6 for all 4,096 forms.
- H5: the binding forms take between 3 and 12 distinct max-Φ values (rounded to 6 decimals).

## Post-hoc (labelled as such in FINDINGS)

After H1-H5 are scored, the 288 strongly connected non-binders are characterized by orbit and by each
node's rule type (constant / one-input / AND-type / XOR-type). Any rule found is a hypothesis, to be
tested on a fresh sample in a separate study, not a result of this one.
