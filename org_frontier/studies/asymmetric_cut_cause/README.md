# How much the other side of a one-person cut costs

Pre-registered in GitHub commit `df7646e2a78790928e16c087651380e8437aa83d` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Extends the effect-value formula of `asymmetric_cut_value` (PR #1233) to the cause side, under even or uneven rates.

```
python org_frontier/studies/asymmetric_cut_cause/run.py --quick           # CI: three named networks, about 4 seconds
python org_frontier/studies/asymmetric_cut_cause/run.py --write --jobs 4  # full grid (64 networks), about 1–2 minutes
python org_frontier/studies/asymmetric_cut_cause/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: all three controls and all four hypotheses held in every cell. No bar was missed.**
- In the all-on k = m case, the cause of a cut of s people's outgoing links is the effect value of `asymmetric_cut_value` divided by D, the same D as in `asymmetric_noise_law`. When the rates are even this is `cause_effect_link_cuts.value` on the cause side. The all-off k = 1 twin is the same formula with the four rates flipped.
- C1 14/14 (largest difference 1.1e-16). C2 64/64 (largest difference 1.4e-15). C3 64/64 and 48/48 (largest differences 5.8e-16 and 1.1e-15).
- H1 32/32 (largest difference 2.2e-16). H2 24/24 (largest difference 2.2e-16).
- H3 people→hub-only equals the full named cut, exactly 0.0 in all 64 + 48 cases.
- H4 all-off is the rate flip: 32/32 and 24/24 (largest differences 3.3e-16 and 5.6e-16).
- Smallest one-person cause 0.047499 (m = 5, 0.26 / 0.26 / 0.21 / 0.21). Largest 0.650687 (m = 2, 0.23 / 0.08 / 0.26 / 0.05, all-on).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin 52d81d17 -->

<!-- nudge CI after snapshot pin 267a010a -->
