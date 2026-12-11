# IIT 3.0 versus IIT 4.0 on the verdict — findings

**Verdict: VERSION_ROBUST_MOSTLY.** On the 256-form strict-mediation family the two versions of the theory
agree on 240 of 256 forms (93.75%). Every form that IIT 4.0 calls triadic, IIT 3.0 also calls triadic
(24 of 24). The 16 disagreements all go one way: IIT 3.0 calls them triadic and IIT 4.0 calls them dyadic.
So the triadic verdict is not an artifact of the 4.0 version; if anything, 4.0 is the stricter test.
Answers `OPEN_QUESTIONS.md` O05 for this corpus.

Hypotheses were locked in `hypotheses.md` (commit `808f925a`) before any script existed.

## Instrument

| side | software | rule |
|---|---|---|
| IIT 4.0 | repo pin (`feature/iit-4.0`), `classify_rules`, unchanged | triadic if whole-system Φ > 1e-9 in some reachable state |
| IIT 3.0 | PyPhi 1.2.0 (PyPI), Python 3.9, default config | same rule, Φ = `pyphi.compute.phi` of the whole 3-node subsystem |

Wording fix, not a change of method: `hypotheses.md` names the 3.0 call `pyphi.compute.big_phi`; in PyPhi
1.2.0 the same quantity (big Φ of a subsystem) is `pyphi.compute.phi`. The first launch failed on the name
before computing anything.

## Results

| | 3.0 triadic | 3.0 dyadic |
|---|---:|---:|
| **4.0 triadic** | 24 | 0 |
| **4.0 dyadic** | 16 | 216 |

| hypothesis | result | number |
|---|---|---|
| H0 4.0 recompute matches committed `population.csv` | **SUPPORTED** | 256/256 match; 24 triadic |
| H1 agreement ≥ 90% | **SUPPORTED** | 240/256 = 0.9375 |
| H2 every disagreement is 3.0-only triadic | **SUPPORTED** | 0 forms 4.0-only triadic |
| H3 Spearman ρ of max Φ among both-triadic ≥ 0.5 | **SUPPORTED** | ρ = 1.000 (n = 24) |

H3 is weaker than ρ = 1.000 suggests. The 24 shared forms take only two values on each side
(3.0: 0.4375 or 0.25; 4.0: 2.0 or 0.5), and the two sides order those two groups the same way.

## Where the versions differ

IIT 3.0 calls a form triadic exactly when every link in the form is live: both parties read the mediator
(each copies it or flips it) and the mediator reads both parties. That is 4 party settings × 10 mediator
rules = 40 forms, and 3.0 calls all 40 triadic and nothing else.

IIT 4.0 keeps 24 of those 40. It keeps all 8 where the mediator is XOR or XNOR. Among the 32 where the
mediator is an AND- or OR-type rule, it keeps exactly half. When both parties copy the mediator (or both
flip it), 4.0 keeps the rules that treat the two parties the same way (AND, OR, NAND, NOR) and drops the
four that treat them differently ("W and not C", "C and not W" and their negations). When one party copies
and the other flips, the pattern reverses. The 16 dropped forms are listed in `results/analyze_output.txt`.

So the two versions agree on which forms are candidates (all links live). They split on a second
condition that only 4.0 imposes: whether the way each party reads the mediator lines up with the way the
mediator treats that party.

## Limits

- One corpus: the 256 three-node strict-mediation forms. The 4,096-wiring family with back-channels was
  not run.
- Whole-system Φ only. The major complex (which subset is most integrated) was not compared.
- 3.0 is run with PyPhi 1.2.0 defaults (EMD distance). Other 3.0 settings were not tried.
- In-silico Boolean forms. No claim about real organizations follows.

## Reproduce

```
# IIT 3.0 side (own environment; see run_iit3.py docstring)
PYPHI_WELCOME_OFF=yes iit3-venv/bin/python org_frontier/studies/iit3_vs_iit4_verdict/run_iit3.py
# IIT 4.0 side and the cross-tab (repo venv; reads the committed 3.0 CSV)
PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_verdict/analyze.py
```
