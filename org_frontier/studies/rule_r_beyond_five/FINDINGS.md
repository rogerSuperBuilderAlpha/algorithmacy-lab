# Rule R still predicts binding at three and six parties; the 40-minute time bound did not hold

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9 for binding, equality tolerance 1e-6. Hypotheses
(`hypotheses.md`, commit `0a09ecb1` on `study/rule-r-beyond-five`, with the original `run.py`, `score.py`,
and `common.py`) were fixed before any run of this script. After that commit, `run.py` was edited to add a
cache under `$RR_CACHE`, to run the 14 three-party profiles first and then interleave six-party rule-R-fail
and rule-R-pass profiles, to stop dispatching new tables after a `--budget` of seconds, and to write
`results/results.json` only once every profile is cached. The per-table computation itself (`tie_table`,
`phi_tie_max`, `phi_default`, `effect_ties`) was not changed. The `seconds` field stored in the results is
the sum of the 62 per-table times, not wall-clock time (the tables were filled in chunks on a shared machine).

The three-party family is all 14 non-constant profiles. The six-party family is the 48-profile sample of
`common.sample_six()` (seed 5101): 24 rule-R-fail and 24 rule-R-pass profiles, closed under reverse-complement,
including AND6, OR6, NOR6 and NAND6.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 all 24 sampled six-party rule-R-fail profiles have best-tie Φ ≤ 1e-9 | **held**: 24 of 24 |
| H2 all 24 sampled six-party rule-R-pass profiles have best-tie Φ > 1e-9 | **held**: 24 of 24 |
| H3 rule R matches binding for all 14 three-party profiles (non-binders exactly 0011 and 1100) | **held**: 14 of 14 (non-binders 0011, 1100) |
| H4 reverse-complement pairs have equal best-tie Φ (1e-6) for every complete pair in the six-party sample | **held**: 24 of 24 orbits |
| H5 AND6, OR6, NOR6 and NAND6 all have best-tie Φ = 6.0 | **held**: 6.0, 6.0, 6.0, 6.0 |
| H6 no profile in the study has an effect-side tie | **held**: 0 of 62 |
| H7 the 62 tie tables take under 40 minutes with 6 workers | **refuted**: 272043.47 s (sum of per-table times) |

## After the fact (post hoc)

- Among the 24 six-party profiles that bind, there are ten distinct best-tie Φ values (rounded to 1e-6): 0.03125, 0.033736, 0.037037, 0.042594, 0.046115, 0.049983, 0.064193, 0.456092, 2.5 and 6.0.
- The 14 three-party tables were fast (34.39 s in total). The six-party tables dominate the sum (272009.08 s). The slowest table was profile 0101010 at 50214.27 s; its reverse-complement 1010101 took 18604.23 s.
- Even if the 62 per-table times were split evenly across 6 workers, the implied wall time would be far above 40 minutes. The time bound was not close.

## What it means

On these new three-party and six-party tables, rule R still marks exactly the count profiles that never bind. The four extra five-party non-binders from `five_count_profiles` sit in a pattern that also holds at three parties and in this six-party sample. The rule remains a predictor, not a claimed mechanism. The 40-minute time bound was far too tight for six-party tables.

## Limits

All 14 non-constant three-party profiles, and a 48-profile six-party sample (seed 5101) only. The other 78 non-constant six-party profiles were not run. Four-party and five-party counts were already known and were not re-run here.
