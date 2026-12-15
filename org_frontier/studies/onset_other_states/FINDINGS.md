# onset_other_states — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module; the `SET_UNI/BI` partitions and the
quantities used do not call it), `SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed first (`63f1c8b9`); one amendment (`032294b6`) committed
before the full run (below). Full run: `--jobs 2 --write`; output `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings.
Test points: 13 rules (n = 2 to 5) × states A = (1, 1^n), B = (1, 0^n), C = (0, 1^n) × 5 values of η (η*(O) − 5e-6, η*(O) + 5e-6, 0.15, 0.25, 0.45)
= 195 points for the specified states and ii; the 8 rules with n ≤ 4 (120 points) also with PyPhi's full `sia`. State O (#1480's) is the control (26 points).

**Scores: H1, H2, H3a, H3b, H4, H5, H8 supported; H6 and H7 as pre-registered refuted. The corrected cut family of Amendment 1 (H6a, H7a, post hoc, not
pre-registered) holds at 120 of 120 points. Controls C1 and C2 passed.**

## What was derived

State (s0, v^n): hub s0, every voter v. A voter' always copies S, so a state whose voters disagree has no possible cause; only these four state families were used.
P(x) = P(S' = 1 | voters x), f = share of 1s in the rule's table, G(p) = p·[log2(p/f) + 1] − (1−p)·[log2((1−p)/(1−f)) + 1].

- **Effect side depends on the voters' value v only.** The only effect states with positive probability are (a, s0^n); their unconstrained probabilities are f/2 and (1−f)/2
  whatever s0 is. The specified effect state is (a*, s0^n) with a* = 1 iff G(P(v^n; η)) > 0, ii_e = P_a·[log2(P_a / f_a) + 1].
- **Cause side depends on the hub's value s0 only.** The specified cause state is (v, y*), y* = 1^n if s0 = 1 and 0^n if s0 = 0, with probability p_c = P(1^n) or 1 − P(0^n),
  Z = 2^n·f (s0 = 1) or 2^n·(1−f) (s0 = 0), ii_c = (p_c / Z)·log2(p_c / (Z / 2^N)).
- **No onset from A or C.** P(1^n; η) ≥ f > the root of G, so the effect state of A is (1, 1^n) and of C is (1, 0^n) at every η in (0, 0.5). **B has #1480's onset**
  (its effect side is the same function as O's).
- **Weakest cut.** For the voters M whose input to S is severed (S → voter kept): φ_e(M) = p_e·log2(p_e / g_e(M)), φ_c(M) = (p_c/Z)·log2(p_c / g_c(M)), φ(M) = min(φ_c, φ_e), where
  g_e and g_c are the means of P_{a*} (resp. P_{s0}) over the two values of each voter in M, the other voters at v (resp. y*). Normalized values: out(M) (each voter of M its own part, cut
  outward, |M|·n severed): φ/(|M|·n); the second cut as pre-registered, s(M) (|M| severed): φ/|M|. As amended, group(M) (M as one part cut outward, |M|(N−|M|) severed): φ/(|M|(N−|M|)).

## Results

- **C1 PASS, C2 PASS.** The derived TPM equals `input_tpm` for all 13 rules. At state O the derived η*, effect and cause states and ii equal PyPhi's at 26 points (η*(O) ± 5e-6, 13 rules) and
  equal #1480's published η* within 1e-9.
- **H1 SUPPORTED.** At all 195 points PyPhi's specified cause and effect states equal the derived ones. C: cause 1 0^n, effect 1 0^n at every η. A: 1 1^n and 1 1^n. B: cause 0 1^n; effect 0 1^n below
  the onset and 1 1^n above it.
- **H2 SUPPORTED.** PyPhi's cause ii and effect ii equal the derived values within 1e-12 at all 195 points.
- **H3a SUPPORTED.** G(P(1^n; η)) > 0 on 499 grid points (η = 0.0005 + 0.001k) for all 13 rules; the A and C effect state never switches. **H3b SUPPORTED.** For B, PyPhi's effect state is 0 1^n at
  η*(O) − 5e-6 and 1 1^n at η*(O) + 5e-6 for all 13 rules, and the derived η*(B) = η*(O) (within 1e-12) = #1480's published value (within 1e-9).
- **H4 SUPPORTED.** PyPhi's Φ is positive at all 80 A and C points (no sign change at η*(O)); for B it is positive below the onset and negative above it, at all 40 B points.
- **H5 SUPPORTED.** At the 14 B points above the onset (n ≤ 4) PyPhi's cut is the voter → S-only cut of all voters and Φ = p1·log2(p1/f), p1 = P(0^n; η), within 1e-12: the same cut and value as state O.
- **H8 SUPPORTED.** At all 40 A points φ_c(M) ≤ φ_e(M) for every M: state A is cause-bound.
- **H6 REFUTED, H7 REFUTED (as pre-registered).** With the pre-registered family out(M) and s(M), the predicted tie set equals the derived list's tied set at 106 of 120 points, and PyPhi's cut and Φ match the prediction at
  106 of 120. All 14 misses are the B points above the onset, where φ is negative and the formula chose s(M) for a proper subset M. That cut does not exist in PyPhi's list (it severs M → the other voters as well).
  For example 1of2 at η = 0.45: PyPhi Φ = −0.073026, formula −0.038912.
- **H6a SUPPORTED, H7a SUPPORTED (post hoc, Amendment 1).** With out(M) and group(M): the predicted tie set equals the derived list's tied set at 120 of 120 points, and PyPhi's cut is in it with PyPhi's Φ equal to the prediction
  within 1e-12 at 120 of 120. This was fitted after seeing the failure, then checked on points (5 more rules, 0.15 and 0.45) that the quick run had not shown.

## What the cuts look like (from the run output)

- **A and C:** Φ > 0 for all η, weakest cut(s) out(M) (every voter of M its own part, cut outward); at η = 0.25 the OR-rule tied cuts are the singletons, and for weighted rules the weakest cuts are the orbit of
  equal-weight voters or a group (w211q2: M = the two weight-1 voters, a single cut). Examples at η = 0.25: 1of2 A Φ = 0.031105 (M = {1} or {2}), 1of2 C Φ = 0.093315, w211q2 A Φ = 0.023593 (M = {2, 3}).
- **B below the onset:** the cut and Φ equal state A's at the same η: |Φ_B − Φ_A| = 0 at all 26 points (post hoc: B and A have the same cause state and the same cause side, and both are cause-bound there).
- **B above the onset:** one weakest cut, the group of all voters cut outward (voter → S only, n severed), Φ = p1·log2(p1/f), as in state O; ties appear in the formula's family only through the group cut.
- C's Φ exceeds A's at 36 of the 40 (rule, η) pairs (post hoc count; not a hypothesis).

## Process notes

A first `--quick` run stopped at control C2: my `eta_star` bisected in the wrong direction (code bug, fixed), so the probes were not at η* ± 5e-6. It also showed that the pre-registered cut family was wrong (Amendment 1).
A second quick run on 3 rules was seen before the full run. The first full run crashed on a `log2(0)` in G at tiny η (no result seen); G now treats a zero term as 0.

## Caveats

Up to four voters for the full cut checks, five for the specified states. States with equal voters only. 1/(severed count) is a definition, not proved. PyPhi was built with a stub `graphillion`.
H6a and H7a are corrections made after a failure, not predictions.
