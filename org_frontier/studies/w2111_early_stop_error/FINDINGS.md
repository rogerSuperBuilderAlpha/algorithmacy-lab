# How large the early-stop score error is on (2,1,1,1) (2 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of all 32 states of (2,1,1,1) quota 3 at η = 0.25, ε = 0.470. Hypotheses committed first (`c49099a0df372c9cbe42253c4030e773c7d0cb3b`), before any Phi at this (η, ε) of this rule. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, the error = reported nphi minus true-minimum nphi, and the full-walk minimum only). No Phi was recomputed after that.

**Scores: H1 and H2 supported; H3, H4, and H5 refuted (2 of 5).**

The error is the reported normalized score minus the true minimum normalized score from a full walk of all 1,061 cuts.

| state | kind | stop | Φ | nphi | true-min position (nphi) | error |
|---|---|---|---|---|---|---|
| 11110 | one-light-off | 23 | 0 | 0 | 152 (−0.001317581457) | 0.001317581457 |
| 11101 | one-light-off | 23 | 0 | 0 | 301 (−0.001317581457) | 0.001317581457 |
| 11011 | one-light-off | 26 | −0.000307188410 | −0.000051198068 | 45 (−0.001317581457) | 0.001266383389 |
| 00111 | largest error (tie) | 6 | −0.010557337680 | −0.001319667210 | 8 (−0.003572110569) | 0.002252443359 |
| 01000 | largest error (tie) | 6 | −0.010557337680 | −0.001319667210 | 8 (−0.003572110569) | 0.002252443359 |
| 10111 | largest error (tie) | 6 | −0.010557337680 | −0.001319667210 | 8 (−0.003572110569) | 0.002252443359 |
| 11000 | largest error (tie) | 6 | −0.010557337680 | −0.001319667210 | 8 (−0.003572110569) | 0.002252443359 |
| 00100 | smallest positive error (tie) | 26 | −0.000307188410 | −0.000051198068 | 45 (−0.001317581457) | 0.001266383389 |
| 01011 | smallest positive error (tie) | 26 | −0.000307188410 | −0.000051198068 | 45 (−0.001317581457) | 0.001266383389 |
| 10100 | smallest positive error (tie) | 26 | −0.000307188410 | −0.000051198068 | 45 (−0.001317581457) | 0.001266383389 |
| 11111 | all-on | 1060 | 0.005373850473 | 0.001343462618 | 46 (0.001343462618) | 0 |
| 00000 | all-off | 1060 | 0.005373850473 | 0.001343462618 | 46 (0.001343462618) | 0 |
| 01111 | S off, voters on | 1060 | 0.005373850473 | 0.001343462618 | 46 (0.001343462618) | 0 |
| 10000 | S on, voters off | 1060 | 0.005373850473 | 0.001343462618 | 46 (0.001343462618) | 0 |

- **H1 SUPPORTED.** 20 of the 32 states stop with Φ < 0, and in every one of those 20 the error is strictly positive.
- **H2 SUPPORTED.** In 00000, 11111, 01111, and 10000, the error is 0 (reported nphi equals the true minimum, to within 10^{-15}).
- **H3 REFUTED.** The prediction was that all three one-light-off states would stop at a cut with Φ < 0, with a later cut cheaper. 11011 does that: it stops at position 26 with Φ = −0.000307188410, and a later cut is cheaper. 11110 and 11101 stop at position 23 with Φ = 0, not Φ < 0, though a later cut is cheaper in both.
- **H4 REFUTED.** The three one-light-off states do not share one error. 11110 and 11101 share 0.001317581457, but 11011 is 0.001266383389.
- **H5 REFUTED.** The largest error (0.002252443359) is not more than twice the smallest strictly positive error (0.001266383389); the ratio is about 1.78.

## Post-hoc (not scored)

Besides the 20 slightly-negative stops, eight further states stop with Φ exactly 0, and in every one of those eight a later cut is cheaper, so the error is also strictly positive. Those eight are 00001, 00010, 01101, 01110, 10001, 10010, 11101, and 11110. Altogether, 28 of the 32 states have a strictly positive error; only the four H2 exceptions have error 0. The 28 strictly positive errors range from 0.001266383389 to 0.002252443359. The median of those 28 is 0.001525377761. In 11011, the stop cut's cause-side ratio equals 4ε(1 − ε) = 0.9964 exactly. In 11110 and 11101, the stop cut's cause-side ratio is 1.125, not that formula. In all three one-light-off states, the unique minimum is the isolate of the off light (positions 152, 301, and 45; `n_at_min` = 1 in each).

## Limits

- One rule, one (η, ε), 32 states.
- No closed formula is claimed for the size of the error.
- No ranking of which state has the largest error was pre-registered, because this rule had no already-measured 32-state error table.
