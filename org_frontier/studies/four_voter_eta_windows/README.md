# four_voter_eta_windows

Where in η exactly are #1538's four-voter "need all four voters" points, with the 0.01 grid removed, and which of those η ranges can the hub's own next reading σ match? Exact version of #1545's grid result, as #1543 did for X.

**Result:** the 770 grid points are 22 exact windows in η (one per symmetry class of (table, sign)), each a single interval of width 0.0103 to 0.0590; the grid missed none. Every window starts at the root of τ0 = f, because the all-four gain is s (1 − 2p)(f − τ0). 12 windows (324 grid points) are reachable by σ, reachable η from 0.0803566 to exactly 1/3; 7 of them end at ρ_sup (supremum, not attained) and 5 where a smaller voter set's gain turns positive. PyPhi at 452 edge and middle points: 130/130 inside points are all-four-only; just beyond a left edge no class is negative and Φ turns positive; 12 of 12 hypotheses supported.

```
python -m org_frontier.studies.four_voter_eta_windows.study --quick
python -m org_frontier.studies.four_voter_eta_windows.study --compute --jobs 2
python -m org_frontier.studies.four_voter_eta_windows.study --formulas
```

Files: [hypotheses.md](hypotheses.md) (method and prediction tables), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-14-the-exact-noise-ranges-for-four-voter-cases.md`](../../../substack/experiments/2026-12-14-the-exact-noise-ranges-for-four-voter-cases.md).
