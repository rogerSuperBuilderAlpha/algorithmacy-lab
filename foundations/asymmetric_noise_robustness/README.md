# Asymmetric Human vs Algorithmic Noise Robustness

**Study:** Wave 137 (PR #60)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 `main` (`929093f0`, `IIT_4_0_2026`).

## Question

Does a deterministic algorithm co-opt noisy humans, and does turning up algorithmic temperature (`ε_S`) reduce co-option?

## Model

Four canonical 3-node triads on `W` = 0, `S` = 1, `C` = 2:

- `LITERACY`: `W' = C∧S`, `S' = S`, `C' = W∧S` (passive medium baseline).
- `AND`, `XOR`, `MAJ`: `W' = S`, `C' = S`, `S' = f(W, C)`, with `MAJ = MAJ(W, S, C)`.

Noise is applied per node: `P(node' = 1) = 1 − ε` if the deterministic target is 1, otherwise `ε`. `ε_S ∈ {0.001, 0.01, 0.05, 0.15, 0.30}` is the noise on `S'` (algorithmic temperature). `ε_H ∈ {0.01, 0.05, 0.15, 0.30}` is the noise on `W'` and `C'` (human bounded rationality). 4 × 5 × 4 = 80 systems. The connectivity matrix is the exact minimal one inferred by flipping each input bit.

## Measurements

Per system: exact stationary `π`, `P_π(W=C)`; `E_π[φ_s]`, `E_π[Φ]`, `E_π[|D|]`, `E_π[|R|]`; strict and lenient `TRUE_MACRO` mass, `E_π[Δφ_s]`, dominant macro partition; exact `actual.account` shares `(α_W, α_S, α_C)`.

- Strict `TRUE_MACRO`: the maximal macro complex has a multi-node unit and `φ_macro > φ_micro + 1e-6`.
- Lenient `TRUE_MACRO`: strict, or a `TIED_UNRESOLVED` state whose best record is multi-node and above micro.
- Actual shares: each link's `α` is split equally among its mechanism nodes and weighted by stationary transition probability.

Run: 80 systems, 0 errors, 0 non-finite values, about 118 s.

## Files

- `FINDINGS.md`: full table and answers.
- `study.py`, `test_study.py`: summary and pytest checks.
- `results/summary.json`: all systems, question summaries, and audit.
- Source script: `scripts/wave137_asymmetric_noise_robustness.py` (sprint workspace); figure `fig81_asymmetric_noise_robustness.png`.
