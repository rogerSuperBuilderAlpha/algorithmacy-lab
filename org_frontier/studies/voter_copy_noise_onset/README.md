# voter_copy_noise_onset

Does voter-copy noise q (each voter's copy of the hub flipped with probability q) move the input-noise onset η* where Φ(0…0) first goes negative? Six rules (1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2) at
q ∈ {0, 0.01, 0.05, 0.10, 0.20, 0.30}. The "+1" in #1476/#1480's onset equation is replaced by c(q, n) = log2(2 / (1 + (q/(1 − q))^n)); predictions committed first. Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result: yes, later, and the c(q, n) equation predicts it.** All 36 PyPhi sign changes fall inside brackets (width ≤ 1e-5) around the prediction; shifts run from about 1e-9 to +1.347e-2 (1of2 at q = 0.30). The effect state, the weakest cut and Φ = (1 − q)^n·p1·log2(p1/f) hold at every q.
H1–H8 supported (8 of 8). No amendments.

```
python -m org_frontier.studies.voter_copy_noise_onset.study --quick              # seconds
python -m org_frontier.studies.voter_copy_noise_onset.study --compute --jobs 2   # 36 cells, a few minutes
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-voter-copy-noise-onset.md`](../../../substack/experiments/2026-12-13-voter-copy-noise-onset.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
