# Findings: Oracy, Literacy, Algorithmacy Phase Transition in Triads (W, S, C)

Wave 191. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps, the same as (1-eps) x + eps (1-x), on all nodes. Exact minimal cm inferred from each TPM. 90 exact 3-node (W, S, C) systems: 3 paths x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x tau in {0, 0.2, 0.4, 0.6, 0.8, 1.0}. Row field x is tau.

- ORACY_TO_ALGORITHMACY_DIRECT: p_W = (1-tau) C + tau S; p_C = (1-tau) W + tau S; p_S = (1-tau) 0.5 + tau g.
- LITERACY_TO_ALGORITHMACY_COOPTATION: p_W = (0.5-0.5 tau) C + (0.5+0.5 tau) S; p_C = (0.5-0.5 tau) W + (0.5+0.5 tau) S; p_S = (1-tau)(0.5 W + 0.5 C) + tau g.
- LITERACY_TO_HYBRID_MEDIATION: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = (1-tau)(0.5 W + 0.5 C) + tau g.
MAJORITY = MAJ(W, S, C).

Cross-checks, all confirmed for all 5 gates (same stationary distribution, complexes, phi_s and Phi): at tau = 0, paths 2 and 3 are identical, and they match Wave 189 consensus_seeking_rlhf at r = 1.0; at tau = 1, path 3 matches Wave 187 at h = 0.0; at tau = 1, paths 1 and 2 are identical.

Figure: the brief named fig134, but results/figures/fig134_dual_ai_competition_and_multi_vendor_mediation_in_quads.png already belongs to Wave 184. To avoid overwriting it, this study uses fig135.

## Findings

**Oracy (path 1, tau = 0) is a pure human dyad.** {W, C} is the complex in 100% of states, alpha_H = 100%, alpha_S = 0%, phi_s of the whole triad = 0, P(W=C) = 0.500.

**Direct path from oracy to algorithmacy: phi_s rises, peaks, then falls, and human share falls steadily.** Mean E_phi_s goes 0.0000 -> 0.0211 -> 0.0504 -> 0.1207 -> 0.1560 -> 0.0974, peaking at tau = 0.8. Mean alpha_H falls 100.0% -> 84.1% -> 71.6% -> 63.6% -> 57.7% -> 52.3%, and alpha_S rises 0% -> 47.7%. Mean {W, C} falls 100.0% -> 0.0%. Mean empty-complex mass is 50.4% at tau = 1. Mean P(W=C) rises 0.500 -> 0.905.

**Literacy to algorithmacy (cooptation): human share falls and the end state has large empty-complex mass.** Literacy (tau = 0) has equal shares of 1/3 per node, phi_s 0.1414, {W, S, C} 63.7%. Mean alpha_H falls 66.7% -> 52.3%. Mean E_phi_s falls 0.1414 -> 0.0974, with a dip to 0.1184 at tau = 0.6. Mean empty-complex mass reaches 50.4% at tau = 1, and mean {W, S, C} ends at 44.0%. Mean P(W=C) rises 0.758 -> 0.905.

**Literacy to hybrid mediation: the triad stays integrated.** Mean {W, S, C} stays between 55.0% and 63.7%. Mean E_phi_s falls modestly 0.1414 -> 0.1074. Mean alpha_H falls slightly 66.7% -> 64.8%. Empty-complex mass stays 0%. Mean E_Phi rises 7.79 -> 9.62.

**Full algorithmacy endpoint (paths 1 and 2, tau = 1)** depends on the gate: for AND and OR, 83.6% of states have no complex; for MAJORITY, 65.5%; for XOR and XNOR, {W, S, C} is the complex in 90.5% of states.

