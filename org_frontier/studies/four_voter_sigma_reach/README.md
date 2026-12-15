# four_voter_sigma_reach

Which of #1538's 770 four-voter "need all four voters" points can the hub's own next reading σ match, at some (p, q), and over what region? Extends #1543's closed form from three voters to four.

**Result:** 324 of the 770 points (32 of 73 classes) are reachable, 446 are not. Reachability needs only two numbers, τ0 and f: ρ = (τ0 − f)/(½ − f) must be below ln 2/(1 + ln 2) = 0.409384 (after complementing to f ≤ ½; the needed σ is then 0). The region is q ≤ q*(p). PyPhi at 604 boundary and corner points: 128/128 just-inside points are all-four-only, none of the 476 others is; class signs follow the formula at all 604 × 15 classes; 10 of 11 hypotheses supported, the sia-sign clause of H11 refuted at 8 points (class c49, sia Φ = 0).

```
python -m org_frontier.studies.four_voter_sigma_reach.study --quick
python -m org_frontier.studies.four_voter_sigma_reach.study --compute --jobs 2
python -m org_frontier.studies.four_voter_sigma_reach.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (derivation and prediction tables), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-which-four-voter-cases-the-hub-allows.md`](../../../substack/experiments/2026-12-14-which-four-voter-cases-the-hub-allows.md).
