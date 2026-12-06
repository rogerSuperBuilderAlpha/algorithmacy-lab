# The numbering model's flip recovers the sixteen default-score gaps on all 62 count profiles

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), equality tolerance 1e-6; one full tie table per profile. Hypotheses (`hypotheses.md`,
commit `cb2106d7` on `study/reverse-complement-default`, with `run.py` and `score.py`) were fixed before any run of this
script. `run.py` was not edited afterwards. The 62 non-constant five-party count profiles are `000001` through `111110`,
the same family as `five_count_profiles` and `five_party_ties`. I had not computed a flipped default, or compared a flipped
default with a stored reverse-complement default, for any of these 62 profiles before the hypotheses commit.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 usual default equals the stored default of the same profile | **held**: 62 of 62 |
| H2 flipped default equals the stored default of the reverse-complement | **held**: 62 of 62 |
| H3 usual equals flipped if and only if the two stored defaults are equal | **held**: 62 of 62 |

Analysis plus PyPhi wall time 4548.97 s (2 workers). 0 of 62 profiles had effect-side ties. All 62 were in scope.

The usual default equals the flipped default in 46 of 62 profiles, and they differ in 16 of 62, in the same 8 pairs already listed in `five_count_profiles`. That is exactly the pattern of the stored defaults, as H3 required.

## After the fact (post hoc)

- The eight pairs whose usual and flipped defaults differ are 000110 / 100111 (0 and 0.053679), 001101 / 010011 (0 and 0.140052), 001110 / 100011 (0 and 0.313235), 010001 / 011101 (0.299560 and 0.402506), 011000 / 111001 (0.053679 and 0), 011100 / 110001 (0.313235 and 0), 100010 / 101110 (0.402506 and 0.299560), and 101100 / 110010 (0.140052 and 0). In 6 of the 8 pairs the default verdict itself differs; in the other 2 both bind with different Φ. This is the same split reported after the fact in `five_count_profiles`, now read from fresh tables through the numbering model's flip.
- The eight profiles that are their own reverse-complement (000111, 001011, 010101, 011001, 100110, 101010, 110100, 111000) all have equal usual and flipped defaults, as H3 requires.
- Earlier studies `flip_default_pick` and `flip_default_rest` already recovered these gaps by taking the highest-index tied state by hand. This run is the same comparison, done with `default_phi_under(..., flip=True)` on a new table for every profile.

## What it means

The numbering model's flip, on a fresh table for each of the 62 count profiles, matches the stored default of the profile and of its reverse-complement in every case. The sixteen default-score gaps are the same tie-order effect, now read through the helper rather than a hand-written highest-index pick.

## Limits

The 62 non-constant five-party count profiles only. The one-run numbering model does not apply to effect-side ties; none appeared here.
