# How much a one-person cut costs when the two kinds of noise are uneven

Pre-registered in GitHub commit `0503f54ff8eb00fa3ca192b0d9ae15d9cecd305a` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Extends the effect-value formula of `spare_cut_value` (PR #1226) to the uneven rates of `asymmetric_noise_law` (PR #1219).

```
python org_frontier/studies/asymmetric_cut_value/run.py --quick           # CI: three named networks, about 4 seconds
python org_frontier/studies/asymmetric_cut_value/run.py --write --jobs 4  # full grid (64 networks), about 1 minute
python org_frontier/studies/asymmetric_cut_value/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and all four hypotheses held in every cell. No bar was missed.**
- In the all-on k = m case, a cut of s people's outgoing links has effect P log2((1-p10)/lam), with P = (1-p10)(1-q10)^m and lam = 2^{-s}(1-p10)+(1-2^{-s})p01. For s = 1, lam is the midpoint ((1-p10)+p01)/2. When the rates are even this is `spare_cut_value.effect`. The all-off k = 1 twin is the same formula with the four rates flipped, and is *not* equal to the all-on value when the rates are uneven.
- C1 14/14 (largest difference 0.0). C2 64/64 (largest difference 1.7e-15).
- H1 32/32 one-person all-on (largest difference 9.4e-16). H2 24/24 two-person all-on (largest difference 1.8e-15).
- H3 people→hub-only equals the full named cut, exactly 0.0 in all 64 + 48 cases.
- H4 all-off is the rate flip: 32/32 and 24/24 (largest differences 3.9e-16 and 6.7e-16).
- Smallest one-person effect 0.096824 (m = 5, 0.22 / 0.22 / 0.28 / 0.28). Largest 0.660089 (m = 2, 0.10 / 0.10 / 0.31 / 0.07, all-off).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin 000a8fd3 -->
