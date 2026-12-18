# Ternary two-condition account on a population — findings

**Verdict by the locked rule: COUPLING_ONLY. Plain reading: the graded half of the account weakens with
three-state parties, and the coupling half was not tested.** Hypotheses locked in `hypotheses.md`
(commit `1485a1e3`) before any script.

- **H3 REFUTED (narrowly).** With three-state parties, more influence still means a higher chance of being
  in the core, step by step in both panels. But the effect is weaker than with two-state parties. Rank-AUC
  is 0.603 in the full family (passes 0.60) and 0.588 in the mediated panel (fails 0.60).
- **H4 REFUTED.** Full influence does not guarantee a place in the core. In the mediated panel only
  254 of 404 party observations with influence 1.0 are in the core (62.9%). In binary Probe 11 it was 100%.
- **H1 and H2 are vacuous, not confirmed.** A uniformly random function over three states almost never
  ignores an input. In 600 + 600 forms there were 0 non-bidirectional nodes and 0 zero-influence
  observations, so the scorer's "SUPPORTED" for H1 and H2 rests on 0 cases. This is a design flaw in the
  pre-registration: the panels could not test the coupling condition.
- **The mediated triad rarely binds both parties.** W and C are both in the core in 49 of 600 mediated
  forms (8.2%).
- **Binary control reproduces.** Probe 12 rerun unchanged: 0/435 non-bidirectional nodes in core, AUC 0.695.

## Panels

| | Panel F (full family) | Panel M (mediated) |
|---|---:|---:|
| forms (seed) | 600 (11) | 600 (12) |
| node observations | 1800 | 1200 |
| non-bidirectional / zero influence | 0 | 0 |
| rank-AUC, primary influence | 0.603 | 0.588 |
| rank-AUC, secondary (pairs) influence | 0.642 | 0.647 |
| P(in core), lowest non-zero bin | 40.0% (0.3333, n=5) | 0.0% (0.4444, n=1) |
| P(in core), influence 1.0 | 87.2% (n=872) | 62.9% (n=404) |

P(in core) by primary influence, Panel F: 40.0%, 64.5%, 71.9%, 79.4%, 87.2% (influence 0.33 to 1.0).
Panel M: 0.0%, 20.0%, 33.8%, 46.9%, 52.9%, 62.9% (influence 0.44 to 1.0). Both rise at every step.

## Reading

The two-condition account was found on two-state parties. With three-state parties the direction of the
pivotality condition survives, but it stops being a near-guarantee: a party that can change the mediator's
next state from every configuration is still left out of the core more than a third of the time in the
mediated panel. The secondary influence measure, which counts how many value changes alter the outcome,
predicts membership better than the pre-registered primary one in both panels (0.642 and 0.647). That is a
post hoc observation, not a tested claim.

O04 stays answered for the coupling condition at hand-built forms (`ternary_pivotality`); this study adds
that the graded condition is weaker with three states and that a population test of coupling still needs a
panel that includes non-reading and unread nodes.

## Limits

- Three nodes, three states, deterministic updates only.
- Uniform random functions: no non-bidirectional cases, so coupling is untested here.
- Major complex is the highest-Φ complex over reachable states, first strict maximum in state order;
  the core Φ equals log2 9 ≈ 3.1699 in 231/600 F forms and 380/600 M forms, and where several states
  reach the same maximum the state order picks the core (the number of such ties was not counted).
- In-silico. No claim about real organizations follows.

## Reproduce

```
python org_frontier/studies/ternary_two_condition/run.py F 600 11    # ~12 min on a loaded box
python org_frontier/studies/ternary_two_condition/run.py M 600 12    # ~7 min
python org_frontier/studies/ternary_two_condition/analyze.py
python -m org_frontier.probes.probe_family_validation 800 11         # binary control
```
