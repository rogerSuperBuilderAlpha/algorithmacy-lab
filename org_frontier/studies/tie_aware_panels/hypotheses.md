# Tie-aware recount of the random 4- and 5-node panels

Fixed before this study's computation.

## Gap

`four_party_ties` and `five_party_ties` showed that PyPhi's arbitrary state tie-break decides many
verdicts for hubs with four or five identical parties, and both BACKLOGs list "re-check published counts
for four- and five-party forms under every tie choice" and "report triadic under some / every tie choice
in the shared classifier". `tie_audit` re-scored the three-node panels and the ≤5-node atlas (0
tie-dependent) but not the lab's two large random panels, which carry published triadic counts:

- n = 4, unconstrained k = 2 (each node reads two random others via a random 2-input table), N = 1000,
  seed 40: 75 triadic under PyPhi's default tie-break (`holistic_residual_n4_unconstrained`).
- n = 5, same family, N = 500, seed 50: 45 triadic under the default (`holistic_residual_n5_unconstrained`).

## Instrument

New `classify_ties` / `classify_rules_ties` in `org_frontier/classifier/classifier.py`. Per reachable
state it scores every tied (cause, effect) pair; the form-level numbers take the max over states of the
min (`phi_every`) and of the max (`phi_some`) over tie choices. A form binds under *some* tie choice if
`phi_some > 1e-9`, under *every* choice if `phi_every > 1e-9`, and is tie-dependent if the two differ.

## Predictions (threshold 1e-9)

- H1 (control): the tie-aware path's default Φ reproduces the published `max_phi` (to 6 decimals) of
  every form in both panels, hence 75/1000 and 45/500 triadic; and on the 30 non-constant symmetric
  four-party hub rules it reproduces `four_party_ties` (default, every, some) exactly.
- H2: n = 4: the number of forms that bind under some tie choice is between 75 and 95 (tie choices add at
  most 20 forms), and the number that bind under every tie choice is at least 60.
- H3: n = 5: the number that bind under some tie choice is between 45 and 70, and the number that bind
  under every tie choice is at least 35.
- H4: the tie-dependent share of forms that bind under some choice, (some − every) / some, is larger at
  n = 5 than at n = 4 (the problem grows with size, as it did for hubs).
- H5: ordering holds for every form: phi_every ≤ phi_default ≤ phi_some (tolerance 1e-9); 0 violations.
- H6: among forms that bind under every tie choice, fewer than 10% have a Φ value that moves with the
  tie choice (phi_some − phi_every > 1e-6).

## Erratum, committed before the full run

The baselines above are wrong. 75/1000 and 45/500 are the *classifier-miss* counts those two studies
report (the residual the cheap features fail to explain), not triadic counts. The panels' own CSVs give
**297/1000 triadic at n = 4** and **85/500 triadic at n = 5** under PyPhi's default tie-break. I found
this on the `--quick` run (first 40 n = 4 forms: 12 default, 13 some, 12 every), before any full run.
Predictions H1–H3 are restated on the correct baselines, with the same logic (tie choices add a bounded
number of forms; most binding forms keep binding under every choice). H4–H6 are unchanged.

- H1: default Φ reproduces the published `max_phi` of every form; 297/1000 and 85/500 triadic; the 30
  four-party hub rules reproduce `four_party_ties` exactly.
- H2: n = 4: forms binding under some tie choice between 297 and 330; under every tie choice at least 270.
- H3: n = 5: forms binding under some tie choice between 85 and 120; under every tie choice at least 70.
