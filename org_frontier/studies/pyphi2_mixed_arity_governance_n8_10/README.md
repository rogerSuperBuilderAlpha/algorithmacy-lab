# Mixed-arity / non-binary organizational governance (n = 8, 9, 10)

Round 34 Study B of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM under EXACT search.

## Hypotheses

Written before the runs.

1. Binary (all_binary), ternary auditor (ternary_auditor), and ternary cohort+auditor (ternary_cohort_and_auditor) governance architectures run cleanly under EXACT search at n = 8, 9, 10 with positive phi_s under both IIT_4_0_2023 and IIT_4_0_2026.
2. Unit-permutation invariance holds to < 1e-12 on mixed-arity FactoredTPM.
3. Cyclic ternary state-relabeling invariance (0 -> 1 -> 2 -> 0) holds to < 1e-12 on mixed-arity FactoredTPM.

## How to run

    python study.py   # writes results/summary.json, under 1 s

## Results

All three hypotheses held (0.27 s total):

1. Held. Every architecture at n = 8, 9, 10 ran under EXACT search with positive phi_s. Expanding roles from binary to ternary monotonically lowered phi_s at fixed coupling temperature (n=8: 0.02382 -> 0.01657 -> 0.00768; n=9: 0.01647 -> 0.01040 -> 0.00705; n=10: 0.01276 -> 0.00849 -> 0.00526), reflecting higher local state entropy per ternary unit.
2. Held. Unit-permutation max_diff = 0.0 across both formalisms.
3. Held. Cyclic ternary state-relabeling max_diff = 0.0 across both formalisms.
