# Findings: a silent unit and the failed shared_flip control

PyPhi pin `b78d0e342`; subgroup {S, P1, P2}, "and", (2,1), r = 0.1; hypotheses committed in `7442dd90`, amended in `a4986b77` before any
outcome was seen. Controls passed: REF 1.2363795 (five-unit), WIRE 0.2906019 (six-unit, shared flip, N = 0).

| case | φ({S,P1,P2}) |
|---|---:|
| REF, five units | 1.2363795 |
| ISO, plus an unconnected always-off unit | 1.2363795 |
| GATE, always-off Z through P' = S AND (L OR Z) | 1.2363795 |
| WIRE, shared flip system, N = 0 | 0.2906019 |
| WIRE with coin 0.1, 0.3, 0.5 (N = 0) | 0.2906019 (identical to 1e-9) |
| WIRE with coin 0.5, N = 1 | 0.0000000 |

"Or", subgroup {S, P1, P2, P3}, L = 0 state: five-unit 0.0269806, six-unit 0.0269806 (equal to 1e-9).

- H1 supported: ISO equals REF.
- **H2 refuted:** GATE equals REF, not below it.
- H3 supported: WIRE does not depend on the coin level.
- H4 supported (amended form): WIRE with N = 1 is 0, vs 0.2906019 with N = 0.
- **H5 refuted:** "or" at L = 0 is unchanged by the extra unit.
- **H6 refuted:** the predicted order REF = ISO > GATE > WIRE fails because GATE = REF.

**What it means.** The explanation "an always-off unit is treated as unconstrained in the past" is not confirmed. A silent unit by
itself changes nothing (H1), and wiring a silent unit through an OR gate changes nothing either (H2, refuted). The drop appears
in the shared-flip system, where the parties read L XOR N, and does not depend on how often N is on (H3).

**Post hoc (not pre-registered, run after the six outcomes were seen).** Same subgroup. State L = 0: REF, WIRE, GATE all 0. State
10001 (S on, L on): REF 0.0103066, WIRE 0.0058249. States 11111 and 01111: REF = WIRE = 0.0057824. So WIRE differs from REF in
some states and not others. One thing we noticed but did not test: at L = 1 an OR gate cannot depend on Z, while the XOR always
depends on N, which is a possible reason GATE does not move; we have not shown it. The "or" comparison was at L = 0 because the
L = 1 state is unreachable in the five-unit "or" system.

**Consequence for `shared_flip`.** The five-unit and six-unit systems are different systems for PyPhi, and the cause of the difference is
not resolved here. Comparisons in that study to the five-unit baseline (including H4) should not be relied on.

Limits: one quota pair, one r, one subgroup, one gate form.
