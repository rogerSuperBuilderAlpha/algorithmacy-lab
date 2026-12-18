# weight_tie_swap_closed_form — hypotheses (fixed before study.py exists)

Date: 13 Dec 2026. Follows #1452 (five_party_weight_tie), which bracketed the (2,1,1) q2/q3 state swap and
cut-type switch in (0.227930, 0.228027].

**Disclosure of what was seen before writing this file.** One scouting PyPhi call at η = 0.228 (q2, fixed
states 0000 and 1000) printed the system analysis objects. It showed: Φ(0000) = 0.023811266 with cut
{S,P1,P2}/{P3}, Φ(1000) = 0.023811343 with cut {S,P1}/{P2}/{P3}; for 0000 the cause side is smaller
(φ_c = 0.023811, φ_e = 0.071434), with forward probability 0.731868352, partitioned forward probability
0.683992 and cause selectivity 0.243956117. Nothing else was computed.

## Setup

Network as in #1422/#1452: node S commits f(x) = 1 iff 2·x1 + x2 + x3 ≥ q, reading each party through an
independent flip with probability η; parties P1..P3 copy S. Exact IIT 4.0 PyPhi (pin b78d0e342, stub
graphillion), SET_UNI/BI system partitions. Φ_A(η) is the system Φ of fixed state A.

## Predictions

- **H1 (derivation).** For each fixed state (0000, 1000) and q in {2, 3}, the system Φ equals
  sel · log2(p / p̃), with p the forward probability of the specified state, p̃ the same under the
  weakest cut, and sel the selectivity of the binding side, where p, p̃ and sel are explicit
  polynomials or ratios of polynomials in η that we write down by hand. Supported if the hand formula matches
  PyPhi's φ to within 1e-12 at every check point (at least 20 η values in [0.02, 0.45]) for both states and
  both quotas, and the hand p, p̃, sel match PyPhi's printed values to within 1e-12.
- **H2 (binding side).** Near the crossing the cause side binds (φ_c < φ_e) for both fixed states.
  Supported if true at every check point in [0.15, 0.30].
- **H3 (no elementary closed form).** The crossing equation Φ_0000(η) = Φ_1000(η) mixes polynomials and
  logarithms, so we do not expect to solve it in closed form. Supported if no closed form is found and
  verified; we then report the exact equation and its root to 1e-12 from the hand formula (Brent's method).
- **H4 (root location).** The root η* of the hand equation lies in (0.227930, 0.228027].
- **H5 (verification).** Exact PyPhi bisection of the max-Φ state over all reachable states, run to bracket
  width ≤ 1e-7, contains η*; so does a bisection of the weakest-cut type.
- **H6 (q2 = q3).** The q2 and q3 crossings coincide: |η*(q2) − η*(q3)| ≤ 1e-12 for the hand roots, and
  the PyPhi brackets are identical.
- **H7 (four parties, cheap test).** The same construction does not carry to (2,1,1,1) q2: the fixed
  states 00000 and 10000 do not cross anywhere on the grid η = 0.05, 0.10, …, 0.45 (fixed state 00000 stays
  higher). Supported if no sign change of Φ_10000 − Φ_00000 occurs on that grid.

## Controls

- **C1.** The reported partition recomputes to the reported φ (as in #1452).
- **C2.** #1452's fixed-state Φ values at η = 0.10, 0.20, 0.25 come back to 9 decimals
  (0000: 0.017671800, 0.023836008, 0.023328673; 1000: 0.016637715, 0.023508461, 0.023592709).

## Call rules

Each hypothesis is SUPPORTED or REFUTED by the exact criterion above. A control failure stops the run.
The four-party test is run only if it costs under 5 minutes.
