# disagreeing_voter_states — hypotheses (fixed before any code of this study)

Date: 13 Dec 2026. Follows #1495 (onset_other_states), whose backlog item 1 was: states whose voters disagree (for example hub 0, voters 1 0 0). #1495 used only states whose
voters all hold one value, because a voter' always equals S. This study asks (1) whether a state with disagreeing voters has no possible cause or only an improbable one under
input noise η > 0, (2) what IIT 4.0 and PyPhi then return: specified states, ii, the sign of Φ, an onset if any, and the cut.

**Not covered here (other studies):** the dummy-table minimum over cuts at the four standard states (parallel dummy-voter study) and state 0…0 at high noise (high-noise study).
Only states with disagreeing voters are used.

**What was looked at before writing this file.** The code and findings of #1480, #1490 and #1495 (`closed.py`, `cuts.py`, `study.py`), and the pinned PyPhi source (read, not run):
`validate.state_reachable` and its call in `Subsystem.__init__`; `Subsystem._cause_repertoire` and `distribution.normalize`; `Subsystem.intrinsic_information` and
`metrics.distribution.generalized_intrinsic_difference`; `new_big_phi.sia`, `_has_no_cause_or_effect` and `NullSystemIrreducibilityAnalysis`; and one config lookup
(`SHORTCIRCUIT_SIA = True`, `VALIDATE_SUBSYSTEM_STATES = True`, `REPERTOIRE_DISTANCE_INFORMATION = GENERALIZED_INTRINSIC_DIFFERENCE`). No run of any study code, no scouting run, and no PyPhi call on a
disagreeing state has been made. Everything below was derived by hand from those definitions.

## Setting

As in #1495: node 0 = S, nodes 1…n = voters (N = n + 1); S' = [rule on the voters as read through independent flips of probability η]; voter_j' = S. P(x; η) = P(S' = 1 | voters x), f = share of 1s in
the rule's table t, G(p) = p·[log2(p/f) + 1] − (1−p)·[log2((1−p)/(1−f)) + 1]. A state is (s0, x), x ∈ {0,1}^n. A state is **disagreeing** if x is not all 0 and not all 1.
Rules: the 8 of #1480 with n ≤ 4: 1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2, (3,2,1,1) q2, (3,2,1,1) q3. For all, t is monotone, t(0^n) = 0, f > 1/2.

## Derivation

**(1) No possible cause — exactly, not improbably.** The noise acts on how S reads the voters. A voter' copies S with no noise: P(voter_j' = 1 | previous state c) is exactly c0, so exactly 0 or 1 for every η.
p(s | c) = P_{s0}(y_c)·Π_j [c0 = x_j]. If x contains both a 0 and a 1, no value of c0 satisfies every factor, so **p(s | c) = 0 exactly for all 2^N previous states c and every η in (0, 0.5)**. It is not small; it is zero.
A state is reachable iff its voters agree (4 reachable states of 2^N).

**(2) What PyPhi does with such a state.**
- `Subsystem(net, s)` with `VALIDATE_SUBSYSTEM_STATES = True` calls `validate.state_reachable`, which raises `StateUnreachableError` unless some TPM row r has |r − s| < 1 at every node. The voters' TPM entries are exactly 0/1,
  so a disagreeing state fails the test. **Prediction: construction raises `StateUnreachableError`.**
- With validation switched off (`config.override(VALIDATE_SUBSYSTEM_STATES=False)`), the cause repertoire of the whole system is the product of the nodes' columns, all zero, and `normalize` returns an all-zero array when the sum is 0 (no NaN).
  The unconstrained cause repertoire is 2^−N everywhere. The generalized intrinsic difference is selectivity × pointwise-MI; the selectivity is 0 everywhere and the pointwise-MI vector is finite (`nan_to_num`), so
  **the cause ii is exactly 0** (no prediction is made for which cause state PyPhi names; the argmax of zeros is a tie).
- The default `sia` (`SHORTCIRCUIT_SIA = True`) returns a null analysis when either direction's ii ≤ 0: **a `NullSystemIrreducibilityAnalysis` with Φ = 0, no partition, and reasons exactly [NO_CAUSE]** (the effect ii is > 0).
  So by default Φ is 0 at every η: **no sign change and no onset in Φ, and no cut.**
