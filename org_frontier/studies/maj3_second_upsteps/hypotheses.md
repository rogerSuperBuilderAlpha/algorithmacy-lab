# Hypotheses: does three-party majority (MAJ3) have a second up-step in the flip noise, and is its first up-step a factor of 3? (written before any new MAJ3 Φ was computed)

## What is being tested

MAJ3 = weights (1,1,1), quota 2 (two of three). Its whole Φ steps up in the flip noise ε at ε* = 0.5 − η(1−2η)/2 (η = reading noise). Other rules found so far have a second, smaller up-step above the first (MAJ4 at η = 0.25 and 0.30, R3/R4 at η = 0.25, 0.33, 0.45, 0.49); `r3r4_upstep_finder` asked whether MAJ3 has one too (backlog item 2). This study answers it with the up-step-only finder of `r3r4_upstep_finder`, and checks one number that comes from a derivation I made by looking at one MAJ3 system's partitions.

## What I already saw (disclosed)

- All earlier MAJ3 results, including the steps at η = 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4 (`maj3_boundary_test`, `maj3_jump_location`). The five η used here (0.08, 0.18, 0.27, 0.38, 0.44) are not among the η values I recall, so the formula's value there has not been tested by me.
- In this session I looked inside one MAJ3 system (η = 0.25) at ε = 0.43 and 0.44, state (all off): at ε = 0.43 the minimum-information partition cuts the outputs of one party; at ε = 0.44 it is the full partition, with Φ = 0.06967 = 3 × 0.023223, where 0.023223 is the score of the partition that cuts one party's input. From the exact scoring rule I derived that the step sits where the two cuts' scores are equal, and that just above the step whole Φ is exactly n times the one-party-cut score (n = 3 here), so the jump factor is 3 at the step. I did not compute whole Φ at any new MAJ3 point before writing this.
- A "second up-step" for a self-dual rule: MAJ3 equals its bit-flip dual (quota 2 = W − q + 1 for W = 3), so I expect no separate second family of steps (low-to-moderate confidence; only equal-party states were looked at).

## Method (pre-registered)

For each η in {0.08, 0.18, 0.27, 0.38, 0.44}: whole Φ (exact IIT 4.0, PyPhi pin `b78d0e342`, whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`) for MAJ3 on ε = 0.4000, 0.4025, …, 0.4975 (40 points). An **up-step** is a neighbouring pair with Φ(next)/Φ(prev) > 1.05 and Φ(prev) > 0. Each up-step is bisected on the geometric mean of its pair's Φ values to width ≤ 10⁻⁶. "Contains" means bracket low − 2×10⁻⁶ ≤ value ≤ bracket high + 2×10⁻⁶. The jump factor of a bracket is Φ(bracket high) / Φ(bracket low).

## Predictions

- **H1.** The first up-step bracket contains ε* = 0.5 − η(1−2η)/2 at every one of the five η. Predicted: yes (5 of 5). Values: η = 0.08 → 0.46640; 0.18 → 0.44240 (0.5 − 0.18·0.64/2 = 0.44240); 0.27 → 0.43790 (0.5 − 0.27·0.46/2 = 0.43790); 0.38 → 0.45440; 0.44 → 0.47360.
- **H2.** Exactly one up-step in ε = 0.4000 … 0.4975 at each η. Predicted: yes (5 of 5), low-to-moderate confidence.
- **H3.** The jump factor of the first bracket is within 3% of 3 (2.91 to 3.09) at all five η. Predicted: yes.

## Control (stop as written if it fails)

The control gate passes, and MAJ3 whole Φ at (η = 0.25, ε = 0.43) is 0.025077 and at ε = 0.445 is 0.062869, each within 10⁻⁶ of the stored values. If either fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; SUPPORTED or REFUTED (H3 is refuted if H1's bracket is missing at any η). Anything found after the scores is post-hoc and labelled.
