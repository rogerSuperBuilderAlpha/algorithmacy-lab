# predict_sigma

The hub's next output σ predicted from the table, p, q and η alone, and the combined test "push rule plus predicted σ gives the sign of Φ", on 18 fresh tables (3 monotone, 5 antimonotone, 4 mixed, 6 non-unate; n = 3, 4; f < ½; state 0…0; 360 points) not used in #1512, #1517, #1520 or #1524. Predictions committed first (`hypotheses.md`, fe2ccd293). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** σ = 1 iff P1 > θ, where P1 is the hub's chance of outputting 1 when all voters read 0 and θ is the single root of an explicit equation that depends on f, p, q and n. It matched PyPhi's effect state at 360/360 points, including the 20 points where σ = 1 although P1 < ½ and all 12 cells where σ flips with η. With this σ, the push rule gave the sign of Φ at 360/360 points (192 negative, 168 positive), including 14 non-unate points that are positive and 6 antimonotone points that are negative. Tally: 9 of 9 supported. `sia` equals the true minimum at 225 of 360 points; at the other 135, all negative, it is above it.

```
python -m org_frontier.studies.predict_sigma.study --quick
python -m org_frontier.studies.predict_sigma.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-predicting-the-hubs-next-move.md`](../../../substack/experiments/2026-12-13-predicting-the-hubs-next-move.md).
