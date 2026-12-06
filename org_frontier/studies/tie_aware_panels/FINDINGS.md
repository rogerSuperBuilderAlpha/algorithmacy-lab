# Random four- and five-node forms: PyPhi's tie-break moves the triadic count by 3 to 9 forms

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, threshold 1e-9. Hypotheses pushed
before the full run (`hypotheses.md`, with an erratum, committed before the full run, correcting two
baselines I had taken from the wrong lines of the n = 4 and n = 5 studies: 75 and 45 are their
classifier-miss counts, the triadic counts are 297 and 85).

## Setup

The tie-aware option is `org_frontier/tie_aware/` (`classify_rules_ties`, `TieVerdict`). It sits beside
`org_frontier/classifier/` instead of inside it because an edit under `classifier/` triggers the full CI
reproduce set; the hypotheses file names the first location, `classifier/classifier.py`, where the code was
first committed. It reads the classifier's helpers and changes none of its behaviour.

The two panels of `holistic_residual_n4_unconstrained` (N = 1000, seed 40) and
`holistic_residual_n5_unconstrained` (N = 500, seed 50) are regenerated from their seeds (each node reads two
random others through a random two-input table). Each form is scored with `classify_rules_ties`: the default
tie-break, every tied (cause, effect) choice per reachable state, and the min and max over choices.

## Results

| panel | forms | triadic, default (published) | binds under some tie choice | binds under every tie choice | tie-dependent | forms with a tied state | largest number of tie choices in one state |
|---|---:|---:|---:|---:|---:|---:|---:|
| n = 4 | 1,000 | 297 | 300 | 291 | 9 | 995 | 256 |
| n = 5 | 500 | 85 | 87 | 84 | 3 | 500 | 24 |

- Every one of the 1,500 default Φ values reproduces the published `max_phi` (6 decimals): 0 mismatches.
- n = 4: of the 9 tie-dependent forms, 6 are default-triadic and lose binding under some tie choice (forms
  65, 217, 530, 645, 648, 732; Φ 0.415037, 0.276692 or 0.166015 under the lucky choice, 0 under the unlucky
  one), and 3 are default-dyadic and bind under another tie choice (forms 29, 431, 540; Φ 0.276692 or 0.415037).
- n = 5: 3 tie-dependent forms: 242 and 255 are default-dyadic but bind (Φ 0.207519 and 0.5); 315 is
  default-triadic (0.207519) and does not bind under every choice.
- Among forms that bind under every tie choice, the value of Φ moves with the choice in 3 of 291 (n = 4,
  all 0.207519 to 0.415037; forms 570, 795, 809) and 1 of 84 (n = 5, form 170, 0.415037 to 0.5).
- Check against the four-party hubs: all 30 symmetric rules reproduce `four_party_ties` (default, every,
  some) with 0 mismatches. AND4 = 4.0 under every choice.
- Ordering phi_every ≤ phi_default ≤ phi_some holds for all 1,500 forms.

| hypothesis | verdict |
|---|---|
| H1: default Φ reproduces the published value for every form; 297 and 85 triadic; hub control exact | SUPPORTED |
| H2: n = 4 some in [297, 330], every ≥ 270 | SUPPORTED (300, 291) |
| H3: n = 5 some in [85, 120], every ≥ 70 | SUPPORTED (87, 84) |
| H4: tie-dependent share of some larger at n = 5 than n = 4 | SUPPORTED (0.0345 vs 0.0300; a gap of one form per hundred, three versus nine forms) |
| H5: phi_every ≤ phi_default ≤ phi_some everywhere | SUPPORTED (0 violations) |
| H6: fewer than 10% of every-binders have a Φ that moves with the tie choice | SUPPORTED (1.0% and 1.2%) |

## What it means, and what changes in published numbers

The tie problem found in hubs with four or five identical parties (`four_party_ties`, `five_party_ties`) does
not carry over to the random k = 2 panels. Ties are present nearly everywhere in these forms, but they
change the binding count only at the margin. Published counts that move: the n = 4 triadic count 297
(29.7%) is a range of 291 to 300 over tie choices; the n = 5 count 85 (17.0%) is a range of 84 to 87. The
published residual (classifier-miss) rates of those two studies were computed against the default labels
and have not been recomputed here; the labels that would change are 9 of 1,000 and 3 of 500. The H4 result
does not show the tie problem growing from n = 4 to n = 5 in random forms (the shares, 3.0% and 3.4%, differ
by a single form per hundred); H4 was supported on a very thin margin and should not be read as a trend.

## Limits

Random k = 2 forms with a fixed seed per panel; deterministic rules; whole-system Φ only (core membership
and sub-system φ, which the quorum studies read, are not rechecked here). The lab's other published
four- and five-party counts (the quorum and weighted-vote studies on noisy forms) are probabilistic and are
covered by `tie_set_membership` and `five_six_node_quorum_ties`; the deterministic hub families are covered by
`four_party_ties` and `five_party_ties`.

## Reproduce

```sh
python org_frontier/studies/tie_aware_panels/run.py --quick
python org_frontier/studies/tie_aware_panels/run.py --write
python -m org_frontier.tie_aware.cli --form ats_triad_mediator   # the new option on one form
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
