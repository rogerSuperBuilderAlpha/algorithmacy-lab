# The tie-order reading holds for all 62 five-party count profiles: 62 of 62 for both picks

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9, six-node networks (five parties copy S; S' = h(count of ones)). Hypotheses (`hypotheses.md`,
commit `1b823588` on `study/flip-default-rest`, together with `run.py` and `score.py`; unedited afterwards) were fixed before the run. Disclosure: I knew
the stored default of all 62 profiles, that the 38 have the same default as their flips (they are the 62 minus the 16 differing profiles minus 8 controls), and
the 24 results of `flip_default_pick`; I had run no tie table for these 38.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 highest-pick Φ of own table = stored default Φ of the flip, 38 profiles | **held**: 38 of 38 |
| H2 lowest-pick Φ of own table = own stored default Φ, 38 profiles | **held**: 38 of 38 |
| H3 no effect-side tie in any of the 38 | **held**: 0 of 38 |
| H4 lowest and highest pick give the same Φ for all 38 | **held**: 0 of 38 differ |
| H5 over all 62: lowest 62/62 and highest 62/62 | **held**: 62 of 62 and 62 of 62 |
| H6 38 tie tables under 45 minutes on 4 workers | **held**: 1,435 s (23.9 min) |

Tolerance 1e-6. Profile strings list h(0)..h(5); the flip of p is h'(c) = 1 - h(5 - c).

## What it means

Together with `flip_default_pick` the reading is confirmed on every non-constant count profile: PyPhi's lowest-index tie rule, plus the reversal of state order under a
flip, accounts for every default-verdict difference between a profile and its flip (62 of 62 values predicted from one tie table each).

## Limits

H4 and H1/H2 are close to one another by construction for these 38: they are the profiles whose default already equals the flip's, so equal low/high picks are what
"no difference" means; the real test is that the picks match the stored values (76 of 76 comparisons). Six-node deterministic networks with no effect-side ties only.
The question of why four non-binders beyond the predicted ten do not bind is untouched.