**PyPhi 2.0 audit:** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.39e-15. cm = ones vs minimal cm on all 90 systems: phi_s identical everywhere; Phi differs in 3 systems, all MAJORITY: path 1 tau = 1.0 (delta Phi 2.035), path 2 tau = 0.8 (0.568), path 2 tau = 1.0 (2.035). This is the known cm over-specification sensitivity (Bug #28), already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py. No new bug; no reproducer written.

# Wave 191 means over 5 S gates

| regime | tau | aW | aS | aC | aH | P(W=C) | P(W=1) | P(S=1) | E_phi_s | E_Phi | TM strict | WC | WS | SC | WSC | S | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORACY_TO_ALGORITHMACY_DIRECT | 0.0 | 50.0% | 0.0% | 50.0% | 100.0% | 0.500 | 0.500 | 0.500 | 0.00000 | 3.52 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| ORACY_TO_ALGORITHMACY_DIRECT | 0.2 | 42.1% | 15.9% | 42.1% | 84.1% | 0.547 | 0.500 | 0.500 | 0.02114 | 3.61 | 47.7% | 100.0% | 0.0% | 0.0% | 0.0% | 8.8% | 0.0% |
| ORACY_TO_ALGORITHMACY_DIRECT | 0.4 | 35.8% | 28.4% | 35.8% | 71.6% | 0.622 | 0.500 | 0.500 | 0.05044 | 4.03 | 61.3% | 86.8% | 0.0% | 0.0% | 13.2% | 7.1% | 0.0% |
| ORACY_TO_ALGORITHMACY_DIRECT | 0.6 | 31.8% | 36.4% | 31.8% | 63.6% | 0.709 | 0.500 | 0.500 | 0.12067 | 5.29 | 62.5% | 74.1% | 4.9% | 4.9% | 16.1% | 5.3% | 0.0% |
| ORACY_TO_ALGORITHMACY_DIRECT | 0.8 | 28.8% | 42.3% | 28.8% | 57.7% | 0.804 | 0.500 | 0.500 | 0.15604 | 5.52 | 64.0% | 33.3% | 8.0% | 8.0% | 45.3% | 3.5% | 5.4% |
| ORACY_TO_ALGORITHMACY_DIRECT | 1.0 | 26.1% | 47.7% | 26.1% | 52.3% | 0.905 | 0.500 | 0.500 | 0.09739 | 5.28 | 44.6% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 50.4% |
| LITERACY_TO_ALGORITHMACY_COOPTATION | 0.0 | 33.3% | 33.3% | 33.3% | 66.7% | 0.758 | 0.500 | 0.500 | 0.14140 | 7.79 | 0.0% | 12.1% | 12.1% | 12.1% | 63.7% | 0.0% | 0.0% |
| LITERACY_TO_ALGORITHMACY_COOPTATION | 0.2 | 32.2% | 35.6% | 32.2% | 64.4% | 0.769 | 0.500 | 0.500 | 0.13818 | 6.32 | 84.8% | 15.8% | 11.6% | 11.6% | 61.1% | 0.0% | 0.0% |
| LITERACY_TO_ALGORITHMACY_COOPTATION | 0.4 | 30.9% | 38.3% | 30.9% | 61.7% | 0.792 | 0.500 | 0.500 | 0.13112 | 6.24 | 82.7% | 26.5% | 8.5% | 8.5% | 56.5% | 0.0% | 0.0% |
| LITERACY_TO_ALGORITHMACY_COOPTATION | 0.6 | 29.4% | 41.3% | 29.4% | 58.7% | 0.824 | 0.500 | 0.500 | 0.11839 | 5.41 | 62.5% | 5.9% | 7.2% | 7.2% | 67.1% | 3.1% | 12.5% |
| LITERACY_TO_ALGORITHMACY_COOPTATION | 0.8 | 27.8% | 44.4% | 27.8% | 55.6% | 0.861 | 0.500 | 0.500 | 0.12776 | 4.76 | 63.9% | 2.6% | 5.7% | 5.7% | 76.5% | 2.6% | 9.6% |
| LITERACY_TO_ALGORITHMACY_COOPTATION | 1.0 | 26.1% | 47.7% | 26.1% | 52.3% | 0.905 | 0.500 | 0.500 | 0.09739 | 5.28 | 44.6% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 50.4% |
| LITERACY_TO_HYBRID_MEDIATION | 0.0 | 33.3% | 33.3% | 33.3% | 66.7% | 0.758 | 0.500 | 0.500 | 0.14140 | 7.79 | 0.0% | 12.1% | 12.1% | 12.1% | 63.7% | 0.0% | 0.0% |
| LITERACY_TO_HYBRID_MEDIATION | 0.2 | 33.3% | 33.4% | 33.3% | 66.6% | 0.748 | 0.500 | 0.500 | 0.13905 | 7.18 | 27.4% | 29.1% | 4.9% | 4.9% | 61.1% | 4.6% | 0.0% |
| LITERACY_TO_HYBRID_MEDIATION | 0.4 | 33.2% | 33.7% | 33.2% | 66.3% | 0.745 | 0.500 | 0.500 | 0.12722 | 8.49 | 32.9% | 41.6% | 1.7% | 1.7% | 55.0% | 4.5% | 0.0% |
| LITERACY_TO_HYBRID_MEDIATION | 0.6 | 32.9% | 34.2% | 32.9% | 65.8% | 0.746 | 0.500 | 0.500 | 0.12501 | 8.62 | 39.7% | 35.2% | 4.3% | 4.3% | 56.3% | 4.3% | 0.0% |
| LITERACY_TO_HYBRID_MEDIATION | 0.8 | 32.6% | 34.8% | 32.6% | 65.2% | 0.748 | 0.500 | 0.500 | 0.12034 | 8.69 | 30.2% | 34.4% | 4.0% | 4.0% | 57.7% | 4.1% | 0.0% |
| LITERACY_TO_HYBRID_MEDIATION | 1.0 | 32.4% | 35.2% | 32.4% | 64.8% | 0.752 | 0.500 | 0.500 | 0.10744 | 9.62 | 29.2% | 34.8% | 3.1% | 3.1% | 59.1% | 4.0% | 0.0% |

# Wave 191 per-system table

| Regime | Gate | tau | P(W=C) | P(W=1) | P(S=1) | E[phi_s] | E[Phi] | TM strict % | CG* | dominant complex | WC % | WS % | SC % | WSC % | S % | empty % | aW | aS | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORACY_TO_ALGORITHMACY_DIRECT | AND | 0.0 | 0.500 | 0.500 | 0.500 | 0.00000 | 3.519 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.500 | 0.000 | 0.500 | 1.000 |
| ORACY_TO_ALGORITHMACY_DIRECT | AND | 0.2 | 0.554 | 0.471 | 0.455 | 0.02765 | 3.691 | 76.1 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.428 | 0.145 | 0.428 | 0.855 |
| ORACY_TO_ALGORITHMACY_DIRECT | AND | 0.4 | 0.634 | 0.428 | 0.408 | 0.06519 | 4.171 | 62.4 | WC | WC 86.4% | 86.4 | 0.0 | 0.0 | 13.6 | 0.0 | 0.0 | 0.367 | 0.266 | 0.367 | 0.734 |
| ORACY_TO_ALGORITHMACY_DIRECT | AND | 0.6 | 0.719 | 0.382 | 0.361 | 0.11146 | 3.749 | 74.0 | WC|S | WC 77.1% | 77.1 | 5.0 | 5.0 | 12.9 | 0.0 | 0.0 | 0.327 | 0.345 | 0.327 | 0.655 |
| ORACY_TO_ALGORITHMACY_DIRECT | AND | 0.8 | 0.806 | 0.333 | 0.310 | 0.06774 | 3.777 | 63.0 | WC|S | WC 43.5% | 43.5 | 9.7 | 9.7 | 23.6 | 0.0 | 13.4 | 0.298 | 0.403 | 0.298 | 0.597 |
| ORACY_TO_ALGORITHMACY_DIRECT | AND | 1.0 | 0.905 | 0.297 | 0.275 | 0.01482 | 4.123 | 16.4 | W|SC | none 83.6% | 0.0 | 4.8 | 4.8 | 6.9 | 0.0 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| ORACY_TO_ALGORITHMACY_DIRECT | OR | 0.0 | 0.500 | 0.500 | 0.500 | 0.00000 | 3.519 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.500 | 0.000 | 0.500 | 1.000 |
| ORACY_TO_ALGORITHMACY_DIRECT | OR | 0.2 | 0.554 | 0.529 | 0.545 | 0.02765 | 3.691 | 76.1 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.428 | 0.145 | 0.428 | 0.855 |
| ORACY_TO_ALGORITHMACY_DIRECT | OR | 0.4 | 0.634 | 0.572 | 0.592 | 0.06519 | 4.171 | 62.4 | WC | WC 86.4% | 86.4 | 0.0 | 0.0 | 13.6 | 0.0 | 0.0 | 0.367 | 0.266 | 0.367 | 0.734 |
| ORACY_TO_ALGORITHMACY_DIRECT | OR | 0.6 | 0.719 | 0.618 | 0.639 | 0.11146 | 3.613 | 74.0 | WC|S | WC 77.1% | 77.1 | 5.0 | 5.0 | 12.9 | 0.0 | 0.0 | 0.327 | 0.345 | 0.327 | 0.655 |
| ORACY_TO_ALGORITHMACY_DIRECT | OR | 0.8 | 0.806 | 0.667 | 0.690 | 0.06774 | 3.677 | 63.0 | WC|S | WC 43.5% | 43.5 | 9.7 | 9.7 | 23.6 | 0.0 | 13.4 | 0.298 | 0.403 | 0.298 | 0.597 |
| ORACY_TO_ALGORITHMACY_DIRECT | OR | 1.0 | 0.905 | 0.703 | 0.725 | 0.01482 | 4.053 | 16.4 | WS|C | none 83.6% | 0.0 | 4.8 | 4.8 | 6.9 | 0.0 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| ORACY_TO_ALGORITHMACY_DIRECT | XOR | 0.0 | 0.500 | 0.500 | 0.500 | 0.00000 | 3.519 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.500 | 0.000 | 0.500 | 1.000 |
| ORACY_TO_ALGORITHMACY_DIRECT | XOR | 0.2 | 0.535 | 0.496 | 0.494 | 0.01694 | 3.487 | 26.9 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.418 | 0.164 | 0.418 | 0.836 |
| ORACY_TO_ALGORITHMACY_DIRECT | XOR | 0.4 | 0.599 | 0.472 | 0.464 | 0.04271 | 3.821 | 52.0 | WC | WC 80.6% | 80.6 | 0.0 | 0.0 | 19.4 | 0.0 | 0.0 | 0.355 | 0.290 | 0.355 | 0.710 |
| ORACY_TO_ALGORITHMACY_DIRECT | XOR | 0.6 | 0.684 | 0.416 | 0.401 | 0.15294 | 4.156 | 42.8 | WC|S | WC 58.1% | 58.1 | 7.2 | 7.2 | 27.4 | 0.0 | 0.0 | 0.315 | 0.370 | 0.315 | 0.630 |
| ORACY_TO_ALGORITHMACY_DIRECT | XOR | 0.8 | 0.794 | 0.314 | 0.289 | 0.24845 | 3.695 | 57.3 | WSC | WSC 79.4% | 0.0 | 10.3 | 10.3 | 79.4 | 0.0 | 0.0 | 0.284 | 0.432 | 0.284 | 0.568 |
| ORACY_TO_ALGORITHMACY_DIRECT | XOR | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC | WSC 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| ORACY_TO_ALGORITHMACY_DIRECT | XNOR | 0.0 | 0.500 | 0.500 | 0.500 | 0.00000 | 3.519 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.500 | 0.000 | 0.500 | 1.000 |
| ORACY_TO_ALGORITHMACY_DIRECT | XNOR | 0.2 | 0.535 | 0.504 | 0.506 | 0.01694 | 3.487 | 26.9 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.418 | 0.164 | 0.418 | 0.836 |
| ORACY_TO_ALGORITHMACY_DIRECT | XNOR | 0.4 | 0.599 | 0.528 | 0.536 | 0.04271 | 3.821 | 52.0 | WC | WC 80.6% | 80.6 | 0.0 | 0.0 | 19.4 | 0.0 | 0.0 | 0.355 | 0.290 | 0.355 | 0.710 |
| ORACY_TO_ALGORITHMACY_DIRECT | XNOR | 0.6 | 0.684 | 0.584 | 0.599 | 0.15294 | 4.202 | 42.8 | WC|S | WC 58.1% | 58.1 | 7.2 | 7.2 | 27.4 | 0.0 | 0.0 | 0.315 | 0.370 | 0.315 | 0.630 |
| ORACY_TO_ALGORITHMACY_DIRECT | XNOR | 0.8 | 0.794 | 0.686 | 0.711 | 0.24845 | 3.671 | 57.3 | WSC | WSC 79.4% | 0.0 | 10.3 | 10.3 | 79.4 | 0.0 | 0.0 | 0.284 | 0.432 | 0.284 | 0.568 |
| ORACY_TO_ALGORITHMACY_DIRECT | XNOR | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC | WSC 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| ORACY_TO_ALGORITHMACY_DIRECT | MAJORITY | 0.0 | 0.500 | 0.500 | 0.500 | 0.00000 | 3.519 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.500 | 0.000 | 0.500 | 1.000 |
| ORACY_TO_ALGORITHMACY_DIRECT | MAJORITY | 0.2 | 0.558 | 0.500 | 0.500 | 0.01651 | 3.673 | 32.4 | WC | WC 55.8% | 100.0 | 0.0 | 0.0 | 0.0 | 44.2 | 0.0 | 0.412 | 0.177 | 0.412 | 0.823 |
| ORACY_TO_ALGORITHMACY_DIRECT | MAJORITY | 0.4 | 0.646 | 0.500 | 0.500 | 0.03643 | 4.181 | 77.6 | WC | WC 64.6% | 100.0 | 0.0 | 0.0 | 0.0 | 35.4 | 0.0 | 0.346 | 0.308 | 0.346 | 0.692 |
| ORACY_TO_ALGORITHMACY_DIRECT | MAJORITY | 0.6 | 0.737 | 0.500 | 0.500 | 0.07457 | 10.750 | 78.7 | WC|S | WC 73.7% | 100.0 | 0.0 | 0.0 | 0.0 | 26.3 | 0.0 | 0.305 | 0.389 | 0.305 | 0.611 |
| ORACY_TO_ALGORITHMACY_DIRECT | MAJORITY | 0.8 | 0.823 | 0.500 | 0.500 | 0.14782 | 12.794 | 79.4 | WC|S | WC 61.8% | 79.4 | 0.0 | 0.0 | 20.6 | 17.7 | 0.0 | 0.277 | 0.445 | 0.277 | 0.555 |
| ORACY_TO_ALGORITHMACY_DIRECT | MAJORITY | 1.0 | 0.905 | 0.500 | 0.500 | 0.05550 | 13.602 | 9.5 | W|SC | none 65.5% | 0.0 | 4.8 | 4.8 | 25.0 | 0.0 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | AND | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | AND | 0.2 | 0.778 | 0.430 | 0.417 | 0.14147 | 6.517 | 100.0 | WC|S | WSC 63.7% | 14.1 | 11.1 | 11.1 | 63.7 | 0.0 | 0.0 | 0.323 | 0.353 | 0.323 | 0.647 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | AND | 0.4 | 0.801 | 0.362 | 0.340 | 0.13249 | 5.636 | 100.0 | WC|S | WSC 63.8% | 16.3 | 9.9 | 9.9 | 63.8 | 0.0 | 0.0 | 0.313 | 0.375 | 0.313 | 0.625 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | AND | 0.6 | 0.827 | 0.305 | 0.278 | 0.08807 | 4.540 | 75.1 | WC|S | WSC 63.6% | 0.0 | 8.6 | 8.6 | 63.6 | 0.0 | 19.1 | 0.301 | 0.399 | 0.301 | 0.601 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | AND | 0.8 | 0.859 | 0.272 | 0.244 | 0.04582 | 4.199 | 76.0 | WC|S | WSC 61.9% | 0.0 | 7.1 | 7.1 | 61.9 | 0.0 | 24.0 | 0.287 | 0.426 | 0.287 | 0.574 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | AND | 1.0 | 0.905 | 0.297 | 0.275 | 0.01482 | 4.123 | 16.4 | W|SC | none 83.6% | 0.0 | 4.8 | 4.8 | 6.9 | 0.0 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | OR | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | OR | 0.2 | 0.778 | 0.570 | 0.583 | 0.14147 | 6.517 | 100.0 | WC|S | WSC 63.7% | 14.1 | 11.1 | 11.1 | 63.7 | 0.0 | 0.0 | 0.323 | 0.353 | 0.323 | 0.647 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | OR | 0.4 | 0.801 | 0.638 | 0.660 | 0.13249 | 5.636 | 100.0 | WC|S | WSC 63.8% | 16.3 | 9.9 | 9.9 | 63.8 | 0.0 | 0.0 | 0.313 | 0.375 | 0.313 | 0.625 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | OR | 0.6 | 0.827 | 0.695 | 0.722 | 0.08807 | 4.540 | 75.1 | WC|S | WSC 63.6% | 0.0 | 8.6 | 8.6 | 63.6 | 0.0 | 19.1 | 0.301 | 0.399 | 0.301 | 0.601 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | OR | 0.8 | 0.859 | 0.728 | 0.756 | 0.04582 | 4.125 | 76.0 | WC|S | WSC 61.9% | 0.0 | 7.1 | 7.1 | 61.9 | 0.0 | 24.0 | 0.287 | 0.426 | 0.287 | 0.574 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | OR | 1.0 | 0.905 | 0.703 | 0.725 | 0.01482 | 4.053 | 16.4 | WS|C | none 83.6% | 0.0 | 4.8 | 4.8 | 6.9 | 0.0 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XOR | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XOR | 0.2 | 0.750 | 0.403 | 0.385 | 0.12848 | 5.844 | 61.9 | WC|S | WSC 56.0% | 19.0 | 12.5 | 12.5 | 56.0 | 0.0 | 0.0 | 0.323 | 0.354 | 0.323 | 0.646 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XOR | 0.4 | 0.772 | 0.342 | 0.317 | 0.11656 | 5.074 | 56.8 | WC|S | WC 43.3% | 43.3 | 6.8 | 6.8 | 43.2 | 0.0 | 0.0 | 0.308 | 0.383 | 0.308 | 0.617 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XOR | 0.6 | 0.810 | 0.285 | 0.255 | 0.14519 | 4.025 | 38.2 | WC|S | WSC 62.0% | 6.8 | 9.5 | 9.5 | 62.0 | 0.0 | 12.2 | 0.291 | 0.418 | 0.291 | 0.582 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XOR | 0.8 | 0.858 | 0.227 | 0.193 | 0.21415 | 3.263 | 42.1 | WSC | WSC 85.8% | 0.0 | 7.1 | 7.1 | 85.8 | 0.0 | 0.0 | 0.273 | 0.453 | 0.273 | 0.547 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XOR | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC | WSC 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XNOR | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XNOR | 0.2 | 0.750 | 0.597 | 0.615 | 0.12848 | 5.939 | 61.9 | WC|S | WSC 56.0% | 19.0 | 12.5 | 12.5 | 56.0 | 0.0 | 0.0 | 0.323 | 0.354 | 0.323 | 0.646 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XNOR | 0.4 | 0.772 | 0.658 | 0.683 | 0.11656 | 5.155 | 56.8 | WC|S | WC 43.3% | 43.3 | 6.8 | 6.8 | 43.2 | 0.0 | 0.0 | 0.308 | 0.383 | 0.308 | 0.617 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XNOR | 0.6 | 0.810 | 0.715 | 0.745 | 0.14519 | 4.067 | 38.2 | WC|S | WSC 62.0% | 6.8 | 9.5 | 9.5 | 62.0 | 0.0 | 12.2 | 0.291 | 0.418 | 0.291 | 0.582 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XNOR | 0.8 | 0.858 | 0.773 | 0.807 | 0.21415 | 3.273 | 42.1 | WSC | WSC 85.8% | 0.0 | 7.1 | 7.1 | 85.8 | 0.0 | 0.0 | 0.273 | 0.453 | 0.273 | 0.547 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | XNOR | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC | WSC 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | MAJORITY | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | MAJORITY | 0.2 | 0.787 | 0.500 | 0.500 | 0.15102 | 6.782 | 100.0 | WC|S | WSC 66.2% | 12.5 | 10.6 | 10.6 | 66.2 | 0.0 | 0.0 | 0.317 | 0.366 | 0.317 | 0.634 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | MAJORITY | 0.4 | 0.816 | 0.500 | 0.500 | 0.15752 | 9.695 | 100.0 | WC|S | WSC 68.5% | 13.1 | 9.2 | 9.2 | 68.5 | 0.0 | 0.0 | 0.301 | 0.398 | 0.301 | 0.602 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | MAJORITY | 0.6 | 0.843 | 0.500 | 0.500 | 0.12543 | 9.869 | 85.9 | WC|S | WSC 84.3% | 15.7 | 0.0 | 0.0 | 84.3 | 15.7 | 0.0 | 0.285 | 0.431 | 0.285 | 0.569 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | MAJORITY | 0.8 | 0.870 | 0.500 | 0.500 | 0.11884 | 8.951 | 83.4 | WC|S | WSC 87.0% | 13.0 | 0.0 | 0.0 | 87.0 | 13.0 | 0.0 | 0.268 | 0.463 | 0.268 | 0.537 |
| LITERACY_TO_ALGORITHMACY_COOPTATION | MAJORITY | 1.0 | 0.905 | 0.500 | 0.500 | 0.05550 | 13.602 | 9.5 | W|SC | none 65.5% | 0.0 | 4.8 | 4.8 | 25.0 | 0.0 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| LITERACY_TO_HYBRID_MEDIATION | AND | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_HYBRID_MEDIATION | AND | 0.2 | 0.759 | 0.433 | 0.418 | 0.14218 | 7.308 | 24.1 | WS|C | WSC 64.0% | 25.6 | 5.2 | 5.2 | 64.0 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| LITERACY_TO_HYBRID_MEDIATION | AND | 0.4 | 0.764 | 0.368 | 0.339 | 0.14445 | 7.000 | 23.6 | W|SC | WSC 65.1% | 26.4 | 4.2 | 4.2 | 65.1 | 0.0 | 0.0 | 0.335 | 0.330 | 0.335 | 0.670 |
| LITERACY_TO_HYBRID_MEDIATION | AND | 0.6 | 0.770 | 0.307 | 0.265 | 0.14808 | 6.689 | 23.0 | WS|C | WSC 66.7% | 26.7 | 3.3 | 3.3 | 66.7 | 0.0 | 0.0 | 0.336 | 0.327 | 0.336 | 0.673 |
| LITERACY_TO_HYBRID_MEDIATION | AND | 0.8 | 0.779 | 0.253 | 0.198 | 0.14014 | 6.387 | 22.1 | W|SC | WSC 68.8% | 26.3 | 2.4 | 2.4 | 68.8 | 0.0 | 0.0 | 0.338 | 0.324 | 0.338 | 0.676 |
| LITERACY_TO_HYBRID_MEDIATION | AND | 1.0 | 0.789 | 0.205 | 0.140 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| LITERACY_TO_HYBRID_MEDIATION | OR | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_HYBRID_MEDIATION | OR | 0.2 | 0.759 | 0.567 | 0.582 | 0.14218 | 7.401 | 24.1 | W|SC | WSC 64.0% | 25.6 | 5.2 | 5.2 | 64.0 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| LITERACY_TO_HYBRID_MEDIATION | OR | 0.4 | 0.764 | 0.632 | 0.661 | 0.14445 | 7.052 | 23.6 | W|SC | WSC 65.1% | 26.4 | 4.2 | 4.2 | 65.1 | 0.0 | 0.0 | 0.335 | 0.330 | 0.335 | 0.670 |
| LITERACY_TO_HYBRID_MEDIATION | OR | 0.6 | 0.770 | 0.693 | 0.735 | 0.14808 | 6.696 | 23.0 | WS|C | WSC 66.7% | 26.7 | 3.3 | 3.3 | 66.7 | 0.0 | 0.0 | 0.336 | 0.327 | 0.336 | 0.673 |
| LITERACY_TO_HYBRID_MEDIATION | OR | 0.8 | 0.779 | 0.747 | 0.802 | 0.14014 | 6.348 | 22.1 | WS|C | WSC 68.8% | 26.3 | 2.4 | 2.4 | 68.8 | 0.0 | 0.0 | 0.338 | 0.324 | 0.338 | 0.676 |
| LITERACY_TO_HYBRID_MEDIATION | OR | 1.0 | 0.789 | 0.795 | 0.860 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| LITERACY_TO_HYBRID_MEDIATION | XOR | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_HYBRID_MEDIATION | XOR | 0.2 | 0.726 | 0.419 | 0.401 | 0.13207 | 6.564 | 27.4 | WS|C | WSC 55.8% | 30.2 | 7.0 | 7.0 | 55.8 | 0.0 | 0.0 | 0.335 | 0.329 | 0.335 | 0.671 |
| LITERACY_TO_HYBRID_MEDIATION | XOR | 0.4 | 0.711 | 0.389 | 0.364 | 0.09779 | 7.436 | 42.7 | WC | WC 61.7% | 61.7 | 0.0 | 0.0 | 38.3 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| LITERACY_TO_HYBRID_MEDIATION | XOR | 0.6 | 0.702 | 0.373 | 0.345 | 0.08635 | 7.458 | 26.2 | WC|S | WC 46.5% | 46.5 | 7.3 | 7.3 | 38.9 | 0.0 | 0.0 | 0.328 | 0.343 | 0.328 | 0.657 |
| LITERACY_TO_HYBRID_MEDIATION | XOR | 0.8 | 0.696 | 0.365 | 0.335 | 0.08695 | 7.968 | 39.6 | WC | WC 45.8% | 45.8 | 7.5 | 7.5 | 39.2 | 0.0 | 0.0 | 0.322 | 0.355 | 0.322 | 0.645 |
| LITERACY_TO_HYBRID_MEDIATION | XOR | 1.0 | 0.691 | 0.359 | 0.328 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.0 | 0.0 | 0.317 | 0.365 | 0.317 | 0.634 |
| LITERACY_TO_HYBRID_MEDIATION | XNOR | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_HYBRID_MEDIATION | XNOR | 0.2 | 0.726 | 0.581 | 0.599 | 0.13207 | 6.711 | 27.4 | W|SC | WSC 55.8% | 30.2 | 7.0 | 7.0 | 55.8 | 0.0 | 0.0 | 0.335 | 0.329 | 0.335 | 0.671 |
| LITERACY_TO_HYBRID_MEDIATION | XNOR | 0.4 | 0.711 | 0.611 | 0.636 | 0.09779 | 7.588 | 42.7 | WC | WC 61.7% | 61.7 | 0.0 | 0.0 | 38.3 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| LITERACY_TO_HYBRID_MEDIATION | XNOR | 0.6 | 0.702 | 0.627 | 0.655 | 0.08635 | 7.471 | 26.2 | WC|S | WC 46.5% | 46.5 | 7.3 | 7.3 | 38.9 | 0.0 | 0.0 | 0.328 | 0.343 | 0.328 | 0.657 |
| LITERACY_TO_HYBRID_MEDIATION | XNOR | 0.8 | 0.696 | 0.635 | 0.665 | 0.08695 | 7.984 | 39.6 | WC | WC 45.8% | 45.8 | 7.5 | 7.5 | 39.2 | 0.0 | 0.0 | 0.322 | 0.355 | 0.322 | 0.645 |
| LITERACY_TO_HYBRID_MEDIATION | XNOR | 1.0 | 0.691 | 0.641 | 0.672 | 0.08721 | 8.136 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.0 | 0.0 | 0.317 | 0.365 | 0.317 | 0.634 |
| LITERACY_TO_HYBRID_MEDIATION | MAJORITY | 0.0 | 0.758 | 0.500 | 0.500 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LITERACY_TO_HYBRID_MEDIATION | MAJORITY | 0.2 | 0.768 | 0.500 | 0.500 | 0.14672 | 7.914 | 33.9 | WS|C | WSC 66.1% | 33.9 | 0.0 | 0.0 | 66.1 | 23.2 | 0.0 | 0.327 | 0.346 | 0.327 | 0.654 |
| LITERACY_TO_HYBRID_MEDIATION | MAJORITY | 0.4 | 0.777 | 0.500 | 0.500 | 0.15164 | 13.380 | 31.7 | WC|S | WSC 68.3% | 31.7 | 0.0 | 0.0 | 68.3 | 22.3 | 0.0 | 0.321 | 0.358 | 0.321 | 0.642 |
| LITERACY_TO_HYBRID_MEDIATION | MAJORITY | 0.6 | 0.785 | 0.500 | 0.500 | 0.15618 | 14.795 | 100.0 | WC|S | WSC 70.4% | 29.6 | 0.0 | 0.0 | 70.4 | 21.5 | 0.0 | 0.315 | 0.370 | 0.315 | 0.630 |
| LITERACY_TO_HYBRID_MEDIATION | MAJORITY | 0.8 | 0.793 | 0.500 | 0.500 | 0.14752 | 14.740 | 27.7 | WC | WSC 72.3% | 27.7 | 0.0 | 0.0 | 72.3 | 20.7 | 0.0 | 0.310 | 0.381 | 0.310 | 0.619 |
| LITERACY_TO_HYBRID_MEDIATION | MAJORITY | 1.0 | 0.800 | 0.500 | 0.500 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 20.0 | 0.0 | 0.304 | 0.391 | 0.304 | 0.609 |
