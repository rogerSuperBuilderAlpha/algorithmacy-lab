# zero_crossing_prediction — findings

**Verdict: the prediction held. All four hypotheses held.** #1368 explained the negative whole Φ
with two straight lines. Those lines predicted where Φ changes sign: ρ* ≈ 0.4898 at η = 0.2 and
ρ* ≈ 0.3506 at η = 0.1. On both sides of each predicted point, Φ has the predicted sign, even
±0.01 away. Both probabilities match the predicted lines to the printed precision.

Hypotheses committed alone in `2f4b3b4a`, then `run.py` in `ed5aee12`, before any Φ. C1 (Probe 457
gate) passed. Full output: `results/run_output.txt`.

**Disclosure.** ρ = 0.50 at η = 0.2 is not a fresh point: #1367 already computed it (−0.001384),
and it is one of the five values the lines came from. I did not notice this when writing the
hypotheses. The other seven points are new. The hypotheses still hold if that point is dropped.

## Results (3-of-5, k = 3)

| η | ρ | side of ρ* | whole Φ | P(effect), uncut (predicted) | P(effect), cut (predicted) |
|---|---|---|---:|---:|---:|
| 0.2 | 0.45 | below | 0.000338 | 0.878144 (0.878144) | 0.874400 (0.874400) |
| 0.2 | 0.48 | below | 0.000083 | 0.873882 (0.873882) | 0.872960 (0.872960) |
| 0.2 | 0.50 | above | −0.001384 | 0.871040 (0.871040) | 0.872000 (0.872000) |
| 0.2 | 0.53 | above | −0.005445 | 0.866778 (0.866778) | 0.870560 (0.870560) |
| 0.1 | 0.31 | below | 0.000203 | 0.963094 (0.963094) | 0.960840 (0.960840) |
| 0.1 | 0.34 | below | 0.000053 | 0.960350 (0.960350) | 0.959760 (0.959760) |
| 0.1 | 0.36 | above | −0.000748 | 0.958522 (0.958522) | 0.959040 (0.959040) |
| 0.1 | 0.39 | above | −0.003144 | 0.955778 (0.955778) | 0.957960 (0.957960) |

| hypothesis | result |
|---|---|
| H1 positive below ρ* | SUPPORTED (4/4) |
| H2 negative above ρ* | SUPPORTED (4/4) |
| H3 probabilities on the predicted lines (1e-9) | SUPPORTED (8/8) |
| H4 cut {P1} \| rest | SUPPORTED (8/8) |

## Reading

The account in #1368 makes correct new predictions. When three readings share errors, the sign of
the five-party majority's Φ is set by whether the cut makes the system's specified next state more
or less likely. That is decided by two probabilities that move in straight lines with ρ.

Φ falls faster above the crossing than it rises below it. At η = 0.2, it is +0.000083 at
ρ = 0.48 and −0.001384 at ρ = 0.50. Why the slopes differ
was not tested.

## Limits

One model (3-of-5, k = 3), two noise levels, eight points. These are toy hubs.

## Reproduce

```
python -m org_frontier.studies.zero_crossing_prediction.run --write   # ~4 min
```
