# IIT 3.0 versus IIT 4.0 on the verdict — pre-registered hypotheses

Locked 7 Dec 2026 before any run script for this study exists. Answers `OPEN_QUESTIONS.md` O05 and
`org_frontier/designs/WAVE10_PARKED_DESIGNS.md` #8: does the dyadic/triadic verdict depend on the IIT version?

## Instrument

- IIT 4.0: the repo's pinned PyPhi (`feature/iit-4.0`), through `org_frontier.classifier.classifier.classify_rules`,
  unchanged. A form is triadic if the whole system's Φ is > 1e-9 in at least one reachable state.
- IIT 3.0: PyPhi 1.2.0 from PyPI (the last release implementing IIT 3.0), in a separate Python 3.9
  environment, default configuration. For each form and each reachable state (a state with a predecessor),
  compute `pyphi.compute.big_phi` of the whole three-node subsystem. Same rule: triadic if the maximum over
  reachable states is > 1e-9.
- Corpus: the 256-form strict-mediation family in `org_frontier/corpus/population.py`
  (W' = f_W(S), S' = f_S(W, C), C' = f_C(S)), enumerated by the same code.

## Hypotheses

- **H0 (instrument check).** The 4.0 recompute matches the committed `org_frontier/corpus/results/population.csv`
  verdict on all 256 forms (24 triadic, 232 dyadic).
- **H1 (version-robust verdict).** The two versions give the same verdict on at least 90% of the 256 forms.
- **H2 (direction).** Every disagreement, if there are any, is a form 3.0 calls triadic and 4.0 calls
  dyadic (3.0 is the more permissive measure). Refuted by any form 4.0 calls triadic and 3.0 calls dyadic.
- **H3 (magnitude rank).** Among forms both versions call triadic, Spearman ρ between the two maximum Φ values
  is ≥ 0.5. (Reported as descriptive if fewer than 5 such forms.)

## Verdict rule

- `VERSION_ROBUST` if H1 holds and there are no disagreements at all.
- `VERSION_ROBUST_MOSTLY` if H1 holds with some disagreements (every one listed in FINDINGS).
- `VERSION_DEPENDENT` if H1 fails.

Any of the three answers O05 for this corpus, so O05 is set to `answered` with the verdict named.
