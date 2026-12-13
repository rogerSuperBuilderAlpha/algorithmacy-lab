# onset_closed_form (FS-40) — hypotheses

Committed before any script for this study exists and before any root of the equation below has been computed.
The derivation used only the model definition and one published #1460 example (1of4, η = 0.33, state 00000: specified effect
state 10000, p_uncut 0.798489, p_cut 0.937500, selectivity 0.798489, Φ = effect φ = −0.184887).

## Question

Backlog item 1 of `input_noise_onset_five_party` (#1472): predict the first-negative η of an input-noise hub (state 0…0,
effect side, S-alone cut) from its weights and quota alone, and test it on every bisected onset in #1460 and #1472.

## Derivation (to be checked term by term against PyPhi)

Hub with n voters, truth table t(x) over observed votes x ∈ {0,1}ⁿ, input noise η (each vote misread independently), every
voter copies S. Current state 0…0 (S = 0, all voters 0).

- **Forward effect repertoire of the whole system.** Voters' next states copy S = 0 with probability 1. S' = 1 with probability
  p1(η) = Σ_x t(x) · η^|x| · (1 − η)^(n − |x|) (actual votes all 0, x observed). Only two next states have positive probability:
  (1,0,…,0) with p1 and (0,0,…,0) with 1 − p1.
- **Unconstrained effect repertoire** (each node's effect averaged over a uniform current state): S' = 1 with probability
  f = Σ_x t(x) / 2ⁿ (the fraction of 1s in the table; input noise is symmetric, so it drops out); each voter 1/2.
- **Intrinsic effect information** of a candidate next state s' = (a, 0, …, 0):
  ii(a) = p(a) · [log2(p(a) / u(a)) + n], with p(1) = p1, p(0) = 1 − p1, u(1) = f, u(0) = 1 − f (the + n is the voters' log2(1 / (1/2)) each).
  PyPhi's specified effect state is the argmax: 0…0 while ii(0) > ii(1), and 10…0 once ii(1) > ii(0).
- **S-alone cut.** It cuts the voters → S edges only (S → voters stays), so the partitioned probability of the specified state is the
  table's unconstrained value: p_cut = f for state 10…0, 1 − f for state 0…0; selectivity = p_uncut = p(a). Effect φ for this cut:
  φ_e = p(a) · log2(p(a) / u(a)). With state 0…0 specified it is positive (1 − p1 > 1 − f when p1 < f); with 10…0 specified it is
  **negative whenever p1 < f**.
- **Onset equation.** The first negative is the switch of the specified effect state:
  **η* solves  p1 · [log2(p1 / f) + n] = (1 − p1) · [log2((1 − p1) / (1 − f)) + n]**, with p1 = p1(η*).
  It is transcendental in η (p1 is a polynomial in η inside a log), so we expect no closed form in elementary functions; we give the exact
  equation and solve it numerically (bisection to 1e-12). Just above η*, Φ = p1 · log2(p1 / f) (if p1 < f).
- **Self-dual tables** (t(x) = 1 − t(complement x)) have f = 1/2 and p1 < 1/2 for η < 1/2, so ii(0) > ii(1) always: no onset below 0.5.

## Tables

The 12 low-quota tables whose 0…0 onset was bisected (width ≤ 1e-5): from #1460 1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2,
(3,2,1,1) q2, (3,2,1,1) q3; from #1472 1of5, 2of5, (2,1,1,1,1) q2, (2,1,1,1,1) q3. (Their dual high-quota tables have the same intervals at
the bit-flipped states.) Self-dual: 2of3, (2,1,1,1) q3, 3of5, (3,1,1,1,1) q4, (2,2,1,1,1) q4.

## Hypotheses and predicted verdicts

- **H1 (main).** For all 12 tables, the root η* of the onset equation lies inside the published bracket (lo, hi]. *Predicted: SUPPORTED.*
- **H2 (terms).** For 1of4, (2,1,1,1) q2 and 2of5 at η = 0.25, 0.35, 0.45 (state 0…0) PyPhi's specified effect state equals the argmax of ii;
  wherever PyPhi's Φ < 0, its effect side has p_uncut = p1, p_cut = f, selectivity = p1 and Φ = p1 · log2(p1 / f) (all within 1e-9).
  *Predicted: SUPPORTED.*
- **H3.** The formula's value p1(hi) · log2(p1(hi) / f) at each bracket's upper end equals the published Φ there (6 decimals, within 1e-6), for all 12.
  *Predicted: SUPPORTED.*
- **H4.** The onset equation has no root in (0, 0.5) for the 5 self-dual tables. *Predicted: SUPPORTED.*
- **H5 (new rules).** For two rules never bisected, (3,1,1,1,1) q2 and (2,2,1,1,1) q2, the predicted η* (written to `predictions.md` and committed
  before any PyPhi run on them) lies inside a fresh exact PyPhi bisection bracket (width ≤ 1e-5, state 0…0). *Predicted: SUPPORTED.*

PyPhi `1.2.1.dev1470+gb78d0e342`, pinned venv with stub graphillion (disclosed), at most 2 workers, every PyPhi evaluation cached to disk.


## Amendment 1 (committed after the first full run, before any PyPhi run of the corrected prediction below)

**The pre-registered equation failed.** The first full run (`--compute`, output kept as `results/run_output_attempt1.txt`) scored
H1 REFUTED (all 12 roots fell 0.03–0.10 below their brackets), H2 REFUTED (1of4 at η = 0.25: PyPhi specified 00000, the equation said 10000;
the other 8 term checks matched), H3 SUPPORTED (all 12: Φ at the bracket's upper end = p1 · log2(p1 / f)), H4 SUPPORTED, H5 REFUTED (the 0.01-grid
points around the wrong predictions, w31111q2 at 0.32/0.33 and w22111q2 at 0.29/0.30, were all positive, so no bisection ran). Those verdicts stand.

**Diagnosis (exploratory, after seeing the data).** Solving each bracket end for the constant c in p1 · [log2(p1/f) + c] = (1 − p1) · [log2((1−p1)/(1−f)) + c]
gives c between 0.99953 and 1.00033 in all 24 bracket ends, for n = 2…5. So the constant is 1, not n. Reason: the unconstrained effect repertoire is
the *joint* next-state distribution averaged over a uniform current state, and all voters copy S, so their next states are perfectly correlated:
the probability that every voter is 0 next is 1/2, not 2⁻ⁿ. That contributes log2(1/(1/2)) = 1 bit whatever n is.

**Corrected onset equation:**  **p1 · [log2(p1 / f) + 1] = (1 − p1) · [log2((1 − p1) / (1 − f)) + 1]**, p1 = p1(η*).

Because it was found from the 12 brackets, its fit there (A1) is a consistency check, not a test. The test is new:

- **A1 (check).** Corrected roots fall inside all 12 brackets.
- **A2 (check).** The corrected argmax matches PyPhi's specified effect state in all 10 term checks (9 + the quick check).
- **A3 (test, pre-registered here).** New rules: predicted η* = **0.398633733** for (3,1,1,1,1) q2 and **0.376718620**
  for (2,2,1,1,1) q2. A fresh exact PyPhi bisection (width ≤ 1e-5, state 0…0, started from the 0.01-grid points either side of the prediction) must
  contain each. Already known before this commit: both rules have Φ > 0 at the four grid points of the first run (0.29, 0.30, 0.32, 0.33).
