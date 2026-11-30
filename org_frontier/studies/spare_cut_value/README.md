# How much a one-person cut costs, when it is not free

Pre-registered in commit `acc2d0f8911970115ab49c41d536b06a016cd34c` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Gives the missing effect-value formula for the non-free people-outgoing cuts of `spare_person_cut` (PR #1210), from the effect-side rule of `cause_effect_link_cuts`.

```
python org_frontier/studies/spare_cut_value/run.py --quick           # CI: three named networks at p=0.18 q=0.16, about 4 seconds
python org_frontier/studies/spare_cut_value/run.py --write --jobs 4  # full grid (128 networks), about 2 minutes
python org_frontier/studies/spare_cut_value/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and all four hypotheses held in every cell. No bar was missed.**
- In the all-on k = m case, a cut of s people's outgoing links has effect P log2((1-p)/lam), with P = (1-p)(1-q)^m, lam = 2^{-s}(1-2p)+p. For s = 1 this is P log2(2(1-p)). The all-off k = 1 twin is the same number.
- C1 128/128 (largest difference 1.9e-15). C2 112/112 (largest difference 2.2e-16).
- H1 128/128 one-person (largest difference 9.4e-16). H2 96/96 two-person (largest difference 1.7e-15).
- H3 people→hub-only equals the full named cut, exactly 0.0 in all 128 + 96 cases.
- H4 twins: 64/64 and 48/48 (largest differences 1.1e-15 and 1.6e-15).
- Smallest one-person effect 0.025978 (m = 5, p = 0.38, q = 0.33). Largest 0.622736 (m = 2, p = 0.09, q = 0.11).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin da1b9f18 -->
