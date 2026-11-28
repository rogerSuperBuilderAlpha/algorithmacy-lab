# The extra factor on extreme votes starts exactly where the flip rate equals the reading noise, and does not depend on the number of voters (n = 3, 4, 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), party-side flips ε on 1-of-n (OR_n) and n-of-n (AND_n) rules. Hypotheses
were committed first (`308561fe`, `hypotheses.md`) together with a disclosed, unscored exploration run
(`explore.py`, `results/explore.json`: OR3 and AND3 at η = 0.2 on ε = 0 … 0.48). The control gate passed. g is the
whole's ratio Φ(η, ε)/Φ(η, 0) divided by (1 − ε)^n.

**Scores: H1, H3, H4 supported; H2 refuted.**

- **H1 SUPPORTED.** OR3 at η = 0.1 (12 ε) and η = 0.3 (11 ε): g = 1 within 1e-9 at every grid ε ≤ η and g < 1 − 1e-6
  at every ε > η (e.g. η = 0.1: g = 0.961767 at ε = 0.12; η = 0.3: g = 0.733671 at ε = 0.36). With the η = 0.2 exploration
  (departure from 1 at ε = 0.2000000004) the departure sits at ε = η for three values of η.
- **H2 REFUTED.** One curve in x = (0.5 − ε)/(0.5 − η) does not fit. At x = 0.9, 0.7, 0.5, 0.3, 0.1 the g values for
  η = 0.1 / 0.2 / 0.3 are 0.922655 / 0.918679 / 0.913849; 0.756543 / 0.746073 / 0.733671; 0.572439 / 0.558218 / 0.541862;
  0.365968 / 0.352156 / 0.336814; 0.130934 / 0.123975 / 0.116564. Largest spread 0.030577 (x = 0.5); the tolerance was 1e-6.
- **H3 SUPPORTED.** OR4, AND4, OR5 and AND5 at η = 0.2 have the same g as OR3 at ε = 0.24, 0.3, 0.4, 0.46 (0.890866, 0.715893,
  0.387915, 0.163746), largest relative difference 2.85e-14 (16 of 16). First test of n = 5 (six nodes).
- **H4 SUPPORTED.** At ε = 0.1 and 0.2 the ratio equals (1 − ε)^n exactly for all four n = 4, 5 rules (0.656100 and 0.409600
  for n = 4; 0.590490 and 0.327680 for n = 5), 8 of 8.

## Post-hoc (found after the run, from `results/posthoc.json`; not pre-registered)

- At every one of the five matched x, g falls as η rises (η = 0.1 > 0.2 > 0.3): 5 of 5.
- Writing ε as a multiple of η does not collapse the curves either: g at ε = 1.2η is 0.961767 / 0.890866 / 0.733671 and
  at ε = 1.5η is 0.902757 / 0.715893 / 0.283263 for η = 0.1 / 0.2 / 0.3. So the η-dependence of g is not a simple rescaling
  of ε by η or by 0.5 − η; no formula for g is offered.

## Limits

OR_n and AND_n only; OR3 for the η dependence; n ≤ 5; independent flips; η ∈ {0.1, 0.2, 0.3}. g is measured, not derived.

## Reproduce

```sh
python org_frontier/studies/extreme_g/run.py --quick       # CI, ~5 s
python org_frontier/studies/extreme_g/run.py --write       # full run, ~4 min on 8 cores
python org_frontier/studies/extreme_g/explore.py --write   # the disclosed exploration
python org_frontier/studies/extreme_g/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
