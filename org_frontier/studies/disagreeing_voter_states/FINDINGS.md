# disagreeing_voter_states — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module; the `SET_UNI/BI` partitions and the quantities used do not call it).
Hypotheses committed first (`f853e25a`); two amendments (`7964d115`) committed before the full run (below). Full run: `--jobs 2 --write`; output `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) has no timings.
Test points: the 8 rules with n ≤ 4, **all 168 disagreeing states** (hub 0 or 1, voters not all equal), η = 0.15, 0.25, 0.45 and, where an effect-side onset exists, η*(x) ± 5e-6: 564 points. Cut checks: 232 points (68 states).

**Short answer.** A state whose voters disagree has **no possible cause, exactly (probability 0, not small)**, because the noise acts on how S reads the voters, not on the voters copying S. PyPhi therefore **refuses to build the system**
(`StateUnreachableError`) at all 564 points, with or without its state-validation option, so it returns no states, no ii, no Φ, no onset and no cut. The formal effect side alone does have an onset, exactly when the rule gives 0 for that voter pattern.

## Scores

**As pre-registered: H1, H2, H4a supported. H2b refuted (my derivation said validation-off would build the system; it raises). H3, H4b/H4c (PyPhi side), H5, H6, H7 are refuted as pre-registered because PyPhi returns nothing.**
**Under a labelled counterfactual patch (Amendment 1; not PyPhi's behaviour): H3p, H4bp, H4cp, H5p, H6p, H7bp supported; H7ap and H7cp refuted.** Post hoc (Amendment 2): H7d, H7e supported. Controls C1, C2, C3 passed.

## What was derived

State (s0, x), P(x; η) = P(S' = 1 | voters x), f = share of 1s, G as in #1495.
- **No cause.** A voter' copies S with no noise, so P(voter_j' = 1 | previous state c) is exactly c0 (0 or 1). p(s | c) = P_{s0}(y_c)·Π_j [c0 = x_j]; if x holds both a 0 and a 1, p(s | c) = 0 for all 2^N previous states c and every η. Exactly four of the 2^N states are reachable: those whose voters agree.
- **Effect side (depends on x only).** Specified effect state (a*, s0^n), a* = 1 iff G(P(x; η)) > 0; ii_e = P_a·[log2(P_a / f_a) + 1]. For monotone rules P(x; η) starts at t(x) as η → 0, so an effect-side switch exists iff t(x) = 0.
- **Cut values (counterfactual only).** φ_c = 0 for every cut, so φ(cut) = min(0, φ_e(cut)). With M the voters whose input to S is severed, φ_e(M) = P_a·log2(P_a / g_e(M)), g_e(M) = mean of P_a over x_M ∈ {0,1}^M with the other voters at x.
  Candidates out(M) (normalized φ/(|M|·n)) and group(M) (φ/(|M|(N−|M|))).

## Results

- **H1 SUPPORTED.** At all 564 points p(s | c), computed from PyPhi's own TPM, is exactly 0.0 for all 2^N previous states; and for all 8 rules the reachable states are exactly the 4 uniform-voter states.
- **H2 SUPPORTED.** `pyphi.Subsystem(net, s)` raises `StateUnreachableError` at 564 of 564 points (and accepts the control states O, A, B, C).
- **H2b REFUTED.** I predicted that with `VALIDATE_SUBSYSTEM_STATES = False` the system is built and carries a zero cause repertoire. It is not: `Subsystem.__init__` also calls `backward_tpm`, which raises when the state's total probability is 0.
  PyPhi raises at 564 of 564 points with validation off. (I had read `validate.state_reachable` but not that second guard.)
- **Counterfactual patch.** To test the rest of the derivation I replaced `pyphi.subsystem._backward_tpm` by a wrapper that returns an all-zero backward TPM where PyPhi raises (nothing else changed). Under it:
  - **H3p SUPPORTED:** the effect state and ii_e equal the derived ones at 564 of 564 points.
  - **H4a SUPPORTED:** the scan of G(P(x; η)) on 499 grid points changes sign exactly for the voter patterns with t(x) = 0 (15 of 84 patterns, all 8 rules). **H4bp SUPPORTED:** at the 60 onset probes (15 patterns × 2 hub values × η*(x) ± 5e-6) the effect state is (0, s0^n) below
    and (1, s0^n) above. **H4cp SUPPORTED:** at the 414 points of states without an onset the effect state is (1, s0^n).
  - **H5p SUPPORTED:** the cause repertoire is all zeros and the cause ii is 0 at 564 of 564 points. **H6p SUPPORTED:** the default `sia` is a `NullSystemIrreducibilityAnalysis` with Φ = 0, no partition and reasons exactly [NO_CAUSE] at 564 of 564 points.
  - **H7bp SUPPORTED:** at all 232 cut-check points the formula's tie set equals the derived list's tied set and Φ (the predicted Φ is negative at all 232, between −0.1713 and −0.0017).
  - **H7ap REFUTED, H7cp REFUTED:** with the short-circuit switched off, PyPhi's `sia` returned Φ = 0 at all 232 points (predicted negative), and its cut did not match.
  - **H7d SUPPORTED (post hoc, Amendment 2):** for the n ≤ 3 rules (92 points), PyPhi's φ for every partition equals min(0, φ_e) of the derived list within 1e-12: the per-cut derivation is right. **H7e SUPPORTED (post hoc):** PyPhi's `sia` equals "scan the partitions in PyPhi's list
    order, keep the smallest (normalized φ, −φ), and stop after the first partition with φ = 0" at 232 of 232 points. The failure of H7ap and H7cp is that `sia` stops at the first φ = 0 partition (`shortcircuit_func=utils.is_falsy`), so it never reaches the negative one.
- **C1, C2, C3 PASS.** The derived TPM equals `input_tpm`; the control states O, A, B, C are accepted and match #1495's closed forms; the derived ordered partition list equals PyPhi's for N = 3, 4, 5.

## Disclosures

- Before writing the hypotheses I read (did not run) the PyPhi source named in `hypotheses.md`. I missed two things in it: the second guard in `backward_tpm` (Amendment 1) and that `sia` stops at the first Φ = 0 partition (Amendment 2). H7d and H7e were fitted after seeing the failure and then tested on all points.
- A first quick run raised at `Subsystem` (Amendment 1); a second quick run (56 points, two rules) showed the `sia` result (Amendment 2); a one-state debug run printed PyPhi's per-partition φ for 1of2, hub 0, voters 0 1, η = 0.25. The full run's verdicts on the other rules and states were not seen before.
- The counterfactual results test PyPhi's downstream code and the effect side with the guard removed; they say what the system would return if the state were allowed, not what PyPhi returns.
- Overlap: states with disagreeing voters only (the dummy-table minimum over cuts and the high-noise 0…0 study are separate).

## Caveats

n ≤ 4. The cut checks use 68 of the 168 states (all for n ≤ 3; 8 per n = 4 rule). PyPhi was built with a stub `graphillion`.
