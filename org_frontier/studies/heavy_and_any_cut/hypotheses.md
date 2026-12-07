# heavy_and_any_cut — hypotheses (fixed before computing)

**Background.** In #1397 the naive weighted ratio law, Φ = min_i A0·log2(2A0/(A0 + A1_i))/N, matched
exact Φ for 8 of 10 weighted all-off hubs but failed for (2,1,1) with quota 3. That rule fires when
the heavy voter and at least one light voter say yes ("heavy AND any light"). There the weakest cut
was the three-part cut {S,P1} / {P2} / {P3}, which separates every light voter, and Φ was about 1.6
times the naive value.

**Question.** Is the failure tied to the "heavy AND any light" structure? Two more rules have it:
(3,1,1,1) with quota 4 and (4,1,1,1,1) with quota 5. A different rule, (2,1,1,1) with quota 4
("heavy AND at least two lights"), does not.

Naive-law values from `naive.py` (a copy of `weighted_ratio_law/formulas.py` from #1397; plain Python), for the record:

| weights | quota | η | naive Φ |
|---|---:|---:|---:|
| (3,1,1,1) | 4 | 0.1 | 0.005282153 |
| (3,1,1,1) | 4 | 0.2 | 0.006290305 |
| (4,1,1,1,1) | 5 | 0.1 | 0.002512781 |
| (4,1,1,1,1) | 5 | 0.2 | 0.002653523 |
| (2,1,1,1) | 4 | 0.1 | 0.000868757 |
| (2,1,1,1) | 4 | 0.2 | 0.002331243 |

**Control.** C1: (2,1,1) quota 3 at η = 0.1 gives Φ = 0.016637715 with cut {S,P1} / {P2} / {P3} (#1397).

## H1 — the failure repeats for "heavy AND any light"

For (3,1,1,1) q4 and (4,1,1,1,1) q5 at both η, exact Φ exceeds the naive value by more than 1e-6.

## H2 — same kind of cut

In those four cases the weakest cut puts S with the heavy voter and every light voter in its own part.

## H3 — the other rule follows the naive law

For (2,1,1,1) q4 at both η, exact Φ equals the naive value within 1e-9, with a single light-voter cut.
