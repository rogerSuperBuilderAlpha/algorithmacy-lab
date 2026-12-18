# When a platform enshittifies, exit doesn't heal it—users and businesses leave it behind

Cory Doctorow's account of *enshittification* has three familiar acts. First, a platform is good to its users. Second, it squeezes users to lock in business suppliers. Third, it squeezes both users and businesses to funnel rent into its own ad and extraction engine.

We built an exact four-party causal model to test whether that lifecycle shows up as a sharp structural phase transition in Integrated Information Theory (IIT 4.0)—and whether interoperability or credible exit can pull a degraded platform back together.

Our four nodes are **Users (`U`)**, **Business Suppliers (`B`)**, **Platform Core (`P`)**, and **Ad/Extraction Engine (`A`)**. Across **294** distinct configurations and **51,744** exact IIT 4.0 whole-system `sia` evaluations (testing all 16 states and all 11 subsets of size 2–4 across three coordination rules: `AND`, `MAJ`, and `XOR`), three clear findings emerged.

## 1. Monotone platforms are already split in Stage 1

We expected all three rule families to start Stage 1 (`u = 1.0, x = 0.0`) with the three-party core `{U, B, P}` winning at least 75% of positive states. That happened only under `XOR`, where `{U, B, P}` won **100.0%** of positive states (mean `Φ_4 = 0.6888` bits).

Under monotone rules, the three-party core was already fragile before extraction even began: `{U, B, P}` won only **14.3%** of positive states in `AND` and **25.0%** in `MAJ`, losing most states to two-party subgroups (modally `{B, P}`). Even when a platform is nominally "good to users," monotone coordination rules struggle to bind all three sides into a single irreducible whole.

## 2. Business capture and extractive closure are razor-sharp

Once the platform stops prioritizing users (`u = 0.0, x = 0.2`), **Stage-2 business capture** is immediate and total:
- The business–platform dyad `{B, P}` wins **66.7%** (`AND`), **83.3%** (`MAJ`), and **100.0%** (`XOR`) of positive states.
- **User `U` inclusion in the winning core drops to exactly 0.0% across all three rules.**

As extraction `x` rises along the lifecycle trajectory `τ ∈ [0, 1]`, the platform crosses a sharp **Stage-3 phase transition** where the extractive core `{P, A}` takes over more than half of positive states:
- **`AND` and `MAJ`:** crossover at `τ = 0.65` (`x = 0.58`).
- **`XOR`:** crossover at `τ = 0.70` (`x = 0.64`).
- At `τ = 1.0` (`x = 1.0`), `{P, A}` captures **100.0%** of positive states in all three rules, excluding both users and businesses completely.

## 3. Interoperability and credible exit *replace* the platform rather than *healing* it

What happens when we open direct user–business interoperability (`e ∈ [0, 1]`) in Stage 3 (`u = 0.0, x = 0.9`)? We tested two versions:

- **Structural interoperability only (`interop_only`):** Users and businesses gain a direct peer link `U ↔ B`, while the platform keeps extracting. Raising `e` from `0 → 1` lifts direct `{U, B}` wins from **0.0%** to **57.1% (`AND`)**, **85.7% (`MAJ`)**, and **66.7% (`XOR`)**, while `{U, B, P}` and `WHOLE_4` remain at **0.0%**. The world splits into two disconnected dyads: `{U, B}` coordinating directly and `{P, A}` spinning as an extractive husk.
- **Competitive exit discipline (`exit_disciplined`):** Credible exit also forces the platform to dial back extraction and restore user weight. We pre-registered that this would rebuild the three-party `{U, B, P}` core. **Our data refuted that.** While `{P, A}` extraction collapses from **66.7%–100.0%** down to **0.0%** and user inclusion rebounds to **100.0%**, multi-sided `{U, B, P}` never exceeds **7.7%** (`AND`, `e = 0.6`) and stays at **0.0%** for `MAJ` and `XOR` at `e ∈ {0.6, 0.8}`. Instead, direct peer coordination `{U, B}` wins **100.0%** at `e = 1.0` across all three rules.

In short: once extraction breaks the three-party core, credible exit does not restore the platform as an indispensable mediator—it disintermediates the platform in favor of direct user–business coordination.

## Bonus: A 0.88-bit positive-Φ symmetry bug caught in PyPhi 4.0

Running exact `U ↔ B` permutation checks across all 69 symmetric systems in our study also surfaced a critical upstream PyPhi 4.0 bug: on `MAJ` at `e = 1.0`, two bit-for-bit mirrored states of `{U, B}`—`(0, 1, 0, 0)` and `(1, 0, 0, 0)`—returned `+0.431248` and `-0.450465` bits (**`0.881713` bits apart**), flipping binary irreducibility. We also logged 10/10 silent tie-drops in `maximal_complex()` on disjoint `{U, B}` vs `{P, A}` ties and 15.8×–18.0× slowdowns from PyPhi's default all-ones connectivity matrix. All reproducers are recorded in `results/pyphi_audit.json`.

*Study code, pre-registered hypotheses, CSVs, and PyPhi audit:* [`org_frontier/studies/platform_enshittification_phase_transition_n4/`](../../org_frontier/studies/platform_enshittification_phase_transition_n4/)
