# The swapped-noise form held at 26 of 26 fresh points on extreme votes; on non-extreme votes it predicts 0 and the measured Φ is not 0

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses committed first (`e262e0ca940e59a788bc772bdfbbb204d5bce6bc`). Whole Φ = largest Φ of the whole
group over reachable states; form = (1 − η)^n · W(0, ε), with W(0, ε) computed as its own run (no reading noise, party flip rate ε). Noise model as in
`swap_state_switch`. Set P: 26 extreme-vote cases (OR3 9, OR4 9, AND3 4, OR5 4); set Q: 8 non-extreme cases (MAJ3 and (1,1,2) q2 at η = 0.05, 0.15; ε = 0.31, 0.44).
All η and ε values are new to this line of studies. Control gate passed. Disclosure: I re-read `swap_state_switch/FINDINGS.md` first and computed no Φ for these cases beforehand.
I also had seen earlier that the 2-of-3 control gives Φ = 0 without noise, and did not connect that to H4 when writing it. Results: `results/results.json`, `results/posthoc.json`.

**Scores: H1, H2, H3, H5 supported; H4 refuted.**

- **H1 SUPPORTED (26 of 26).** The form matches the measured whole Φ to relative 1e-9 in every Set P case, e.g. OR3 η = 0.15, ε = 0.31: 0.281234321 both ways; OR4 η = 0.25, ε = 0.44: 0.020350334; OR5 η = 0.15, ε = 0.33: 0.126470961.
- **H2 SUPPORTED (4 of 4).** AND3 whole Φ equals OR3 whole Φ at (0.05, 0.31), (0.05, 0.44), (0.15, 0.31), (0.15, 0.44): 0.392628985, 0.073853408, 0.281234321, 0.052900101.
- **H3 SUPPORTED (26 of 26).** The strongest state is the quiet state (all 0 for OR, all 1 for AND3) in every Set P case, including OR5 at ε = 0.31 and 0.33, which is above OR5's quiet-state switch point of 0.30 for no reading noise.
- **H4 REFUTED (0 of 8; needed at least 5).** For MAJ3 and (1,1,2) q2, W(0, ε) is exactly 0 at ε = 0.31 and 0.44, so the form predicts 0. The measured whole Φ is above it in all 8 (the second half of H4, 8 of 8, holds trivially):
  MAJ3 0.014450212, 0.010612807 (η = 0.05), 0.031011587, 0.022776135 (η = 0.15); (1,1,2) q2 0.015721380, 0.008404415, 0.034897284, 0.018655566.
- **H5 SUPPORTED (4 of 4).** OR5 η = 0.05, 0.15 × ε = 0.31, 0.33.

## Post-hoc (found after seeing results.json; not pre-registered). `posthoc.py`

- For these two non-extreme votes the whole Φ separates into a function of η times a function of ε, in the eight points: the ratio of whole Φ at ε = 0.44 to ε = 0.31 is the same at η = 0.05 and 0.15
  (MAJ3 0.7344395, (1,1,2) q2 0.5345850), and the ratio of whole Φ at η = 0.15 to η = 0.05 is the same at ε = 0.31 and 0.44 (MAJ3 2.1460991, (1,1,2) q2 2.2197341), all to better than 1e-12 relative.
  This holds even though the strongest state changes in one MAJ3 case (η = 0.15, ε = 0.44: all-quiet state; the other three MAJ3 cases: S yes, parties no).
- The η-ratios are not any η · (1 − η)^b with integer b from 0 to 6 (3, 2.684, 2.402, 2.149, 1.923, …): b = 3 gives 2.14886 against the measured 2.14610. I found no closed form for the η dependence. With two η values only, any two-parameter form would fit, so none is claimed.

## Limits

Extreme votes up to five parties and ε ≥ 0.31; two non-extreme votes at two η and two ε. No n = 6. The separable-form finding for non-extreme votes rests on four pairs and has no explanation or holdout.

## Reproduce

```sh
python org_frontier/studies/swap_form_holdout/run.py --quick
python org_frontier/studies/swap_form_holdout/run.py --write
python org_frontier/studies/swap_form_holdout/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
