# A group of people plus the hub, inside a bigger hub: the triad in the four-party hub, and beyond

Pre-registered in commit `6e0329ffa904dd20a956eb782b2656963517b486` (derivation, hypotheses, law, predictions; before the grid ran). Pinned PyPhi b78d0e342. Follows `pair_in_context` (PR #1167).

```
python org_frontier/studies/triad_in_context/run.py --quick          # CI: 2 cells, about 9 seconds
python org_frontier/studies/triad_in_context/run.py --write --jobs 7  # full grid (35 cells), about 20 seconds
python org_frontier/studies/triad_in_context/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and hypotheses H1 to H4 held in all 35 fresh cells (phi, reported family, cause value and effect value, all within 9e-16 of the law); H5 (power) was refuted as written.**
- Law: a system of the hub plus r people, taken from a hub of r + b people (b held on), has the cause side of a hub whose chance of firing when all r people were on is c = p + (1-2p)w, w = A/(A + (2^b - 1)2^r p), A = 1 + (2^r - 2)p, with normaliser D = (c + (2^r - 1)p)((1-q)^r + q^r); the effect side is unchanged. Each family's phi is the smaller of its cause and effect values, the system's phi the smaller family.
- Covers the triad in the four-party hub (r = 2, b = 1), the triad in the five-party hub (2, 2), the tetrad in the five-party hub (3, 1) and the pair in the five-party hub (1, 3), with the effect side binding in 13, 9, 11 and 0 of the 35 cells.
- H5 asked that the stand-alone law (b = 0) fail in at least 30 cells for each system. It fails in 22, 26, 24 and 35 cells, so the bar is missed for the first three. Post-hoc: the cells where the stand-alone law still holds are exactly the cells where the effect side binds (set equality, all four systems); the background changes only the cause side.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).
