# State 10000 at η = 0.15 jumps by 4 at (0.4959085, 0.4959090], just short of the ones-class position 0.4960177

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 10000. Hypotheses committed first (`34c3c98ad6308140f01f653dd5b71c3ed39ad536`).
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, bisection, and scoring only).

**Scores: H1, H2 supported (2 of 2).**

| case | η | state | starting window | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| G15 | 0.15 | 10000 | (0.4791247, 0.4959177] | (0.4959085, 0.4959090] | 3.99987 |

- **H1 SUPPORTED.** The tight jump factor is 3.99987. Values across the bracket: 0.000715189 → 0.002860660. (The 3.53 ratio across the wide starting window is not the tight jump: Φ falls from 0.000807184 at the left end to 0.000715189 just below the step, then jumps.)
- **H2 SUPPORTED.** Below the bracket the MIP is a 2-part cut of one weight-1 party's outputs (row 2); above it is the 5-part full partition.

## Post-hoc (not scored)

- The ones-class table position at this η is 0.4960177. The measured bracket sits about 1.09 × 10⁻⁴ earlier. In #1197, state 01111 at the same η stepped at (0.4959693, 0.4959700], also early but by a smaller amount (about 4.8 × 10⁻⁵). I did not fit a formula to these two offsets.
- I did not test any other η.

## Limits
- One rule, one state, one η. No prospective position was tested.
- The left end of the starting window is not the local minimum just below the step, so a wide-window ratio understates the tight jump.