- With `SHORTCIRCUIT_SIA = False` the cuts are evaluated. Each cut's cause φ_c is 0 (zero selectivity, or 0/0 → 0). The effect side is the one of #1495 with x mixed: specified effect state (a*, s0^n), a* = 1 iff G(P(x; η)) > 0,
  ii_e = P_a·[log2(P_a / f_a) + 1] with P_1 = P, P_0 = 1 − P, f_1 = f, f_0 = 1 − f, and φ_e(cut) = P_a·log2(P_a / P_a,cut). So **φ(cut) = min(0, φ_e(cut))**, and **Φ ≤ 0**, with
  **Φ < 0 iff some cut has φ_e < 0**; otherwise Φ = 0. For the cuts that sever only the voter → S inputs of a set M of voters (S → voter kept), φ_e(M) = P_a·log2(P_a / g_e(M)), g_e(M) = mean over x_M ∈ {0,1}^M of
  P_a(x_M, x elsewhere); so (closed form) **Φ < 0 iff g_e(M) > P_a(x) for some non-empty M** (cuts that sever an S → voter connection only add positive φ_e). Normalized values: φ/(|M|·n) for out(M) (each voter of M its own part,
  cut outward), φ/(|M|·(N − |M|)) for group(M) (M as one part cut outward); φ = min(0, φ_e(M)). **Predicted weakest cut(s):** where Φ < 0, the cut(s) of these two families with the smallest normalized value (ties within 1e-12);
  predicted Φ = the largest φ among the tied. Where no cut has φ_e < 0 the predicted Φ is 0 and PyPhi's cut is any cut with φ_e ≥ −1e-12 (no particular one is predicted).

