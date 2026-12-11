# ergodic_core_components — findings (B4)

**Verdict: NO_CORE_COMPONENT_LINK.** Whether the mediator S sits in the
major complex does not predict the number of attractors past the
pre-registered margin of 0.5, at three nodes or at four. All five
hypotheses are refuted.

In-silico Boolean forms only. Hypotheses committed alone in `3e60ccbf`
before `forms.py`, `run.py` or `analyze.py` existed. Run: n = 3, 4,096 forms
in 91.34 s; n = 4, 400 forms in 146.94 s; 4 workers. Instrument gate passed
(memoryless triadic Φ = 2 with core WSC; sticky dyadic Φ = 0).

## Results

| | n = 3 (4,096) | n = 4 (400) |
|---|---:|---:|
| S in core | 2,210 | 245 |
| S out (incl. no complex) | 1,886 | 155 |
| no complex at all | 1,088 | 4 |
| mean attractors, S in | 1.7891 | 2.0204 |
| mean attractors, S out | 1.3457 | 1.9032 |
| difference | **0.4434** | **0.1172** |
| one-sided Mann–Whitney p | 9.563e-94 | 0.1123 |
| indegree-stratified D | **0.4085** | **0.1132** |
| stratified permutation p | 0.0005 | 0.1034 |
| basin entropy, S in / out | 0.5302 / 0.2345 | 0.6026 / 0.5485 |

By mediator indegree (mean attractors, S in vs S out):

| indegree | n = 3 | n = 4 |
|---|---|---|
| 0 | in 0 forms; out 512, 1.2500 | in 0; out 4, 1.7500 |
| 1 | 668, 1.8263 vs 356, 1.3371 | 5, 2.0000 vs 3, 1.6667 |
| 2 | 1,542, 1.7730 vs 1,018, 1.3969 | 27, 2.0000 vs 16, 1.9375 |
| 3 | — | 213, 2.0235 vs 132, 1.9091 |

Restricted to the 3,008 n = 3 forms that have a major complex (H5):
S in 2,210 vs S out 798, difference **0.0623**, Mann–Whitney p 0.01624.

## Hypotheses

| hypothesis | result |
|---|---|
| H1 n = 3: S in core has ≥ 0.5 more attractors, p < 0.05 | **REFUTED** (diff 0.4434; p passes, margin fails) |
| H2 n = 3: indegree-stratified D ≥ 0.5, p < 0.05 | **REFUTED** (D 0.4085, p 0.0005) |
| H3 n = 4: same as H1 | **REFUTED** (diff 0.1172, p 0.1123) |
| H4 n = 4: same as H2 | **REFUTED** (D 0.1132, p 0.1034) |
| H5 n = 3, forms with a complex only | **REFUTED** (diff 0.0623, p 0.01624) |

## Reading

At n = 3 there is a real, highly significant gap of about 0.44 attractors,
but it is under the margin and almost all of it comes from one group: forms
with no complex at all. Those 1,088 forms average 1.0662 attractors; the 798
forms whose complex leaves S out average 1.7268, close to the 1.7891 of the
S-in-core forms (post hoc split, printed by `analyze.py`). Once a form has
any complex, whether S is in it moves the attractor count by 0.06. At
n = 4 almost every form has a complex (396 of 400) and the gap is 0.12 and
not significant.

So the agenda's support case — S-in-core forms have more components — does
not hold. What tracks attractor count on this family is whether the form has
any irreducible complex, not whether the mediator belongs to it. That last
sentence is a post hoc reading, not a tested hypothesis.

## Limits

Each node reads every other node; no self-input. n = 4 is a 400-form sample
(seed 11), not a census. The major complex is the one `major_complex`
returns at the reachable state with the largest φ; ties between complexes
within a state are not enumerated. Attractors are those of the synchronous
deterministic map. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_core_components/run.py --jobs 4   # about 4 min on 4 cores
python org_frontier/studies/ergodic_core_components/analyze.py --ci   # about 7 s; recomputes 35 rows
```

Output of the analysis run: `results/analyze_output.txt`. After the first scoring run, one
printed line (the post hoc no-complex split) was added to `analyze.py`; the hypothesis scoring
did not change, and the scores were identical on the rerun.
