# shared_error_core_ties — findings

**Verdict: TIES_CONFIRMED. All three hypotheses held.** The lopsided cores that #1361 and #1364
report at full error sharing are ties between mirror-image parties. `maximal_complex` picks one
of them silently. {S,P4} is really {S,P3} = {S,P4}, and {S,P2} is really {S,P1} = {S,P2}.

Hypotheses committed alone in `dacf5ca0`, then `run.py` in `67c72025`, then results. Controls:
C1 (Probe 457 gate) passed; C2 passed, since the top φ in every case equals the core φ the two
earlier PRs report. Full output is in `results/run_output.txt`. Every subset's φ is in `results.json`.

## Results (ρ = 1; best φ over reachable states)

| case | η | top φ | top tie set | {S,P3,P4} |
|---|---|---:|---|---:|
| weighted-2 | 0.1 | 1.800000 | {S,P3}, {S,P4} | 1.747732 |
| weighted-2 | 0.2 | 1.600000 | {S,P3}, {S,P4} | 1.455386 |
| weighted-5 | 0.1 | 1.800000 | {S,P3}, {S,P4} | 1.747732 |
| weighted-5 | 0.2 | 1.600000 | {S,P3}, {S,P4} | 1.455386 |
| OR | 0.1 | 1.620000 | {S,P1}, {S,P2} | — |
| OR | 0.2 | 1.280000 | {S,P1}, {S,P2} | — |
| AND | 0.1 | 1.620000 | {S,P1}, {S,P2} | — |
| AND | 0.2 | 1.280000 | {S,P1}, {S,P2} | — |

| hypothesis | result |
|---|---|
| H1 both mirror partners are in the top tie set | SUPPORTED (8/8) |
| H2 the top tie set is exactly the two partners | SUPPORTED (8/8) |
| H3 weighted {S,P3,P4} is below the top | SUPPORTED (1.747732 < 1.8; 1.455386 < 1.6) |

## Reading

When errors are fully shared, the strongest bound group is the mediator plus *one* of two
interchangeable parties, and either one does equally well. The heavy pair together scores a
little less (by 0.052 at η = 0.1 and 0.145 at η = 0.2). Read the "{S, P4}" in #1361 and the
"{S, P2}" in #1364 as "the mediator with either partner". They are not evidence that one party
matters more.

## Limits

Eight cases at ρ = 1 only. Exact ties hold to PHI_EPS. These are toy hubs.

## Reproduce

```
python -m org_frontier.studies.shared_error_core_ties.run   # ~10 s
```
