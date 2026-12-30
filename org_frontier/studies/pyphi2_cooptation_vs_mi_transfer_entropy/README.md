# IIT 4.0 phi_s vs Mutual Information and Transfer Entropy (n = 6 Four-Mode Cooptation)

Compares exact IIT 4.0 (`IIT_4_0_2026`) system integrated information (`phi_s`) and `macro.complexes()` against exact stationary information-theoretic metrics — time-lagged mutual information `I(X_t; X_{t+1})`, multi-information / total correlation `TC(X_t)`, tier-to-tier transfer entropy `TE(C -> W)` and `TE(W -> C)`, and pairwise transfer entropy — on the Round 43 6-unit four-mode cooptation networks and coercive-to-deliberative blends (`w in [0, 0.25, 0.50, 0.75, 1.0]`).

## Key Results (Double Dissociation)

1. **Coercive Threat and Blackmail score high on MI, TC, and TE while `phi_s = 0.000000`:**
   - `pure_threat`: `phi_s = 0.000000`, macro collapses onto controllers `[[0, 1]]`, yet `I(X_t; X_{t+1}) = 1.980142` bits (1.57x `pure_inspiration`), `TC = 1.729551` bits (142.8x `pure_reason`), and `TE(C -> W) = 0.222392` bits vs `TE(W -> C) = 0.000000` (`asymmetry = +1.00`).
   - `pure_blackmail`: `phi_s = 0.000000`, macro collapses onto `[[0, 1]]`, yet `I(X_t; X_{t+1}) = 1.091597` bits, `TC = 0.717379` bits (59.2x `pure_reason`), and `TE(C -> W) = 0.245334` bits (highest `TE(C -> W)` of all four pure modes) vs `TE(W -> C) = 0.000000`.
2. **Deliberative Reason achieves the highest `phi_s` (`0.774987`) while appearing nearly invisible to TC and tier-to-tier TE:**
   - `pure_reason`: `TC = 0.012111` bits (143x below Threat, 277x below Inspiration's `3.355300` bits) and `TE(C -> W) = TE(W -> C) = 0.000000` bits, because synergistic parity cross-checking is invisible to marginal total correlation and bivariate/tier-to-tier transfer entropy.
3. **Coercive-to-deliberative blends (`w = 0.25, 0.50, 0.75`):** As deliberative weight `w` increases, `TC` and top-down `TE(C -> W)` drop sharply while whole-system `phi_s` turns positive and macro integration escapes controller-only capture.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_cooptation_vs_mi_transfer_entropy/study.py
```
