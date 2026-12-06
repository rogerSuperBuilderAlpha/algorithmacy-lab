# Findings: a silent unit lowers φ only where it can matter

PyPhi pin `b78d0e342`; subgroup {S, P1, P2}, "and", (2,1), r = 0.1, state 0,0,0,0,1,0 (S,P1,P2,P3,L,Z). Hypotheses committed in
`4ea6d476` before the run. Controls passed: REF 1.2363795, WIRE 0.2906019.

| wiring of the always-off Z | φ({S,P1,P2}) |
|---|---:|
| Z not wired in (IGNORE) | 1.2363795 |
| P' = S AND (L OR Z) | 1.2363795 |
| P' = S AND (L AND NOT Z) | 0.2863235 |
| P' = S AND (L XOR Z) | 0.2906019 |

- H1 supported: OR and IGNORE equal REF.
- H2 supported: XOR equals the shared-flip WIRE value (0.2906019) to 1e-9.
- H3 supported: ANDNOT is below REF (0.2863235 vs 1.2363795).
- H4 supported: ANDNOT and XOR differ (0.2863235 vs 0.2906019).
- **H5 refuted:** I predicted XOR < ANDNOT < REF. The order is ANDNOT < XOR < REF.

**What it means.** The explanation I gave in `shared_flip` was too broad ("an always-off unit is treated as unconstrained in the
past"), and `silent_unit` refuted its two consequences. The pattern here fits a narrower version: a wired-in always-off unit lowers
φ when the party output depends on it at L = 1 (ANDNOT, XOR), and does not when it cannot (OR, IGNORE). This is a pattern in one
state of one subgroup, not a proof of the mechanism. Consequence for `shared_flip`: its six-unit system is a different system from the
five-unit one, because the XOR wiring makes the parties depend on N, so the five-unit baseline is not a like-for-like control for it.
Its own e = 0 values (the "and" top 1.000000, "or" top 1.000000) are the like-for-like baseline.

Limits: one subgroup, one state, one quota pair, four gates. Not tested: the same at other states, or other subgroups.
