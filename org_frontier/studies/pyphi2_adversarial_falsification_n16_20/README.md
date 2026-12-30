# Adversarial falsification at organizational scale (n = 16, 18, 20)

Round 34 Study C of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM and mip_search="UPPER_BOUND".

## Hypotheses

Written before the runs.

1. Subsystem autonomy under one-way cooptation: at n = 16, 18, 20, whole-system phi_s is 0.0 while the internal cohort ring subsystem (units 2..n-3, sizes 12, 14, 16) retains phi_s > 0.
2. Antagonistic / frustrated reciprocity: flipping return links from cooperative (+0.8/+0.8) to antagonistic (-0.8/-0.8) lowers or collapses whole-system phi_s at n = 16, 18, 20.
3. State-space sparsity: across 32 random states on the cooperative network at n = 16 and n = 20, fewer than 50% of states have phi_s > 0.

## How to run

    python study.py   # writes results/summary.json, about 15 s

## Results

All three hypotheses held across all sizes and both formalisms:

1. Held. Under one-way cooptation, whole-system phi_s = 0.0 at n = 16, 18, 20, while the internal cohort ring retained phi_s = 5.74e-3 (size 12), 3.29e-3 (size 14), and 1.88e-3 (size 16).
2. Held. Cooperative return (+0.8/+0.8) gave phi_s = 2.69e-3 (n=16), 1.03e-3 (n=18), and 4.97e-4 (n=20); both frustrated (+0.8/-0.8) and antagonistic (-0.8/-0.8) return collapsed whole-system phi_s to 0.0 at every size.
3. Held strongly. Across 32 random states, 0/32 (0.0%) at n = 16 and 0/32 (0.0%) at n = 20 had phi_s > 0, demonstrating extreme state-space sparsity at organizational scale compared with the coherent all-on state.
