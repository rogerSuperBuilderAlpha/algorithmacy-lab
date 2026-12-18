# Pre-Registered Hypotheses: Precision Agriculture Sensor/Prescription Lock-In Triad (n = 4)

- **Study slug:** `algorithmic_crop_precision_agriculture_n4`
- **Branch:** `study/dec18-precision-ag-n4`
- **Pre-registration rule:** Committed and pushed as Commit 1 before any PyPhi 4.0 experiment is executed.
- **Engine:** Exact IIT 4.0 via `/workspace/obgs-venv/bin/python` (PyPhi pinned commit `b78d0e342`, `--jobs 2`, unused `graphillion` stub disclosed, `site-packages/pyphi/` unmodified and SHA-256 verified before/after).

## System Model

Four binary nodes represent an algorithmic precision-agriculture coordination system:
- `0: F` — Farmer (field execution & local observation)
- `1: G` — Agronomist / Extension Advisor
- `2: S` — Field Sensor & AI Prescription Platform
- `3: I` — Input / Seed Supplier

### Parameters
- `p ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`: closed-loop algorithmic prescription lock-in
- `o ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`: open-data farmer–agronomist override
- `rule ∈ {AND, XOR, MAJ}`: local gate family:
  - `rule1(x) = x`
  - `rule2(x, y)`: `AND = (x + y == 2)`, `XOR = (x + y) % 2`, `MAJ = (x + y >= 1)` (weak majority / OR, distinct from AND and XOR)
  - `rule3(x, y, z)`: `AND = (x + y + z == 3)`, `XOR = (x + y + z) % 2`, `MAJ = (x + y + z >= 2)` (strict 2-of-3 majority)
- `eps`: bit-flip noise (`eps = 0.05` for the 75-cell main grid; noise sweep `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`; deterministic anchors at `eps = 0.0`).

### Node Update Mixtures (pre-noise probability `q_i(state)`)
- `F`: `(1 - p)(1 - o) * rule3(G, S, I) + p(1 - o) * rule1(S) + o * rule3(G, S, F)`
- `G`: `(1 - p)(1 - o) * rule3(F, S, I) + p(1 - o) * rule2(S, G) + o * rule3(F, S, G)`
- `S`: `(1 - p(1 - 0.5*o)) * rule3(F, G, I) + p(1 - 0.5*o) * rule2(I, S)`
- `I`: `(1 - p) * rule3(F, G, S) + p * rule2(S, I)`

Post-noise transition probability: `P(X_i' = 1 | state) = eps + (1 - 2*eps) * q_i(state)`.
Connectivity matrix `cm[j, i] = 1` iff node `i` has nonzero mixture weight on a component depending on node `j` (for `eps < 0.5`).

### Controls
- **C1 (Decoupled Farmer):** Remove all edges into and out of `F` (`F` updates independently at `P(F'=1)=0.5`); verify `Φ_4 == 0` and `F` is excluded from every multi-node winning complex across all 16 states.
- **C2 (Node Relabeling Invariance):** Permute nodes by cyclic shift `(1, 2, 3, 0)` on positive states; verify whole-system `Φ_4` and winning-complex `Φ` values are invariant up to numerical tolerance `1e-6`, while logging any `maximal_complex()` tie-break winner flips under relabeling.
- **C3 (Maximum-Entropy Collapse):** At `eps = 0.50`, verify `Φ_4 == 0` and max subsystem `Φ == 0` across all 16 states for all three rules.

## Falsifiable Hypotheses

- **H1 (Closed-loop vendor–platform capture & farmer expulsion):** At `(p = 1.0, o = 0.0, eps = 0.05)`, the platform–supplier dyad `{S, I}` is the unique winning complex on `>= 75%` of positive states in every rule (`AND`, `XOR`, `MAJ`), AND Farmer (`F`) inclusion in winning complexes is `0.0%` in every rule.
- **H2 (Open-data override restores farmer inclusion without full 4-node re-integration):** At `(p = 1.0, o = 1.0, eps = 0.05)`, Farmer (`F`) inclusion in winning complexes reaches `>= 50%` of positive states in all three rules, while the full 4-node system `{F, G, S, I}` is the unique winning complex on `< 25%` of positive states in at least two of the three rules.
- **H3 (Rule ordering of whole-system integration):** Across the 75-cell main grid (`eps = 0.05`), mean clamped whole-system `Φ_4` strictly orders `XOR > MAJ > AND`.
- **H4 (Monotonic noise decay):** Across the noise sweep `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` at `(p = 0.0, o = 0.0)`, mean clamped `Φ_4` decreases monotonically with `eps` (`Φ_4(0.01) >= Φ_4(0.05) >= Φ_4(0.15) >= Φ_4(0.30) >= Φ_4(0.50) == 0.0`) with strict decay `Φ_4(0.01) > Φ_4(0.30)` in all three rules.
- **H5 (Agronomist retention exceeds Farmer retention at intermediate lock-in):** Across intermediate lock-in with no override (`p ∈ {0.25, 0.50, 0.75}, o = 0.0, eps = 0.05`), mean Agronomist (`G`) inclusion in winning complexes strictly exceeds mean Farmer (`F`) inclusion in at least two of the three rules.
- **H6 (PyPhi 4.0 upstream issue audit):** Exact IIT-4.0 execution and targeted diagnostic probes on this study's networks reproduce at least 5 distinct PyPhi 4.0 upstream bugs/ergonomics defects (each logged in `results/pyphi_audit.json` with `file:line` reference and minimal reproducer).
