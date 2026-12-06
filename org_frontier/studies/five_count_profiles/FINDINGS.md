# Five parties: 48 of 62 count-only rules bind under some tie choice, and the non-binders are four more than the four-party pattern predicts

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; numbers are the stored rows of `five_party_ties/results/results.json`
(group "symmetric"). Hypotheses (`hypotheses.md`, commit `7d68c79c` on `study/five-count-profiles`, together with `score.py`; unedited afterwards)
were fixed before `score.py` was first run. Disclosure: I knew the headline of five_party_ties (14 of 62 symmetric rules are tie-dependent;
AND5 has Φ = 5.0); I had not looked at the per-profile rows.

## Results

| Prediction | Result |
|---|---|
| H1 between 44 and 56 of the 62 profiles bind under some tie choice | **held**: 48 of 62 |
| H2 all 10 profiles of the middle set M fail to bind | **held**: 10 of 10 |
| H3 exactly M fails (exactly 10 fail, 52 bind) | **refuted**: 14 fail; four outside M also fail: 001011, 001100, 110011, 110100 |
| H4 AND5, OR5, NOR5, NAND5 all bind | **held**: 4 of 4 |
| H5 profile and its reverse-complement have equal best-tie Φ (1e-6) in 62 of 62 | **held**: 62 of 62 |
| H6 same for the default Φ in 62 of 62 | **refuted**: 46 of 62 (16 differ) |

M = at-least-k for k = 2, 3, 4, exactly-k for k = 2, 3, and the complements of those five (10 profiles). Profile strings list h(0)..h(5).

## After the fact (post hoc, `posthoc.py`)

- The 16 profiles whose default Φ differs from their reverse-complement's form 8 pairs. In 6 of the 8 pairs the default verdict itself differs
  (one binds by default, the other does not); in the other 2 both bind with different Φ. Of the 14 tie-dependent profiles, 12 are in these pairs.
- The four extra non-binders are 001011, 110100 (each its own reverse-complement) and the pair 001100 / 110011. None is tie-dependent (best-tie Φ is 0).
- Distinct best-tie Φ values among the 48 binders: 0.053679, 0.0625, 0.072874, 0.108422, 0.11792, 0.140052, 0.167807, 0.245112,
  0.313235, 0.402506, 2.0, 5.0.
- Not tested: why the default differs inside a pair. Reversing the profile and complementing it is the same network with every node's 0 and 1 swapped,
  which reverses the order of state numbers, so "take the lowest-numbered tied state" picks differently; this is a reading, not a result.
- Not explained: why 001011, 001100, 110011 and 110100 do not bind.
