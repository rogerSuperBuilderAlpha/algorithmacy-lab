# The extra factor on the extreme votes: where it starts, what it depends on, and whether it depends on n

Fixed before this study's computation (committed before `run.py` existed).

## Gap

`factor_branches` found, after its run, that for the extreme rules (1-of-n and n-of-n) the whole group's ratio
Φ(η, ε)/Φ(η, 0) under party-side flips ε equals (1 − ε)^n × g(ε), with the same g for OR3, AND3 and 1-of-4 at
η = 0.2: g = 1 at ε = 0.1, 0.2 and g = 0.715893, 0.590701, 0.457680, 0.387915 at ε = 0.3, 0.34, 0.38, 0.4. The backlog
asked to pre-register a form for g and test it on 1-of-5 and 5-of-5.

## Exploration run before this file (disclosed; `explore.py`, `results/explore.json`, not scored)

OR3 and AND3 at η = 0.2 on ε = 0, 0.05, …, 0.2, 0.22, 0.24, …, 0.48. Every value is in `results/explore.json`; the
points that matter here: g = 1.000000 at ε ≤ 0.2 and g < 1 at every ε > 0.2 (0.946133 at 0.22, 0.890866 at 0.24,
0.715893 at 0.30, 0.387915 at 0.40, 0.163746 at 0.46, 0.083448 at 0.48); OR3 and AND3 give identical g at every ε. A
bisection of the OR3 run put the departure from 1 at ε = 0.2000000004, i.e. at ε = η. No other η and no n above 4 has
been computed.

## Model

As in `factor_branches`: probe 464 input TPM at η, then every party column's probability becomes
(1 − ε) p + ε (1 − p) (a flip with probability ε). Whole Φ = maximum over reachable states of the full group's raw φ
(IIT 4.0, PyPhi pin `b78d0e342`). ratio = whole Φ(η, ε) / whole Φ(η, 0) for the same rule and η;
g = ratio / (1 − ε)^n. OR_n is the rule 1-of-n (weights all 1, quota 1) and AND_n is n-of-n.

## Cases and claims

- **H1 (where g leaves 1: at ε = η, for any η).** OR3 at η = 0.1 on ε = 0, 0.05, 0.1, 0.12, 0.14, 0.15, 0.2, 0.22, 0.3,
  0.38, 0.4, 0.46, and at η = 0.3 on ε = 0, 0.1, 0.2, 0.3, 0.32, 0.35, 0.36, 0.4, 0.44, 0.45, 0.48. H1 holds if g = 1
  within 1e-9 at every grid ε ≤ η and g < 1 − 1e-6 at every grid ε > η, for both η.
- **H2 (one curve for all η).** Write x = (0.5 − ε)/(0.5 − η), so that x = 1 at ε = η and 0 at ε = 0.5. g is a single
  function of x, the same for every η. Test on OR3 at x = 0.9, 0.7, 0.5, 0.3, 0.1: for each η ∈ {0.1, 0.2, 0.3}, ε = 0.5 − x (0.5 − η)
  (η = 0.2 → 0.23, 0.29, 0.35, 0.41, 0.47; η = 0.1 → 0.14, 0.22, 0.30, 0.38, 0.46; η = 0.3 → 0.32, 0.36, 0.40, 0.44, 0.48).
  H2 holds if at each x the three g's agree within 1e-6 (max − min).
- **H3 (g does not depend on n).** At η = 0.2 and ε = 0.24, 0.3, 0.4, 0.46, the g of OR4, AND4, OR5 and AND5 each equals the
  OR3 g from `explore.json` (0.890866, 0.715893, 0.387915, 0.163746) within 1e-9 (relative). n = 5 has six nodes.
- **H4 (the two-curve rule's second branch).** For the eight n = 4 and n = 5 cases at ε = 0.1 and 0.2 (OR4, AND4, OR5, AND5, η = 0.2),
  ratio = (1 − ε)^n within 1e-9 (g = 1). Added as the n = 5 control for the part of g already in the record.

## Cases computed

OR3 at η = 0.1 (12 ε), η = 0.3 (11 ε), η = 0.2 (collapse points 0.23, 0.29, 0.35, 0.41, 0.47, and ε = 0 for the baseline),
plus the H2 points at η = 0.1 and 0.3 (the grids above already contain 0.14, 0.22, 0.3, 0.38, 0.46 for η = 0.1 and 0.32,
0.36, 0.4, 0.44, 0.48 for η = 0.3); OR4, AND4, OR5, AND5 at η = 0.2 with ε = 0, 0.1, 0.2, 0.24, 0.3, 0.4, 0.46.
