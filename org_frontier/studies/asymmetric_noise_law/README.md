# When the two kinds of noise are uneven, the same formula still works

Pre-registered in commit `299c157ef53c7bf45bfe0b0893d622d15d459a9d` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Extends `system_phi_closed_form` and the free-cut zeros of `spare_person_cut` (PR #1210) to the case where a 0 turning into a 1 is not as likely as the reverse.

```
python org_frontier/studies/asymmetric_noise_law/run.py --quick           # CI: three named networks, about 2 seconds
python org_frontier/studies/asymmetric_noise_law/run.py --write --jobs 4  # full grid (96 networks), about 1–2 minutes
python org_frontier/studies/asymmetric_noise_law/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and all four hypotheses held in every cell. No bar was missed.**
- A cut hub→person link is a fair coin *then* the people channel, so P(person=1) = q_cut = ((1-q10)+q01)/2, and Lh = log2((1-q10)/q_cut). When the two people-rates are equal this is the old closed form.
- C1 and C2: the eight symmetric all-on cells match the old `system_phi_closed_form` law and the new formula (largest observed difference 4.4e-16).
- H1: 32/32 all-on twins match the new formula and the predicted family (largest difference 4.4e-16; 29 people→hub, 3 hub→people).
- H2: 32/32 all-off twins match the same formula with the four rates flipped (largest difference 1.9e-15).
- H3: 64/64 binding (44 cause, 20 effect); largest cause/effect difference 7.1e-15.
- H4: 32/32 spare-on zeros, every one exactly 0.0.
- Smallest twin phi 0.109030 (m = 5, noisier symmetric control). Largest 1.153316 (m = 4, commit-flipped 0.24, 0.07, 0.13, 0.13).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).

<!-- nudge CI after snapshot pin 1f232a4a -->
