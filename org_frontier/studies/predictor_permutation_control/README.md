# Predictor v2 against tight permutation controls, on a fresh random set

Predictor v2 (PR #1145, frozen, not refitted) is tested on 1,150 fresh random networks (seed 20261204; 500 three-node, 500 four-node, 150 five-node) against the full search, with permutation nulls that are much tighter than #1145's shuffled-label refit control. Pre-registered (hypotheses, bars, controls) in commit `80f459c168a579c0e6438e60c4630910bc16a5e4`, before any test network ran. Pinned PyPhi b78d0e342.

```
python org_frontier/studies/predictor_permutation_control/run.py --quick   # CI subset (2 networks)
python org_frontier/studies/predictor_permutation_control/run.py --write --jobs 7   # full run (1,150 networks + permutation analysis), about 6 minutes
python org_frontier/studies/predictor_permutation_control/run.py --from-results   # permutation analysis only, from the stored rows (numpy only)
python org_frontier/studies/predictor_permutation_control/posthoc.py   # post-hoc intervals and one two-feature refit
```

**Result: all six hypotheses held as written and all four controls passed.** v2 got 496 of 704 (70.5%) on stopped random 3- and 4-node networks (bar 68%); none of 10,000 label permutations matched it (null mean 50.2%, sd 1.9 points, max 56.5%); it beat 998 of 1,000 shuffled-training-label refits (bar 975; the refits range 27.4% to 71.0%, sd 10.1 points, so that null is wide, which is why the label-permutation test is the sharper one). Permuting single features (one column at a time) gave links severed -8.4 points and score size -4.6, and -0.3 and -0.8 for the two stop-position features. **Correction (see `stop_position_matters`): that last reading was wrong.** The stop-position features do carry information; permuting both stop columns together costs 5.2 points on these same rows, as much as the score column (4.8). One-at-a-time permutation hid it. Details, per-size results and the post-hoc look: [FINDINGS.md](FINDINGS.md).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [posthoc.py](posthoc.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
