# Non-Stationary Shock Transients, Spectral Mixing Times & `pyphi.dynamics` Trajectory Analysis

This foundations study analyzes exact discrete-time Markov shock propagation $p^{(t)} = p^{(0)} P^t$ ($t = 0, \dots, 25$), spectral gaps $1 - |\lambda_2|$, mixing times $\tau_{\mathrm{mix}} = -1/\ln|\lambda_2|$, and transient `TRUE_MACRO` overshoot across:
- **Family A ($n=3$, $\epsilon = 0.05$):** Oracy / Literacy / Algorithmacy canonical triads.
- **Family B ($n=5$, $\epsilon \in \{0.05, 0.10\}$):** Undoped, `AND`-doped, and `XOR`-doped majority rings.

It also audits PyPhi 2.0's `pyphi.dynamics` and `pyphi.analysis.analyze_trajectory` on real simulated organizational trajectories (uncovering 2 upstream PyPhi 2.0 bugs).

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