**(3) Effect-side onset from a disagreeing state.** The effect side depends on x only (as in #1495), now with a mixed x: the specified effect state switches where G(P(x; η)) changes sign. For monotone t, P(x; η) starts at t(x) at η → 0:
if t(x) = 0 it rises from 0 and crosses the root of G (an onset exists); if t(x) = 1 it falls from 1 toward f > the root and never crosses (no onset). So a **formal effect-side onset exists iff t(x) = 0** (a scan decides; the criterion below
checks the scan against this rule).

## Predictions

Test points: the 8 rules, **all** disagreeing states (s0, x) (168 states), each at η = 0.15, 0.25, 0.45 and, where the scan finds an effect-side onset η*(x), at η*(x) − 5e-6 and η*(x) + 5e-6; control states O, A, B, C at η = 0.25
(uniform voters). PyPhi calls: `Subsystem`, `system_intrinsic_information`, `sia`. For the cut checks (H7) the subset: n = 2 and n = 3 rules, all disagreeing states; n = 4 rules, x ∈ {1000, 0001, 1100, 0111} × s0 ∈ {0, 1} (8 states each, 40 states), at the 3 base values of η and at η*(x) ± 5e-6 where it exists.

- **H1 (exactly no cause).** At every test point, computing p(s | c) from PyPhi's own TPM (product over nodes) gives exactly 0.0 for all 2^N previous states c; for the four control states p(s | c) > 0 for some c. The reachable states are exactly the 4 uniform-voter states.
- **H2 (PyPhi refuses).** `pyphi.Subsystem(net, s)` raises `StateUnreachableError` for every disagreeing state at every test point, and does not for the control states.
- **H3 (effect side survives).** With validation off, `system_intrinsic_information(sub, directions=[EFFECT])` gives effect state (a*, s0^n) and ii_e equal to the derived values (within 1e-12) at every test point.
- **H4 (effect-side onset iff t(x) = 0).** (a) The scan of G(P(x; η)) on η = 0.0005 + 0.001k (k = 0…498) has a sign change iff t(x) = 0, for all 168 states' voter patterns. (b) For every state with an onset, PyPhi's effect state at η*(x) − 5e-6 is
  (0, s0^n) and at η*(x) + 5e-6 is (1, s0^n). (c) For states without one, PyPhi's effect state is (1, s0^n) at all base points.
- **H5 (cause side, validation off).** The cause repertoire of the whole system is all zeros and the cause ii is 0 (|ii_c| ≤ 1e-15) at every test point.
- **H6 (default sia is null).** With validation off and the default config, `sia` returns a `NullSystemIrreducibilityAnalysis` with Φ = 0, partition None, reasons exactly [NO_CAUSE], at every test point.
- **H7 (shortcircuit off).** With validation off and `SHORTCIRCUIT_SIA = False`, at every point of the cut subset: (a) PyPhi's Φ ≤ 0 and Φ < 0 exactly where the closed form says (some M with g_e(M) > P_a(x)); (b) where Φ < 0, the predicted tie set of the
  formula equals, as a set of cut matrices, the tied minimizers (within 1e-12) of the full derived list of all system partitions (cuts.py, φ_c = 0, no PyPhi), and the predicted Φ equals the list's within 1e-12; (c) PyPhi's `sia` cut is in the predicted
  set (where Φ < 0) or has φ_e ≥ −1e-12 in the derived list (where Φ = 0), and PyPhi's Φ equals the predicted Φ within 1e-12.

## Controls

- **C1.** The derived float TPM (`cuts.py`) equals `input_tpm` to 1e-15 for the 8 rules at η = 0.25 and 0.45.
- **C2.** At the control states O, A, B, C (η = 0.25) the Subsystem is accepted, and PyPhi's effect state and cause state and both ii equal #1495's closed forms within 1e-12 (this checks the harness).

## Call rules

Each hypothesis is SUPPORTED or REFUTED by its exact criterion; a failed control stops the run. Refuted hypotheses are reported with the numbers. Any change to a criterion after this file is committed is written below as an
Amendment with its reason and committed before the full run is scored.

## Amendment 1 (written after a first `--quick` run that stopped with an exception before any hypothesis was scored; committed before the full run)

The first quick run stopped at `pyphi.Subsystem(net, s)` with validation switched off: it raised `StateUnreachableError` anyway. I had read `validate.state_reachable` but not the second guard: `Subsystem.__init__` also calls
`tpm.backward_tpm`, which raises the same error whenever the state's total probability is 0 (`normalization == 0.0`), whatever `VALIDATE_SUBSYSTEM_STATES` is. So the derivation's claim that, with validation off, the
Subsystem is built and returns a zero cause repertoire was wrong about PyPhi.
**Scoring.**
- **H2b (new, scored):** with `VALIDATE_SUBSYSTEM_STATES = False` the construction still raises `StateUnreachableError` at every test point. The pre-registered derivation predicted it would not raise, so this is **REFUTED if it raises (it does)**.
- **H3, H4b/H4c (PyPhi side), H5, H6, H7 as pre-registered** each need a Subsystem for a disagreeing state; PyPhi cannot build one. They are reported as **REFUTED (PyPhi returns nothing: it raises)**, not as evaluated. H1, H2 and H4a are unchanged.
- **H3p, H4bp, H4cp, H5p, H6p, H7ap, H7bp, H7cp (counterfactual, same criteria):** the same checks under one labelled patch: `pyphi.subsystem._backward_tpm` is replaced by a wrapper that returns an all-zero backward
  TPM of the same shape instead of raising when the state is unreachable (nothing else changes; `VALIDATE_SUBSYSTEM_STATES = False`). That is what the derivation assumed PyPhi's downstream code would see. These test the downstream
  code (cause repertoire, ii, the short-circuit, the cut evaluation) and the effect side; they are **not** PyPhi's behaviour, and are reported as counterfactual. The predictions themselves are those written above, before any patched run.

## Amendment 2 (written after the second `--quick` run, before the full run)

Under the Amendment 1 patch with `SHORTCIRCUIT_SIA = False`, PyPhi's `sia` returned Φ = 0 at all 24 quick-run cut-check points (1of2 and (2,1,1) q2) where the formula predicted Φ < 0 (the formula's tie set equalled the derived list's at 24 of 24).
A one-state debug run (1of2, hub 0, voters 0 1, η = 0.25; not part of the study output) printed PyPhi's φ for every partition: the cause φ is 0 for all of them, and one partition has φ = −0.0868686, which equals the formula's prediction;
`sia` nevertheless returned the first partition, with φ = 0. Reading `sia`: the map over partitions uses `shortcircuit_func=utils.is_falsy`, so it **stops at the first partition (in PyPhi's list order) whose Φ is 0**.
I had read `sia` before writing the hypotheses and did not see that this changes the answer; it is the second place where my pre-registration misjudged PyPhi's code.
**Scoring.** H7ap and H7cp are scored exactly as pre-registered and are expected to be refuted; H7bp is unchanged. Added, post hoc (fitted after seeing the failure, then tested on all points of the full run):
- **H7d:** for the n ≤ 3 rules, PyPhi's φ (`evaluate_partition`, patched run) of **every** partition equals min(0, φ_e) of the derived list within 1e-12 (so the derivation of φ per cut is right; the failure is only in which cut `sia` reports).
- **H7e:** PyPhi's `sia` result (Φ and cut matrix) equals this rule applied to the derived list in PyPhi's list order: scan the partitions in order, keep the one with the smallest (normalized φ, −φ) key, and stop after the first partition with φ = 0.
- **C3 (control, added):** the derived ordered partition list equals PyPhi's `SET_UNI/BI` list as a sequence for N = 3, 4, 5.
The two quick runs showed: 56 points of two rules; H1, H2, H2b, H3p, H4a, H4bp, H4cp, H5p, H6p and H7bp true, H7ap and H7cp false, H7d and H7e true at 24 of 24.
