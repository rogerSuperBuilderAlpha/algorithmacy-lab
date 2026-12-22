# Findings: Explicit Human Protocols, Constitutional Rules and Peer Norms vs Algorithmic Mediation (W, S, C)

Wave 151. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 90 systems (3 regimes x 5 S gates x r in {0, 0.1, 0.25, 0.5, 0.75, 1.0}). Max stationary residual 1.7e-15. No exceptions, warnings or non-finite values. At r = 0 all three regimes are identical (pure algorithmic mediation), as designed.

Protocol rules (S' <- gate(W, C); MAJ = MAJ(W, S, C)):
- CONSENSUS_VETO_PROTOCOL: W', C' <- (1-r) S + r (W and C)
- TURN_TAKING_ALTERNATION: W' <- (1-r) S + r C; C' <- (1-r) S + r (1 - W)
- MAJORITY_CHARTER_RULE: W', C' <- (1-r) S + r MAJ(W, S, C)

Supplement: results/wc_complex_phi.json records phi of the human-only complex {W, C} as reported by Substrate.complexes for each state, and E_pi[phi_WC]. Its WC-complex mass matches summary.json for all 90 systems.

# Wave 151 means over 5 S gates

| regime | r | aW | aS | aC | aH | P(W=C) | E_phi_s | E_Phi | E_phi_WC | TM strict | TM lenient | WC complex | S in complex | empty | WSC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CONSENSUS_VETO_PROTOCOL | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 49.6% | 50.4% | 43.9% |
| CONSENSUS_VETO_PROTOCOL | 0.1 | 28.1% | 43.7% | 28.1% | 56.3% | 0.864 | 0.09941 | 6.038 | 0.00767 | 35.5% | 35.5% | 18.8% | 52.1% | 22.3% | 41.2% |
| CONSENSUS_VETO_PROTOCOL | 0.25 | 30.3% | 39.3% | 30.3% | 60.7% | 0.832 | 0.09928 | 6.667 | 0.02360 | 35.9% | 35.9% | 17.1% | 51.7% | 24.9% | 38.6% |
| CONSENSUS_VETO_PROTOCOL | 0.5 | 32.7% | 34.5% | 32.7% | 65.5% | 0.823 | 0.09280 | 8.707 | 0.01805 | 34.3% | 37.2% | 4.4% | 54.9% | 36.3% | 41.6% |
| CONSENSUS_VETO_PROTOCOL | 0.75 | 34.7% | 30.6% | 34.7% | 69.4% | 0.862 | 0.07457 | 12.200 | 0.00013 | 31.4% | 33.2% | 0.1% | 49.5% | 41.8% | 42.7% |
| CONSENSUS_VETO_PROTOCOL | 1.0 | 38.1% | 23.8% | 38.1% | 76.2% | 0.905 | 0.00000 | 3.879 | 0.00000 | 0.0% | 0.0% | 0.0% | 1.9% | 88.0% | 0.0% |
| TURN_TAKING_ALTERNATION | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 49.6% | 50.4% | 43.9% |
| TURN_TAKING_ALTERNATION | 0.1 | 27.7% | 44.9% | 27.4% | 55.1% | 0.821 | 0.09835 | 4.996 | 0.00473 | 81.8% | 81.8% | 40.1% | 57.4% | 2.5% | 17.9% |
| TURN_TAKING_ALTERNATION | 0.25 | 29.6% | 41.5% | 28.9% | 58.5% | 0.699 | 0.09454 | 4.284 | 0.03909 | 78.7% | 78.7% | 52.8% | 51.7% | 0.0% | 15.1% |
| TURN_TAKING_ALTERNATION | 0.5 | 32.8% | 35.1% | 32.1% | 64.9% | 0.554 | 0.00000 | 2.126 | 0.22569 | 65.3% | 65.3% | 66.6% | 42.5% | 0.0% | 0.0% |
| TURN_TAKING_ALTERNATION | 0.75 | 37.0% | 26.9% | 36.1% | 73.1% | 0.493 | 0.00000 | 2.281 | 0.43576 | 33.6% | 33.6% | 100.0% | 10.3% | 0.0% | 0.0% |
| TURN_TAKING_ALTERNATION | 1.0 | 41.0% | 19.1% | 39.8% | 80.9% | 0.500 | 0.00000 | 1.901 | 0.14800 | 0.0% | 0.0% | 100.0% | 10.0% | 0.0% | 0.0% |
| MAJORITY_CHARTER_RULE | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 49.6% | 50.4% | 43.9% |
| MAJORITY_CHARTER_RULE | 0.1 | 27.9% | 44.3% | 27.9% | 55.7% | 0.872 | 0.09279 | 5.350 | 0.00000 | 10.6% | 10.6% | 0.0% | 54.2% | 38.8% | 44.0% |
| MAJORITY_CHARTER_RULE | 0.25 | 29.9% | 40.2% | 29.9% | 59.8% | 0.853 | 0.07791 | 6.379 | 0.00000 | 16.4% | 16.4% | 0.0% | 47.6% | 41.9% | 36.5% |
| MAJORITY_CHARTER_RULE | 0.5 | 32.3% | 35.4% | 32.3% | 64.6% | 0.852 | 0.05715 | 10.181 | 0.00000 | 4.6% | 4.6% | 0.0% | 35.4% | 43.5% | 28.4% |
| MAJORITY_CHARTER_RULE | 0.75 | 34.0% | 32.1% | 34.0% | 67.9% | 0.873 | 0.06116 | 20.307 | 0.00234 | 9.0% | 9.0% | 1.3% | 44.1% | 42.1% | 34.5% |
| MAJORITY_CHARTER_RULE | 1.0 | 35.3% | 29.4% | 35.3% | 70.6% | 0.905 | 0.00000 | 22.931 | 0.00690 | 12.3% | 12.3% | 4.7% | 7.6% | 80.4% | 0.0% |

max residual 1.6618650899857812e-15 nonfinite 0 issues 0 warn []
r=1 cm checks:
  CONSENSUS_ LITERACY [[1, 1, 1], [0, 0, 0], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  CONSENSUS_ AND [[1, 1, 1], [0, 0, 0], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  CONSENSUS_ OR [[1, 1, 1], [0, 0, 0], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  CONSENSUS_ XOR [[1, 1, 1], [0, 0, 0], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  CONSENSUS_ MAJ [[1, 1, 1], [0, 1, 0], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  TURN_TAKIN LITERACY [[0, 1, 1], [0, 0, 0], [1, 1, 0]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  TURN_TAKIN AND [[0, 1, 1], [0, 0, 0], [1, 1, 0]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  TURN_TAKIN OR [[0, 1, 1], [0, 0, 0], [1, 1, 0]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  TURN_TAKIN XOR [[0, 1, 1], [0, 0, 0], [1, 1, 0]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  TURN_TAKIN MAJ [[0, 1, 1], [0, 1, 0], [1, 1, 0]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 1.074019}
  MAJORITY_C LITERACY [[1, 1, 1], [1, 0, 1], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  MAJORITY_C AND [[1, 1, 1], [1, 0, 1], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  MAJORITY_C OR [[1, 1, 1], [1, 0, 1], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.087923}
  MAJORITY_C XOR [[1, 1, 1], [1, 0, 1], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
  MAJORITY_C MAJ [[1, 1, 1], [1, 1, 1], [1, 1, 1]] {'max_abs_delta_phi_s': 0.0, 'max_abs_delta_big_phi': 0.0}
cm diff count 16 max dPhi 2.0352408571536778 max dphi 0.0

## Answers

**Q1 CONSENSUS_VETO_PROTOCOL (two-key unanimity): partly.** The two-key rule does reclaim human causal share and dissolve TRUE_MACRO at full adherence, but {W, C} never becomes the main complex.
- Mean alpha_H rises from 53.1% (r = 0) to 76.2% (r = 1); alpha_S falls from 46.9% to 23.8%.
- Strict TRUE_MACRO is 0% at r = 1 for all 5 gates (mean 28.5% at r = 0). It is non-monotonic before that (mean 35.5-35.9% at r = 0.1-0.25).
- At r = 1, for every gate, no complex is found on 88.0% of pi-mass; the only complexes are the singletons {W} and {C} (7.2% each). {W, C} has 0% mass, and E_pi[phi_WC] = 0.
- {W, C} appears only transiently: mean mass 18.8% at r = 0.1 and 17.1% at r = 0.25, driven by OR (57.0%, 54.4%) and MAJ (34.8%, 28.9%). It is the dominant complex for OR at r = 0.1 and 0.25 only.
- E_pi[Phi] rises to 12.20 at r = 0.75, then drops to 3.88 at r = 1.
- Reading: a written unanimity rule takes causal weight away from S, but it makes W and C copy the same conjunction, so the humans do not form an integrated pair.

**Q2 TURN_TAKING_ALTERNATION (red-team / devil's advocate): yes, with one qualification.** Structured human-to-human dissent creates a genuine human-only integrated complex {W, C}.
- At r = 0.75 and r = 1.0, {W, C} is a complex on 100% of pi-mass for all 5 gates.
- At r = 1, E_pi[phi_WC] = 0.14800 for every gate ({W, C} has phi = 0.148 in every state), and E_pi[Phi] is positive: LITERACY 1.466, AND 1.802, OR 1.785, XOR 1.670, MAJ 2.779.
- S is expelled for LITERACY, AND, OR and XOR (S in some complex 0%). For MAJ, S stays a separate singleton complex {S} on 50% of mass, because MAJ(W, S, C) reads S's own state; S is still outside {W, C}.
- Qualification: the whole-triad E_pi[phi_s] is 0 from r = 0.5, because the triad is reducible once S is cut off. Integration lives in the {W, C} subsystem: E_pi[phi_WC] peaks at r = 0.75 (mean 0.43576) and is 0.14800 at r = 1.
- Threshold r* (first grid r at which {W, C} is the dominant complex): AND, OR and MAJ at r = 0.1 (WC 64.5%, 64.5%, 64.2%); LITERACY and XOR at r = 0.5 (WC 45.3%, 58.0%). By r = 0.75, WC mass is 100% for every gate.
- Mean strict TRUE_MACRO jumps to 81.8% at r = 0.1 and 78.7% at r = 0.25, with CG* = WC|S, then falls to 0% at r = 1.
- Mean alpha_H rises from 53.1% to 80.9%; alpha_S falls from 46.9% to 19.1%.

**Q3 MAJORITY_CHARTER_RULE (one vote out of three): the charter weakens TRUE_MACRO and lowers alpha_S, but does not remove S, and it inflates E_pi[Phi].**
- Mean strict TRUE_MACRO: 28.5% (r = 0), 10.6% (0.1), 4.6% (0.5), 12.3% (r = 1). It is reduced but not dissolved.
- Mean alpha_S falls from 46.9% to 29.4%; alpha_H rises from 53.1% to 70.6%.
- Mean E_pi[Phi] rises from 5.698 to 22.931 (about 4x): LITERACY 21.45, AND 20.64, OR 20.49, XOR 23.14, MAJ 28.94 at r = 1.
- S stays causally inside the loop: at r = 1 the minimal cm keeps W -> S and C -> S, and S -> W, S -> C. At r = 1, S is in some complex on 9.5% of mass for LITERACY, AND, OR and MAJ (0% for XOR); no complex on 80.4% mean.
- {W, C} is negligible: mean 4.7% at r = 1 (XOR 12.3%).
- Whole-triad E_pi[phi_s] is 0 at r = 1.

**Q4 PyPhi 2.0 audit.**
- 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.66e-15.
- cm = ones vs minimal cm differs in 16 systems, always in Phi only (max |dPhi| 2.035; |dphi_s| = 0 in all 16). This is the known cm over-specification behaviour (Bug #28).
- At r = 1, 2 of 15 systems differ: TURN_TAKING_ALTERNATION/MAJ (|dPhi| 1.074) and MAJORITY_CHARTER_RULE/OR (|dPhi| 0.088).
- No new PyPhi bug; no reproducer added.

# Wave 151 full table (90 systems)

| Regime | Gate | r | P(W=C) | E[phi_s] | E[Phi] | E[phi_WC] | TM strict % | TM lenient % | CG* | dominant complex | WC complex % | S in complex % | empty % | aW | aS | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CONSENSUS_VETO_PROTOCOL | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| CONSENSUS_VETO_PROTOCOL | LITERACY | 0.1 | 0.851 | 0.15740 | 4.841 | 0.00000 | 39.2 | 39.2 | WC|S | WSC 85.1% | 0.0 | 100.0 | 0.0 | 0.288 | 0.423 | 0.288 | 0.577 |
| CONSENSUS_VETO_PROTOCOL | LITERACY | 0.25 | 0.822 | 0.13225 | 5.814 | 0.00000 | 38.3 | 38.3 | WC|S | WSC 82.2% | 0.0 | 100.0 | 0.0 | 0.310 | 0.380 | 0.310 | 0.620 |
| CONSENSUS_VETO_PROTOCOL | LITERACY | 0.5 | 0.830 | 0.15493 | 9.247 | 0.01572 | 23.4 | 33.0 | WC|S | WSC 69.8% | 3.6 | 86.7 | 9.6 | 0.335 | 0.330 | 0.335 | 0.670 |
| CONSENSUS_VETO_PROTOCOL | LITERACY | 0.75 | 0.866 | 0.09082 | 14.242 | 0.00000 | 10.9 | 20.0 | WS | WSC 76.3% | 0.0 | 87.2 | 9.1 | 0.358 | 0.284 | 0.358 | 0.716 |
| CONSENSUS_VETO_PROTOCOL | LITERACY | 1.0 | 0.905 | 0.00000 | 1.833 | 0.00000 | 0.0 | 0.0 | none | none 88.0% | 0.0 | 0.0 | 88.0 | 0.398 | 0.204 | 0.398 | 0.796 |
| CONSENSUS_VETO_PROTOCOL | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | W|SC | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| CONSENSUS_VETO_PROTOCOL | AND | 0.1 | 0.871 | 0.00972 | 3.436 | 0.00000 | 17.6 | 17.6 | WS|C | none 72.7% | 0.0 | 17.6 | 72.7 | 0.288 | 0.424 | 0.288 | 0.576 |
| CONSENSUS_VETO_PROTOCOL | AND | 0.25 | 0.863 | 0.00929 | 3.318 | 0.00000 | 17.9 | 17.9 | W|SC | none 77.2% | 0.0 | 17.9 | 77.2 | 0.310 | 0.380 | 0.310 | 0.620 |
| CONSENSUS_VETO_PROTOCOL | AND | 0.5 | 0.872 | 0.00847 | 5.928 | 0.00824 | 11.0 | 11.0 | WS|C | none 81.4% | 1.9 | 16.7 | 81.4 | 0.340 | 0.321 | 0.340 | 0.679 |
| CONSENSUS_VETO_PROTOCOL | AND | 0.75 | 0.886 | 0.00634 | 5.715 | 0.00000 | 0.0 | 0.0 | none | none 85.0% | 0.0 | 2.9 | 85.0 | 0.368 | 0.263 | 0.368 | 0.737 |
| CONSENSUS_VETO_PROTOCOL | AND | 1.0 | 0.905 | 0.00000 | 1.088 | 0.00000 | 0.0 | 0.0 | none | none 88.0% | 0.0 | 0.0 | 88.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| CONSENSUS_VETO_PROTOCOL | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | WS|C | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| CONSENSUS_VETO_PROTOCOL | OR | 0.1 | 0.856 | 0.03026 | 4.628 | 0.02331 | 71.4 | 71.4 | WC|S | WC 57.0% | 57.0 | 31.8 | 0.0 | 0.295 | 0.410 | 0.295 | 0.590 |
| CONSENSUS_VETO_PROTOCOL | OR | 0.25 | 0.809 | 0.06882 | 6.598 | 0.07508 | 73.6 | 73.6 | WC|S | WC 54.4% | 54.4 | 37.7 | 0.0 | 0.322 | 0.356 | 0.322 | 0.644 |
| CONSENSUS_VETO_PROTOCOL | OR | 0.5 | 0.777 | 0.16460 | 7.530 | 0.02161 | 66.8 | 66.8 | WC|S | WSC 72.7% | 5.0 | 95.0 | 0.0 | 0.343 | 0.314 | 0.343 | 0.686 |
| CONSENSUS_VETO_PROTOCOL | OR | 0.75 | 0.839 | 0.13873 | 14.145 | 0.00000 | 78.1 | 78.1 | WSC | WSC 66.9% | 0.0 | 78.1 | 15.2 | 0.353 | 0.294 | 0.353 | 0.706 |
| CONSENSUS_VETO_PROTOCOL | OR | 1.0 | 0.905 | 0.00000 | 2.057 | 0.00000 | 0.0 | 0.0 | none | none 88.0% | 0.0 | 0.0 | 88.0 | 0.376 | 0.248 | 0.376 | 0.752 |
| CONSENSUS_VETO_PROTOCOL | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONSENSUS_VETO_PROTOCOL | XOR | 0.1 | 0.867 | 0.25130 | 3.301 | 0.00084 | 2.1 | 2.1 | WC|S | WSC 84.6% | 2.1 | 84.6 | 0.0 | 0.268 | 0.463 | 0.268 | 0.537 |
| CONSENSUS_VETO_PROTOCOL | XOR | 0.25 | 0.812 | 0.21720 | 4.784 | 0.00315 | 13.4 | 13.4 | WSC | WSC 78.8% | 2.4 | 78.8 | 0.0 | 0.288 | 0.425 | 0.288 | 0.575 |
| CONSENSUS_VETO_PROTOCOL | XOR | 0.5 | 0.779 | 0.11082 | 7.755 | 0.03594 | 51.5 | 51.5 | WSC | WSC 49.9% | 9.4 | 49.9 | 18.6 | 0.314 | 0.372 | 0.314 | 0.628 |
| CONSENSUS_VETO_PROTOCOL | XOR | 0.75 | 0.836 | 0.12890 | 14.832 | 0.00064 | 63.9 | 63.9 | WSC | WSC 63.5% | 0.4 | 63.5 | 16.3 | 0.334 | 0.332 | 0.334 | 0.668 |
| CONSENSUS_VETO_PROTOCOL | XOR | 1.0 | 0.905 | 0.00000 | 2.058 | 0.00000 | 0.0 | 0.0 | none | none 88.0% | 0.0 | 0.0 | 88.0 | 0.362 | 0.276 | 0.362 | 0.724 |
| CONSENSUS_VETO_PROTOCOL | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | W|SC | none 65.5% | 0.0 | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| CONSENSUS_VETO_PROTOCOL | MAJ | 0.1 | 0.875 | 0.04836 | 13.985 | 0.01421 | 47.3 | 47.3 | WC|S | none 38.7% | 34.8 | 26.4 | 38.7 | 0.268 | 0.465 | 0.268 | 0.535 |
| CONSENSUS_VETO_PROTOCOL | MAJ | 0.25 | 0.854 | 0.06883 | 12.823 | 0.03978 | 36.3 | 36.3 | WC|S | none 47.1% | 28.9 | 24.0 | 47.1 | 0.286 | 0.427 | 0.286 | 0.573 |
| CONSENSUS_VETO_PROTOCOL | MAJ | 0.5 | 0.856 | 0.02517 | 13.075 | 0.00874 | 18.8 | 23.9 | WC|S | none 71.7% | 2.0 | 26.3 | 71.7 | 0.305 | 0.391 | 0.305 | 0.609 |
| CONSENSUS_VETO_PROTOCOL | MAJ | 0.75 | 0.881 | 0.00808 | 12.064 | 0.00000 | 3.9 | 3.9 | WC|S | none 83.5% | 0.0 | 15.8 | 83.5 | 0.321 | 0.358 | 0.321 | 0.642 |
| CONSENSUS_VETO_PROTOCOL | MAJ | 1.0 | 0.905 | 0.00000 | 12.360 | 0.00000 | 0.0 | 0.0 | none | none 88.0% | 0.0 | 9.5 | 88.0 | 0.349 | 0.301 | 0.349 | 0.699 |
| TURN_TAKING_ALTERNATION | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| TURN_TAKING_ALTERNATION | LITERACY | 0.1 | 0.821 | 0.12167 | 4.267 | 0.00417 | 100.0 | 100.0 | WC|S | SC 41.0% | 5.6 | 82.1 | 12.3 | 0.283 | 0.433 | 0.283 | 0.567 |
| TURN_TAKING_ALTERNATION | LITERACY | 0.25 | 0.696 | 0.05693 | 4.031 | 0.03755 | 100.0 | 100.0 | WC|S | WS 34.8% | 30.4 | 69.6 | 0.0 | 0.301 | 0.398 | 0.301 | 0.602 |
| TURN_TAKING_ALTERNATION | LITERACY | 0.5 | 0.547 | 0.00000 | 1.632 | 0.16260 | 66.3 | 66.3 | SC | WC 45.3% | 45.3 | 54.7 | 0.0 | 0.334 | 0.333 | 0.334 | 0.667 |
| TURN_TAKING_ALTERNATION | LITERACY | 0.75 | 0.487 | 0.00000 | 1.862 | 0.43530 | 10.9 | 10.9 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.382 | 0.237 | 0.382 | 0.763 |
| TURN_TAKING_ALTERNATION | LITERACY | 1.0 | 0.500 | 0.00000 | 1.466 | 0.14800 | 0.0 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| TURN_TAKING_ALTERNATION | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | W|SC | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| TURN_TAKING_ALTERNATION | AND | 0.1 | 0.821 | 0.01171 | 3.456 | 0.00600 | 100.0 | 100.0 | WC|S | WC 64.5% | 64.5 | 35.5 | 0.0 | 0.287 | 0.431 | 0.282 | 0.569 |
| TURN_TAKING_ALTERNATION | AND | 0.25 | 0.696 | 0.01417 | 2.069 | 0.04756 | 96.2 | 96.2 | WC|S | WC 74.0% | 74.0 | 26.0 | 0.0 | 0.307 | 0.395 | 0.298 | 0.605 |
| TURN_TAKING_ALTERNATION | AND | 0.5 | 0.547 | 0.00000 | 1.142 | 0.23767 | 90.1 | 90.1 | WC|S | WC 74.5% | 74.5 | 25.5 | 0.0 | 0.342 | 0.324 | 0.334 | 0.676 |
| TURN_TAKING_ALTERNATION | AND | 0.75 | 0.487 | 0.00000 | 1.314 | 0.44328 | 29.0 | 29.0 | W|SC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.385 | 0.235 | 0.380 | 0.765 |
| TURN_TAKING_ALTERNATION | AND | 1.0 | 0.500 | 0.00000 | 1.802 | 0.14800 | 0.0 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| TURN_TAKING_ALTERNATION | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | WS|C | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| TURN_TAKING_ALTERNATION | OR | 0.1 | 0.821 | 0.01171 | 3.323 | 0.00600 | 100.0 | 100.0 | WC|S | WC 64.5% | 64.5 | 35.5 | 0.0 | 0.287 | 0.431 | 0.282 | 0.569 |
| TURN_TAKING_ALTERNATION | OR | 0.25 | 0.696 | 0.01417 | 2.106 | 0.04756 | 96.2 | 96.2 | WC|S | WC 74.0% | 74.0 | 26.0 | 0.0 | 0.307 | 0.395 | 0.298 | 0.605 |
| TURN_TAKING_ALTERNATION | OR | 0.5 | 0.547 | 0.00000 | 1.151 | 0.23767 | 90.1 | 90.1 | WC|S | WC 74.5% | 74.5 | 25.5 | 0.0 | 0.342 | 0.324 | 0.334 | 0.676 |
| TURN_TAKING_ALTERNATION | OR | 0.75 | 0.487 | 0.00000 | 1.382 | 0.44328 | 29.0 | 29.0 | W|SC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.385 | 0.235 | 0.380 | 0.765 |
| TURN_TAKING_ALTERNATION | OR | 1.0 | 0.500 | 0.00000 | 1.785 | 0.14800 | 0.0 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| TURN_TAKING_ALTERNATION | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| TURN_TAKING_ALTERNATION | XOR | 0.1 | 0.823 | 0.30077 | 2.346 | 0.00149 | 8.8 | 8.8 | WC|S | WSC 82.3% | 2.0 | 98.0 | 0.0 | 0.267 | 0.468 | 0.265 | 0.532 |
| TURN_TAKING_ALTERNATION | XOR | 0.25 | 0.710 | 0.33492 | 2.612 | 0.01131 | 16.2 | 16.2 | WC|S | WSC 71.0% | 8.6 | 91.4 | 0.0 | 0.286 | 0.429 | 0.285 | 0.571 |
| TURN_TAKING_ALTERNATION | XOR | 0.5 | 0.581 | 0.00000 | 3.136 | 0.20764 | 48.9 | 48.9 | WC|S | WC 58.0% | 58.0 | 42.0 | 0.0 | 0.316 | 0.367 | 0.317 | 0.633 |
| TURN_TAKING_ALTERNATION | XOR | 0.75 | 0.517 | 0.00000 | 2.656 | 0.40205 | 59.3 | 59.3 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.347 | 0.305 | 0.348 | 0.694 |
| TURN_TAKING_ALTERNATION | XOR | 1.0 | 0.500 | 0.00000 | 1.670 | 0.14800 | 0.0 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.376 | 0.248 | 0.376 | 0.752 |
| TURN_TAKING_ALTERNATION | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | W|SC | none 65.5% | 0.0 | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| TURN_TAKING_ALTERNATION | MAJ | 0.1 | 0.821 | 0.04588 | 11.586 | 0.00598 | 100.0 | 100.0 | WC|S | WC 64.2% | 64.2 | 35.8 | 0.0 | 0.262 | 0.481 | 0.257 | 0.519 |
| TURN_TAKING_ALTERNATION | MAJ | 0.25 | 0.696 | 0.05250 | 10.602 | 0.05149 | 85.0 | 85.0 | WC|S | WC 54.7% | 76.9 | 45.3 | 0.0 | 0.276 | 0.459 | 0.265 | 0.541 |
| TURN_TAKING_ALTERNATION | MAJ | 0.5 | 0.547 | 0.00000 | 3.570 | 0.28288 | 31.0 | 31.0 | WS | S + WC 45.3% | 80.5 | 64.8 | 0.0 | 0.304 | 0.408 | 0.288 | 0.592 |
| TURN_TAKING_ALTERNATION | MAJ | 0.75 | 0.487 | 0.00000 | 4.190 | 0.45486 | 40.0 | 40.0 | W|SC | S + WC 51.3% | 100.0 | 51.3 | 0.0 | 0.353 | 0.331 | 0.316 | 0.669 |
| TURN_TAKING_ALTERNATION | MAJ | 1.0 | 0.500 | 0.00000 | 2.779 | 0.14800 | 0.0 | 0.0 | none | S + WC 50.0% | 100.0 | 50.0 | 0.0 | 0.409 | 0.244 | 0.347 | 0.756 |
| MAJORITY_CHARTER_RULE | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| MAJORITY_CHARTER_RULE | LITERACY | 0.1 | 0.861 | 0.14334 | 4.845 | 0.00000 | 13.9 | 13.9 | WS|C | WSC 86.1% | 0.0 | 100.0 | 0.0 | 0.285 | 0.430 | 0.285 | 0.570 |
| MAJORITY_CHARTER_RULE | LITERACY | 0.25 | 0.843 | 0.12754 | 5.782 | 0.00000 | 15.7 | 15.7 | WS|C | WSC 63.9% | 0.0 | 79.6 | 0.0 | 0.305 | 0.390 | 0.305 | 0.611 |
| MAJORITY_CHARTER_RULE | LITERACY | 0.5 | 0.850 | 0.11867 | 9.387 | 0.00000 | 15.0 | 15.0 | SC | WSC 71.4% | 0.0 | 86.4 | 0.0 | 0.329 | 0.342 | 0.329 | 0.658 |
| MAJORITY_CHARTER_RULE | LITERACY | 0.75 | 0.873 | 0.10588 | 24.309 | 0.00000 | 12.7 | 12.7 | W|SC | WSC 76.9% | 0.0 | 89.6 | 0.0 | 0.345 | 0.310 | 0.345 | 0.690 |
| MAJORITY_CHARTER_RULE | LITERACY | 1.0 | 0.905 | 0.00000 | 21.446 | 0.00000 | 9.5 | 9.5 | WS|C | none 81.9% | 0.0 | 9.5 | 81.9 | 0.359 | 0.282 | 0.359 | 0.718 |
| MAJORITY_CHARTER_RULE | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | W|SC | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| MAJORITY_CHARTER_RULE | AND | 0.1 | 0.873 | 0.01485 | 3.786 | 0.00000 | 12.7 | 12.7 | W|SC | none 59.7% | 0.0 | 29.3 | 59.7 | 0.287 | 0.425 | 0.287 | 0.575 |
| MAJORITY_CHARTER_RULE | AND | 0.25 | 0.861 | 0.01911 | 4.234 | 0.00000 | 13.9 | 13.9 | WS|C | none 65.3% | 0.0 | 27.6 | 65.3 | 0.309 | 0.381 | 0.309 | 0.619 |
| MAJORITY_CHARTER_RULE | AND | 0.5 | 0.865 | 0.02286 | 8.403 | 0.00000 | 3.9 | 3.9 | WS|C | none 66.3% | 0.0 | 14.2 | 66.3 | 0.334 | 0.332 | 0.334 | 0.668 |
| MAJORITY_CHARTER_RULE | AND | 0.75 | 0.880 | 0.03574 | 15.504 | 0.00000 | 12.0 | 12.0 | SC | none 63.3% | 0.0 | 28.6 | 63.3 | 0.350 | 0.300 | 0.350 | 0.700 |
| MAJORITY_CHARTER_RULE | AND | 1.0 | 0.905 | 0.00000 | 20.640 | 0.00462 | 12.6 | 12.6 | SC | none 83.3% | 3.1 | 9.5 | 83.3 | 0.362 | 0.275 | 0.362 | 0.725 |
| MAJORITY_CHARTER_RULE | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | WS|C | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| MAJORITY_CHARTER_RULE | OR | 0.1 | 0.873 | 0.01485 | 3.786 | 0.00000 | 12.7 | 12.7 | WS|C | none 59.7% | 0.0 | 29.3 | 59.7 | 0.287 | 0.425 | 0.287 | 0.575 |
| MAJORITY_CHARTER_RULE | OR | 0.25 | 0.861 | 0.01911 | 4.234 | 0.00000 | 13.9 | 13.9 | WS|C | none 65.3% | 0.0 | 27.6 | 65.3 | 0.309 | 0.381 | 0.309 | 0.619 |
| MAJORITY_CHARTER_RULE | OR | 0.5 | 0.865 | 0.02286 | 8.403 | 0.00000 | 3.9 | 3.9 | WS|C | none 66.3% | 0.0 | 14.2 | 66.3 | 0.334 | 0.332 | 0.334 | 0.668 |
| MAJORITY_CHARTER_RULE | OR | 0.75 | 0.880 | 0.03574 | 15.504 | 0.00000 | 12.0 | 12.0 | WS | none 63.3% | 0.0 | 28.6 | 63.3 | 0.350 | 0.300 | 0.350 | 0.700 |
| MAJORITY_CHARTER_RULE | OR | 1.0 | 0.905 | 0.00000 | 20.486 | 0.00462 | 12.6 | 12.6 | SC | none 83.3% | 3.1 | 9.5 | 83.3 | 0.362 | 0.275 | 0.362 | 0.725 |
| MAJORITY_CHARTER_RULE | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| MAJORITY_CHARTER_RULE | XOR | 0.1 | 0.870 | 0.25389 | 3.475 | 0.00000 | 2.1 | 2.1 | WSC | WSC 87.0% | 0.0 | 87.0 | 0.0 | 0.269 | 0.462 | 0.269 | 0.538 |
| MAJORITY_CHARTER_RULE | XOR | 0.25 | 0.822 | 0.19144 | 5.109 | 0.00000 | 29.9 | 29.9 | WSC | WSC 82.2% | 0.0 | 82.2 | 0.0 | 0.289 | 0.422 | 0.289 | 0.578 |
| MAJORITY_CHARTER_RULE | XOR | 0.5 | 0.797 | 0.11121 | 11.071 | 0.00000 | 0.0 | 0.0 | none | WSC 50.1% | 0.0 | 50.1 | 2.9 | 0.315 | 0.371 | 0.315 | 0.629 |
| MAJORITY_CHARTER_RULE | XOR | 0.75 | 0.840 | 0.12846 | 25.841 | 0.01171 | 8.7 | 8.7 | WC | WSC 62.5% | 6.5 | 62.5 | 0.0 | 0.333 | 0.335 | 0.333 | 0.665 |
| MAJORITY_CHARTER_RULE | XOR | 1.0 | 0.905 | 0.00000 | 23.139 | 0.01823 | 12.3 | 12.3 | WC | none 67.7% | 12.3 | 0.0 | 67.7 | 0.347 | 0.305 | 0.347 | 0.695 |
| MAJORITY_CHARTER_RULE | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | W|SC | none 65.5% | 0.0 | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| MAJORITY_CHARTER_RULE | MAJ | 0.1 | 0.885 | 0.03703 | 10.860 | 0.00000 | 11.5 | 11.5 | WS|C | none 74.7% | 0.0 | 25.3 | 74.7 | 0.265 | 0.471 | 0.265 | 0.529 |
| MAJORITY_CHARTER_RULE | MAJ | 0.25 | 0.878 | 0.03234 | 12.534 | 0.00000 | 8.7 | 8.7 | WSC | none 79.1% | 0.0 | 20.9 | 79.1 | 0.282 | 0.435 | 0.282 | 0.565 |
| MAJORITY_CHARTER_RULE | MAJ | 0.5 | 0.881 | 0.01013 | 13.644 | 0.00000 | 0.0 | 0.0 | none | none 82.1% | 0.0 | 11.9 | 82.1 | 0.304 | 0.391 | 0.304 | 0.609 |
| MAJORITY_CHARTER_RULE | MAJ | 0.75 | 0.890 | 0.00000 | 20.376 | 0.00000 | 0.0 | 0.0 | none | none 84.0% | 0.0 | 11.0 | 84.0 | 0.320 | 0.360 | 0.320 | 0.640 |
| MAJORITY_CHARTER_RULE | MAJ | 1.0 | 0.905 | 0.00000 | 28.943 | 0.00703 | 14.2 | 14.2 | SC | none 85.8% | 4.8 | 9.5 | 85.8 | 0.333 | 0.333 | 0.333 | 0.667 |
