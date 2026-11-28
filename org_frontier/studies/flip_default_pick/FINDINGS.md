# The default verdicts of a count profile and its flip differ because the tie order reverses: 24 of 24 predicted from one table

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9, six-node networks (five parties copy S; S' = h(count of ones)). Hypotheses (`hypotheses.md`,
commit `31d18e4f` on `study/flip-default-pick`, together with `run.py` and `score.py`; unedited afterwards) were fixed before the run. Disclosure:
I had seen the stored default values and the list of 16 differing profiles (five_count_profiles); I had not run any tie table for these profiles.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 highest-pick Φ of own table = stored default Φ of the flip, 16 differing profiles | **held**: 16 of 16 |
| H2 same for 8 control profiles (seed 4001, from the 46 with equal defaults) | **held**: 8 of 8 |
| H3 lowest-pick Φ of own table = own stored default Φ, 24 profiles | **held**: 24 of 24 |
| H4 no effect-side tie in any of the 24 | **held**: 0 of 24 |
| H5 lowest and highest pick differ for 16 of 16 differing profiles, at most 2 of 8 controls | **held**: 16 of 16 and 0 of 8 |
| H6 24 tie tables under 20 minutes on 5 cores | **refuted**: 1,320 s (22.0 min, 4 workers on a shared machine) |

Tolerance 1e-6. Profile strings list h(0)..h(5); the flip of p is h'(c) = 1 - h(5 - c).

## What it means

The default-verdict differences between a count profile and its flip are produced entirely by PyPhi's tie rule (lowest index). This is the same mechanism as the
numbering dependence in the four-party family, with the reversal of order as the relabelling. It also shows the one-run model works with a reversing relabelling
(highest instead of lowest), not only for permutations of parties.

## Limits

24 of the 62 profiles (all 16 differing plus 8 of the 46 equal-default controls); the other 38 were not run. Six-node deterministic networks with no effect-side ties only.
The post-hoc question of why the four extra non-binders of five_count_profiles do not bind is untouched.
