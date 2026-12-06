# Why a hub that needs only some of its people can lose one person for free

Pre-registered in commit `8b00db0424635fe1f6bcb4a7721c275c67066e15` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Builds on `threshold_below_m` (PR #1180), `system_phi_closed_form`, `threshold_hub_laws` (post-hoc P1), and is the derivation behind the zero effect side already seen (all-on only) in `spare_voter_rule`.

```
python org_frontier/studies/spare_person_cut/run.py --quick           # CI: two four-person networks at p=0.17 q=0.14, about 4 seconds
python org_frontier/studies/spare_person_cut/run.py --write --jobs 4  # full grid (448 networks), about 4 minutes
python org_frontier/studies/spare_person_cut/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and all three hypotheses held in every cell. No bar was missed.**
- A cut of s people's outgoing links has effect value 0 exactly when the remaining people already meet the threshold (all-on: s ≤ m − k) or the unconstrained people still cannot (all-off: s < k). One-person: 320/320 free zeros (largest 3.0e-17) and 128/128 not-free positives (smallest 0.030811). Two-person (m ≥ 3): 192/192 and 192/192 (smallest not-free 0.014398).
- When the one-person cut is free, system phi is 0 (320/320). When it is not — (k = m, all-on) and (k = 1, all-off) — system phi equals the closed form (128/128, largest difference 2.3e-15). The two controls are those twin cases (64/64 and 64/64).
- In every twin pair, the one-person effect value is the same in the all-on k = m network and the all-off k = 1 network (64/64, largest difference 8.9e-16).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin -->
