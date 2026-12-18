# output_noise_onset_equation

Is there an output-noise version of #1476's input-noise onset equation? Hub-and-voter rules with ≤ 4 voters, state 0…0, two output-noise
models from the repo's own code: noise on the hub's output (p) and on the voters' copies (q). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result: no.** The derivation shows the specified effect state can never switch under output noise (ii(1) < p < 1 − p < ii(0)), so the
onset equation has no root. PyPhi agrees on 400 grid cells: Φ(0…0) is never negative; it is positive for 1of2/1of3/1of4 and exactly 0 for the
other five tables. H1–H4 supported (4 of 4).

```
python -m org_frontier.studies.output_noise_onset_equation.study --quick              # seconds
python -m org_frontier.studies.output_noise_onset_equation.study --compute --jobs 2   # 400 cells, about a minute
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-output-noise-onset-equation.md`](../../../substack/experiments/2026-12-13-output-noise-onset-equation.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
