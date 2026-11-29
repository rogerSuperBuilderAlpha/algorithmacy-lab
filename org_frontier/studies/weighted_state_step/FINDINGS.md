# The all-on state of (3,1,1,1) q=4 steps exactly where the table says and by exactly 4, at three noise levels; whole Φ hides it every time

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ. Hypotheses committed first (`aba8c3e9c3538f0bbb76d70441d7e84cd7c33619`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.

**Scores: H1, H2, H3, H4 supported; H5 refuted (4 of 5 supported).**

| case | η | state | predicted ε* | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| G1 | 0.30 | 11111 | 0.4905759 | (0.4905751, 0.4905759] | 3.99998 |
| G2 | 0.15 | 11111 | 0.4960177 | (0.4960169, 0.4960177] | 3.99998 |
| G3 | 0.40 | 11111 | 0.4913043 | (0.4913036, 0.4913043] | 3.99998 |
| G1b | 0.30 | 01111 | 0.4905759 | (0.4905751, 0.4905759] | 3.99998 |
| G1b | 0.30 | 10000 | 0.4905759 | (0.4905751, 0.4905759] | 3.99998 |

- **H1 SUPPORTED.** Each bracket's upper end equals the predicted ε\* to seven digits (G1 not fully prospective, see README).
- **H2 SUPPORTED.** Jump factor 3.99998 at all three.
- **H3 SUPPORTED.** Below each step the partition is a 2-part cut of one weight-1 party's outputs (cut-matrix rows 2, 4, 2 respectively, all weight-1 parties); above it is the 5-part full partition.
- **H4 SUPPORTED (exploratory).** States 01111 and 10000 have the same bracket as 11111 at η = 0.30.
- **H5 REFUTED.** Whole Φ's ratio across the bracket is 1.0906 at η = 0.30 (0.005169 → 0.005637), 0.9998 at η = 0.15 (0.002783 → 0.002783) and 1.0518 at η = 0.40 (0.004058 → 0.004269); none is above 2.0.

## Post-hoc (not scored, written after H5 failed)
- At η = 0.30 and 0.40 whole Φ is set by state 00000 below the step (0.005169, 0.004058) and by state 10000 above it (0.005637, 0.004269); the all-on state is 0.001236 → 0.004943 and 0.000935 → 0.003742 across the same brackets, always below the maximum.
- At η = 0.15 whole Φ is set by state 10000 on both sides (0.002783 and 0.002783), while the all-on state goes 0.000626 → 0.002502, also below the maximum. I did not bisect state 10000 at η = 0.15 or 0.40 (it was bisected only at η = 0.30), so I do not say whether it steps there.

## Limits
- One rule, four parties, three η.
- The reported brackets end exactly on the prediction (tie at equality), so "equal to seven digits" means the bracket's upper end, as in earlier studies.
- Whole Φ is a maximum over states, so a state-level step is visible in it only if that state sets the maximum.
