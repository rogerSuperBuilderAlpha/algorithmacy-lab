# weight_tie_selectivity_derivation — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module),
`SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed first (`5113c403`, 13 Dec 2026); `derive.py` and
`study.py` came after. Full run: `--jobs 2 --write`, 32 s. Output: `results/run_output.txt`, `results/results.json`.

**Scores: 5 of 6 supported (H1, H3, H4, H5, H6). H2 refuted, at one point only (η = 0.46, past the q2
negative-Φ onset).** C1 and C2 passed.

## What was derived, and from what

`derive.py` makes no PyPhi call and fits nothing. It builds the TPM from the rule (S' = f(observed x), each
party read through an independent flip with probability e; parties copy S), holds every probability as an
exact polynomial in e with rational coefficients, and applies the IIT 4.0 definitions listed in its
docstring: forward probability, cause selectivity p(s|c)/Σ_c' p(s|c') under a uniform prior, effect
selectivity p(e|s), the specified cause/effect state as the argmax of intrinsic information, and the
cut-unconstrained probability (each cut connection's input averaged over its two values). PyPhi supplies
only the list of system partitions with their normalization factors (used to pick the weakest cut; the
normalization itself is not re-derived) and the values it is checked against.

**Where the selectivity factors come from.** The current parties all equal the previous S, so only cause
states with that S value have non-zero forward probability, and summing over their party values gives
Σ_x P(S' = s_S | x) = Σ_y [f(y) = s_S] · Σ_x P(y | x) = the number of observed patterns y whose commit
equals s_S (each Σ_x P(y | x) = 1). The code finds this sum is a constant polynomial equal to that count:
3 (S = 0) and 5 (S = 1) for (2,1,1) q2, 5 and 3 for q3, and 4 and 12 for (2,1,1,1) q2.

## (2,1,1): the #1473 formulas, now derived (e = η)

Printed by the code at η = 0.228 (cause side binds in all four cases):

| case | weakest cut | c* (S,P1,P2,P3) | selectivity | p | p_cut |
|---|---|---|---|---|---|
| q2 0000 | {S,P1,P2}/{P3} | 0000 | p/3 | 1 − e − e² + e³ | 1 − 3e/2 + e²/2 |
| q3 1000 | {S,P1,P2}/{P3} | 0111 | p/3 | 1 − e − e² + e³ | 1 − 3e/2 + e²/2 |
| q2 1000 | {S,P1}/{P2}/{P3} | 0111 | p/5 | 1 − 2e² + e³ | 1 − 3e/4 |
| q3 0000 | {S,P1}/{P2}/{P3} | 0000 | p/5 | 1 − 2e² + e³ | 1 − 3e/4 |

So Φ = (p / k) · log2(p / p_cut) with k = 3 or 5. The expanded polynomials are equal, coefficient by
coefficient, to #1473's Φ_A = (1−e)²(1+e)/3 · log2[2(1−e²)/(2−e)] and
Φ_B = (1−e)(1+e−e²)/5 · log2[4(1−e)(1+e−e²)/(4−3e)].

- **C1 PASS.** PyPhi at η = 0.10, q2: 0000 → 0.017671800, 1000 → 0.016637715.
- **C2 PASS.** The derived TPM equals the probe's `input_tpm` to 1e-15 at η = 0.1, 0.228, 0.45, for all three rules.
- **H1 SUPPORTED.** The selectivity denominators are constant polynomials equal to the commit counts (all 52 cases).
- **H2 REFUTED (as scored).** At 12 of the 13 check η (0.02 … 0.42 and 0.228) the derived p and p_cut are
  exactly #1473's polynomials. At η = 0.46, q2, both states bind on the **effect** side at the cut
  {S}/{P1,P2,P3} (PyPhi Φ = −0.070141792 for both), so the cause-side formulas no longer apply. 0.46 is just
  past the (2,1,1) q2 negative-Φ onset (0.459922–0.459932, #1472). The pre-registered criterion covered every
  check η, so H2 is refuted; #1473's formulas hold below the onset and fail past it.
- **H3 SUPPORTED.** Across 52 cases × 150 partitions, derived φ_cause and φ_effect equal PyPhi's
  evaluate_partition values to 8.882e-16; derived Φ equals PyPhi's to 9.714e-17; the specified cause and
  effect states and the weakest cut match PyPhi in every case.

## (2,1,1,1) q2: states 00000 and 10000

Derived and PyPhi agree in all 18 cases (η = 0.05 … 0.45) within 1e-12. For η = 0.05–0.40 both states bind
on the cause side at the single light-party cut {P2}/{S,P1,P3,P4}:

| state | c* | selectivity | p | p_cut |
|---|---|---|---|---|
| 00000 | 00000 | p/4 | 1 − e − 3e² + 5e³ − 2e⁴ | 1 − 2e + e² |
| 10000 | 01111 | p/12 | 1 − 3e³ + 2e⁴ | 1 − e² |

    Φ(00000) = (1 − e − 3e² + 5e³ − 2e⁴)/4 · log2[(1 − e − 3e² + 5e³ − 2e⁴)/(1 − 2e + e²)]
    Φ(10000) = (1 − 3e³ + 2e⁴)/12 · log2[(1 − 3e³ + 2e⁴)/(1 − e²)]

By hand, 1 − e − 3e² + 5e³ − 2e⁴ = (1−e)³(1+2e), so the first log ratio is (1−e)(1+2e).

**Why there is no swap.** Two things differ from (2,1,1). (1) The 10000 state's selectivity factor is 1/12
instead of 1/5 (12 of 16 observed patterns commit to 1), against 1/4 for 00000. (2) Its weakest cut is now a
single light party, which removes only a second-order term: its log ratio (1−3e³+2e⁴)/(1−e²) is
1 + e² + O(e³), while 00000's (1−e)(1+2e) = 1 + e − 2e². So for small noise Φ(10000) grows like e²/12 and
Φ(00000) like e/4 (both divided by ln 2). **H5 SUPPORTED:** from the derived quantities (full minimum over all
partitions) on a 0.001 grid over [0.05, 0.40], Φ(00000) − Φ(10000) > 0 at all 351 points; the smallest gap
is 0.008457750, at η = 0.40. Both states use the cut {P2}/{S,P1,P3,P4} at every grid point. This is a dense
check of exact formulas, not a proof of positivity on the whole interval.

**Why they tie at η = 0.45. H6 SUPPORTED.** Both states bind on the **effect** side at the cut
{S}/{P1,P2,P3,P4}, with the same effect expression: p = e + 3e² − 5e³ + 2e⁴ (the chance that S' = 1 when all
four parties are 0) and p_cut = 3/4, so φ_effect = p · log2(p / (3/4)), negative whenever p < 3/4. S' depends
only on the parties' current values, which are 0000 in both states, and the parties' next values copy S
exactly in both, so this term cannot tell the two states apart. Its value is −0.091047020 for both (PyPhi and derived).
- **H4 SUPPORTED.** Derived = PyPhi within 1e-12 at all 18 four-party cases; selectivity denominators 4 and 12.

## Limits

The weakest cut is chosen with PyPhi's normalization factors, not re-derived ones. The no-swap result is a
dense-grid check of exact formulas, not an interval proof. The factorization and the small-e expansions are
by hand; the code checks the expanded polynomials shown in the tables.
