# negative_phi_anatomy — findings

**Verdict: all four hypotheses held.** The negative whole-system Φ in #1366 and #1367 comes from
the *effect* side of PyPhi's system analysis. The cut {P1} | rest makes the system's specified
next state *more* likely than the uncut system does. The generalized intrinsic difference then
gives a negative integration value, and PyPhi reports it without clipping at zero. On the cause
side, the cut lowers the probability, so the cause value stays positive.

Hypotheses committed in `26224a45`, then `run.py` in `1f75d70e`. One state of one case was looked
at before the hypotheses were written; this is disclosed in `hypotheses.md`. PyPhi's
`REPERTOIRE_DISTANCE` is `GENERALIZED_INTRINSIC_DIFFERENCE`. C1 passed: in all 10 cases, the max
φ_s over reachable states reproduces #1367's whole Φ. Full output: `results/run_output.txt`;
data: `results/results.json`.

## Results (3-of-5, k = 3; state 000000 shown; the other three reachable states have the same φ_s and effect values)

| η | ρ | φ_s | cause φ | effect φ | P(effect state), uncut | P(effect state), cut |
|---|---|---:|---:|---:|---:|---:|
| 0.1 | 0 | 0.001770 | 0.001770 | 0.028325 | 0.991440 | 0.972000 |
| 0.1 | 0.25 | 0.000505 | 0.000505 | 0.008074 | 0.968580 | 0.963000 |
| 0.1 | 0.5 | −0.011894 | 0.000750 | −0.011894 | 0.945720 | 0.954000 |
| 0.1 | 0.75 | −0.031564 | 0.002020 | −0.031564 | 0.922860 | 0.945000 |
| 0.1 | 1 | −0.050925 | 0.003308 | −0.050925 | 0.900000 | 0.936000 |
| 0.2 | 0 | 0.004260 | 0.004260 | 0.068160 | 0.942080 | 0.896000 |
| 0.2 | 0.25 | 0.002060 | 0.002060 | 0.032959 | 0.906560 | 0.884000 |
| 0.2 | 0.5 | −0.001384 | 0.000087 | −0.001384 | 0.871040 | 0.872000 |
| 0.2 | 0.75 | −0.034810 | 0.002238 | −0.034810 | 0.835520 | 0.860000 |
| 0.2 | 1 | −0.067251 | 0.004448 | −0.067251 | 0.800000 | 0.848000 |

In the negative cases, the cause φ differs between states (for example 0.000087 and 0.009268 at
η = 0.2, ρ = 0.5). The effect φ does not.

| hypothesis | result |
|---|---|
| H1 φ_s = effect φ < 0, cause φ ≥ 0 (24 state-cases) | SUPPORTED |
| H2 cut probability > uncut probability for the effect state | SUPPORTED |
| H3 cut is {P1} \| rest every time | SUPPORTED |
| H4 effect φ ≥ 0 in the ρ = 0, 0.25 cases (16 state-cases) | SUPPORTED |

## Reading

As sharing grows, both probabilities fall in exact straight lines with ρ. At η = 0.2 the uncut
probability drops 0.035520 per step of 0.25 and the cut probability drops 0.012000.

The uncut probability falls faster, and the two lines cross just below ρ = 0.5. That is where Φ
changes sign. The crossing can be worked out from the printed values; this arithmetic is post hoc
and was not pre-registered. At η = 0.2 it is ρ = 0.04608 / 0.09408 ≈ 0.490, and at η = 0.1 it is
ρ = 0.01944 / 0.05544 ≈ 0.351. Both agree with #1367, where Φ is still positive at ρ = 0.25 and
already negative at ρ = 0.5.

So the negative number is not a numerical accident. When three readings share errors, cutting
P1 off makes the system's own next state easier to predict than leaving it connected. The
definition used here allows integration to come out negative in that case. Whether a negative
φ_s should be read as "zero", or as a sign that the specified-state selection breaks down, is a
question for IIT 4.0 itself. This study does not settle it.

## Limits

One model family (3-of-5, k = 3), PyPhi pinned at b78d0e342. The effect state's selection was not
inspected beyond the printed probabilities.

## Reproduce

```
python -m org_frontier.studies.negative_phi_anatomy.run --write   # ~7 min
```
