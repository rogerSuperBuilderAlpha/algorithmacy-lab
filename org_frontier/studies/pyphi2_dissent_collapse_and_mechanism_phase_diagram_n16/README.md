# Dissent collapse mechanism and continuous phase diagram (n = 12, 16)

Round 36 Track 1 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374) using FactoredTPM.

## Hypotheses

Written before the runs.

1. The d = 1 dissent collapse on ferromagnetic logistic/Ising networks is structural (the lone dissenting unit opposes the specified consensus transition and is severed at zero intrinsic cost), not a temperature artifact.
2. Interpolating continuously from monotone consensus (p_blend = 0.0) to synergistic noisy_xor (p_blend = 1.0) at n = 16 reveals a sharp phase boundary where dissent-tolerant whole-system integration turns on.

## How to run

    python study.py   # writes results/summary.json, about 24 s

## Results

Both hypotheses held (23.6 s total):

1. Held across all four coupling temperatures (beta = 0.4, 0.7, 1.0, 1.5), both symmetric and asymmetric Ising, at n = 12 (EXACT) and n = 16 (UPPER_BOUND). At n = 12, the lone dissenter u0 is severed along the unidirectional cut u0 -> u1..u11 with effect_phi = 0.0 (cause_phi > 0), because removing an opposing input cannot reduce the intrinsic specification of the all-on effect state. At n = 16, the analogous zero-cost directional cut isolates u0 or its neighborhood (u0, u1, u15) with cause_phi = 0.0.
2. Held with a two-stage phase transition at n = 16 (identical across IIT_4_0_2023 and IIT_4_0_2026):
   - p_blend = 0.00, 0.25, 0.50: 0/16 random states positive (0/6 at d = 1, 2, 4) for both logistic_ising and threshold_majority base rules.
   - p_blend = 0.75: sharp onset of heterogeneous integration — random-state coverage jumps to 12/16 (75%, mean phi_s 5.25e-3) for logistic_ising and 10/16 (62.5%, mean phi_s 1.94e-3) for threshold_majority, with d = 2 (4/6) and d = 4 (3/6) turning positive while lone-dissenter d = 1 remains 0/6.
   - p_blend = 1.00 (pure noisy_xor): 16/16 (100%) random states positive (mean phi_s 0.1125) and 6/6 positive at d = 1, 2, 4.
