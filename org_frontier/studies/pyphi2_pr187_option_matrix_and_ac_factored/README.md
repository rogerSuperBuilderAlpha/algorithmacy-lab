# Option-matrix stress test and Actual Causation FactoredTPM parity (PR #187)

Round 36 Track 2 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374).

## Hypotheses

Written before the runs.

1. All 14 non-default valid configuration overrides across iit4_2023 and iit4_2026 execute cleanly without crashes or parity breaks.
2. Actual Causation (pyphi.actual.Transition and account) using FactoredTPM matches dense Substrate TPM bit-for-bit at n = 5, 6, 7.

## How to run

    python study.py   # writes results/summary.json, about 4 s

## Results

Both hypotheses held (3.85 s total, 0 upstream bugs):

1. Held. 14/14 option-matrix overrides passed with 0 errors: CONCRETE == ANALYTICAL relations (0.0 diff under both IIT_4_0_2026 and IIT_4_0_2023), shortcircuit_partitions=False == default (0.0 diff), and single_micro_units_with_selfloops_have_phi toggled 1-unit self-loop phi cleanly (0.321928 vs 0.0).
2. Held. Actual Causation accounts on FactoredTPM matched dense Substrate TPM with 0.00e+00 max alpha diff across all irreducible cause and effect links at n = 5, 6, 7.
