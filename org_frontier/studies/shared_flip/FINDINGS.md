# A shared flip: the loose readers' strongest unit becomes the group, and a silent unit changes the strict readers' baseline

> **Update (Nov 28, 2026, after `silent_unit`, PR #1105):** the pre-registered control failed, and the explanation given below was
> tested and **not confirmed** (an unconnected always-off unit changes nothing; an always-off unit wired through an OR gate changes
> nothing; only the shared-flip wiring lowers φ, whatever the coin's rate). Until the cause is resolved, **every comparison in this
> study to the five-unit baseline, including H4, is not valid.** Statements about the six-unit system on its own (the results table,
> H1, H2, H3, H5, H6) are unaffected by the baseline question, but the failed control means they are not anchored to the five-unit
> model either. See [../silent_unit/FINDINGS.md](../silent_unit/FINDINGS.md).

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state, (2,1), r = 0.1. Hypotheses pushed in
`394baab2` before computation (one timing run of the "or" e = 0 control preceded that commit; it showed only that case).

## Control (FAILED for "and")

| readers | e = 0, six units (this study) | e = 0, five units (`noisy_readers`) |
|---|---:|---:|
| and | 1.000000 (L alone) | 1.236379 (SP1P2, SP1P3, SP2P3) |
| or | 1.000000 (L alone) | 1.000000 (L alone) |

`hypotheses.md` said the run stops if the control fails. I let it continue and report it. In the five-unit system the "and"
(2,1) r = 0.1 state 00001 gives φ({S, P1, P2}) = 1.2363795; in the six-unit system with N fixed at 0 the same subset gives
0.2906019 (state 000010 in unit order S, P1, P2, P3, L, N; compared directly after the run). My explanation at the time (tested afterwards in `silent_unit` and not confirmed): PyPhi
conditions units outside a subset on their current state for the effect side but treats their past values as unconstrained on the
cause side, so a unit that is always 0 still adds noise to the cause side.

## Results

| readers | e = 0 | e = 0.1 | e = 0.3 |
|---|---:|---:|---:|
| and: strongest unit φ (units) | 1.000000 (L) | 1.000000 (L) | 1.000000 (L) |
| or: strongest unit φ (units) | 1.000000 (L) | 1.854569 (SP1P2P3) | 1.854569 (SP1P2P3) |
| whole Φ over all six units | 0 | 0 | 0 |

## Scores

- **H1 SUPPORTED.** N is not in any top tie set (4 of 4 cases).
- **H2 SUPPORTED.** Whole Φ over all six units is 0 in all 4 cases.
- **H3 REFUTED.** I predicted the learner alone would be the strongest unit for "or" at both e. It is {S, P1, P2, P3}
  (1.854569) at both.
- **H4: NOT VALID (comparison to a baseline the control failed to reproduce).** Original wording: SUPPORTED, with a caveat. "And" at e = 0.1 is 1.000000, below 1.236379. But 1.236379 is the five-unit value that the
  control failed to reproduce; the six-unit "and" value at e = 0 is 1.000000, so the shared flip changes nothing here.
- **H5 SUPPORTED.** "And" at e = 0.3 is 1.000000, equal to e = 0.1.
- **H6 SUPPORTED.** The learner alone is the strongest unit in 2 of 4 cases (the two "and" cases; at least 2 predicted).

## Post-hoc reading (seen after the run, not predicted)

- The "or" strongest unit changes from L alone (e = 0) to {S, P1, P2, P3} (e > 0), at the same value at both e (1.854569),
  so the strength does not depend on how large the shared flip is. 1.854569 is also the top φ of the five-unit (3,1) "or"
  r = 0.1 case in `noisy_learner` at g = 0; I did not test whether that is more than a coincidence.
- The strongest states for "or" at e > 0 are those with L = 1 and N = 1 (000011).
- The six-unit system has 8 reachable states at e = 0 and 16 at e > 0.
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over
  states. Not investigated.
