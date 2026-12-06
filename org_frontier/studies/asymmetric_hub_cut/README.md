# How much a cut from the hub to its people costs when the two kinds of noise are uneven

Pre-registered in GitHub commit `7822760cb3f700e4700dce9c740ecb121255959b` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Gives the cost of cutting e of the hub's outgoing links to people, under even or uneven rates, on both the effect side and the cause side.

```
python org_frontier/studies/asymmetric_hub_cut/run.py --quick           # CI: three named networks, about 4 seconds
python org_frontier/studies/asymmetric_hub_cut/run.py --write --jobs 4  # full grid (64 networks), about 1–2 minutes
python org_frontier/studies/asymmetric_hub_cut/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and all four hypotheses held in every cell. No bar was missed.**
- In the all-on k = m case, cutting e hub-to-people links has effect P e Lh and cause (P / D) e Lh, with Lh = log2((1-q10)/q_cut) and q_cut = ((1-q10)+q01)/2. When the rates are even this is `cause_effect_link_cuts.value` for Eh = the first e people, S = (). The all-off k = 1 twin is the same formula with the four rates flipped. The two-link values are twice the one-link values.
- C1 14/14 effect and 14/14 cause (largest differences 1.1e-16 and 5.6e-17). C2 64/64 (largest difference 1.1e-15).
- H1 32/32 (largest difference 1.6e-15). H2 32/32 (largest difference 2.8e-16).
- H3 24/24 effect and 24/24 cause (largest differences 3.2e-15 and 5.6e-16).
- H4 all-off is the rate flip: 32+32 and 24+24 (largest differences at most 5.6e-16).
- Smallest one-link effect 0.145110 (m = 5, 0.09 / 0.21 / 0.06 / 0.27, all-off). Largest 0.511172 (m = 2, 0.21 / 0.09 / 0.27 / 0.06, all-off). Smallest one-link cause 0.047419 (m = 5, 0.30 / 0.30 / 0.20 / 0.20). Largest 0.655922 (m = 2, 0.21 / 0.09 / 0.27 / 0.06, all-on).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin cf0cd06f -->
