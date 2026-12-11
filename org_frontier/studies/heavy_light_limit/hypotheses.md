# heavy_light_limit — hypotheses (fixed before computing)

**Question.** In `heavy_light_pair_errors` (#1377), the (1, 2, 1) hub at quota 2 had whole Φ of
0.011722 at ρ = 0.5 and 0.023508 at ρ = 0.75 (η = 0.2). At ρ = 0.75 the MIP was a 3-part cut. At
ρ = 1, where light P1 and heavy P2 are always misheard together, Φ was exactly 0. We want to know:

- where the MIP switches;
- whether Φ goes to 0 smoothly or drops at ρ = 1;
- why it is 0 there.

**Setup.** As in #1377: weights (1, 2, 1), quota 2, P1–P2 mixture shock, and the TPM copied
verbatim from #1370. Max-φ_s state, every partition scored, near-ties within 1e-12.

**Cases (fixed).**

- Grid A: η = 0.2, ρ ∈ {0.50, 0.55, …, 0.95, 0.99, 0.999, 1.0} (14 points).
- Grid B: ρ = 1 at η ∈ {0.05, 0.1, 0.2, 0.3}.
- For every grid B case we also run `new_big_phi.maximal_complex` at the max-φ state of the whole
  system. If every state has Φ = 0, we use state 0000.

**Control.** C1: ρ = 0.5, 0.75 and 1 at η = 0.2 reproduce #1377 (0.011722, 0.023508, 0.000000,
±5e-7).

## H1 — zero at full sharing

At every grid B noise level, whole Φ at ρ = 1 is 0 (|Φ| ≤ 1e-9).

## H2 — smooth approach

At η = 0.2, Φ(ρ = 0.999) < 0.001.

## H3 — one switch

On grid A there is a single ρ* in (0.50, 0.75] such that the MIP is the single cut {P3} | rest
below ρ* and the 3-part cut {P1}, {S P2}, {P3} from ρ* up to and including ρ = 0.999.

## H4 — P1 drops out of the core

At every grid B noise level, the maximal complex does not contain P1.

## Prediction

H1–H4 hold.
