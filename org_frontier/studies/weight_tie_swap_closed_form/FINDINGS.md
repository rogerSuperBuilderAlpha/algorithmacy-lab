# weight_tie_swap_closed_form — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`**
module, which the system-partition code used here does not call), `SYSTEM_PARTITION_TYPE = SET_UNI/BI`.
Hypotheses committed first (`0e1a68d0`, 13 Dec 2026); `study.py` came after. `census.py` is copied
unchanged from #1452. Run: `python -m org_frontier.studies.weight_tie_swap_closed_form.study --jobs 2 --write`
(83 s). Output: `results/run_output.txt`, `results/results.json`.

**Scores: 6 of 7 supported (H1–H6); H7 refuted on a tie at η = 0.45.** C1 and C2 passed.

## The exact equation

Network as in #1422/#1452: S commits 1 iff 2·x1 + x2 + x3 ≥ q, reading each party through an independent
flip with probability η (written e below); the parties copy S. In both fixed states the **cause side
binds** and its specified cause state equals the current state. Φ is the cause selectivity times log2 of the
forward probability over its value under the weakest cut:

| state role | q2 state | q3 state | weakest cut | p (forward) | p̃ (under cut) | selectivity |
|---|---|---|---|---|---|---|
| A (single) | 0000 | 1000 | {S,P1,P2}/{P3} | (1−e)²(1+e) | (1−e)(1−e/2) | p/3 |
| B (joint) | 1000 | 0000 | {S,P1}/{P2}/{P3} | (1−e)(1+e−e²) = 1−2e²+e³ | 1−3e/4 | p/5 |

    Φ_A(e) = (1−e)²(1+e)/3 · log2[ 2(1−e²)/(2−e) ]
    Φ_B(e) = (1−e)(1+e−e²)/5 · log2[ 4(1−e)(1+e−e²)/(4−3e) ]

These are the exact formulas in `study.py` (`terms`). Against PyPhi at 27 values of η in [0.02, 0.4455]
(both quotas, both states, 108 cases) the largest difference over Φ, p, p̃ and selectivity is
**3.331e-16** (machine rounding), and PyPhi's weakest cut is the one in the table in every case.

Setting Φ_A = Φ_B and dividing by (1−e)/ln 2 gives the crossing equation (`g` in `study.py`):

    5(1−e)(1+e) · ln[ 2(1−e²)/(2−e) ] = 3(1+e−e²) · ln[ 4(1−e)(1+e−e²)/(4−3e) ]

This mixes polynomials and logarithms. **We did not find a closed-form solution, and we do not claim one.**
Its root, by bisection of `g` in double precision to bracket width 5.3e-16:

**η\* = 0.227993543278700** (Φ_A = Φ_B = 0.023811349661969 there).

## Checks

- **C1 PASS.** In every census run by the bisections, the reported partition recomputes to the reported φ.
- **C2 PASS.** #1452's fixed-state values at η = 0.10, 0.20, 0.25 come back to 9 decimals.
- **H1 SUPPORTED.** Hand formula = PyPhi to 3.331e-16 (Φ and every term), cut as predicted, 27 η values.
- **H2 SUPPORTED.** φ_cause < φ_effect for both states at every check point in [0.15, 0.30].
- **H3 SUPPORTED.** No closed form found; exact equation and numeric root reported above.
- **H4 SUPPORTED.** η\* lies in #1452's bracket (0.227930, 0.228027].
- **H5 SUPPORTED.** Exact PyPhi bisection over all reachable states, started from #1452's bracket:
  max-Φ state switch in **(0.2279934668, 0.2279935615]** (width 9.47e-08), and the weakest-cut type switches
  in the same bracket. Both contain η\*.
- **H6 SUPPORTED.** q2 and q3 have the same formulas with the two states swapped (Φ equal to 1e-12 at every
  check point) and identical PyPhi brackets; the hand root is the same equation, so the crossings coincide.
- **H7 REFUTED (on the letter of the call rule).** (2,1,1,1) q2, fixed states 00000 and 10000: Φ(00000) is
  far above Φ(10000) at η = 0.05–0.40 (e.g. 0.029298973 vs 0.002331243 at 0.20), so there is no swap, as
  predicted. But at η = 0.45 both are −0.091047020, an exact tie, not "00000 higher" as the rule required.
  0.45 is past the (2,1,1,1) q2 negative-Φ onset found in FS-39 (0.426709–0.426719). The four-party test
  cost 30 s.

## What this means

The (2,1,1) swap at η ≈ 0.228 is two simple curves crossing. Each fixed state has one weakest cut and one
formula: a polynomial weight times a log ratio. The single-cut state has the larger log ratio but a smaller
denominator in its weight (3 versus 5 matching cause states); noise shrinks its advantage until the joint-cut
state overtakes it at η\* = 0.227993543278700. The crossing has no neat closed form, but the equation is
exact and every term in it is confirmed against PyPhi. With four parties the joint-cut state is far
behind, so the same mechanism produces no swap.

## Limits

Only (2,1,1) at q2/q3 and one four-party rule. The formulas were found by matching PyPhi's printed
probabilities and then checked at 27 noise levels; we did not derive the selectivity denominators (3 and 5)
from first principles in the code. The four-party grid is coarse (step 0.05).
