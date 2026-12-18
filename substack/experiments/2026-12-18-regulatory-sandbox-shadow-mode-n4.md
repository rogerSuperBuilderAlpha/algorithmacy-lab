# When Shadow Mode Stops Being Shadow Mode: Exact IIT 4.0 Results on Canary Rollouts and Regulatory Kill-Switches

Organizations rely on a simple promise when testing a new algorithm inside a regulatory sandbox: **in shadow mode, the algorithm only watches.** It reads live user and operator data, logs its outputs to a monitor or regulator, and touches nothing. Only when teams ramp up a canary rollout—routing a fraction `p` of live user traffic to the algorithm—should the algorithm become part of the active decision system.

We tested that promise directly using **Integrated Information Theory (IIT 4.0)** and **PyPhi** (`pyphi.new_big_phi.sia()`) on a four-party organizational model:

- **`U` (User / Subject):** routed with probability `1 - p` to the human operator `H` and probability `p` to the canary algorithm `A`.
- **`H` (Human Operator):** responds to `U`, and is gated by the regulator's kill-switch `R` at strength `k`.
- **`A` (Shadow / Canary Algorithm):** observes `(U, H)` at all times, and is also gated by `R` at strength `k`.
- **`R` (Regulator / Monitor):** audits all three operational parties `(U, H, A)`.

We evaluated **105 unique 4-node networks** across canary rollout `p in {0.0, 0.25, 0.50, 0.75, 1.0}`, kill-switch feedback `k in {0.0, 0.50, 1.0}`, three coordination rules (`AND`, `XOR`, `MAJ`), and six noise levels (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), totaling **19,053 exact `sia()` calls**.

---

## 1. Without a Kill-Switch, Shadow Mode Holds—Even at 25% Live Traffic

When regulatory logging is passive (`k = 0.0, eps = 0.05`), pure shadow mode (`p = 0.0`) behaves exactly as intended: the human–user dyad `{U, H}` is the unique winning complex on **16/16 states** across `AND`, `XOR`, and `MAJ` (`mean Phi_max = 1.671429` bits), with **`A = 0.0%`** and **`R = 0.0%`** (**H1 supported**).

More surprisingly, `A` remains at **0.0% inclusion even at 25% live canary traffic (`p = 0.25`)** across all three rules. The algorithm begins entering the winning complex at `p = 0.50` (`AND 40.6%`, `MAJ 37.5%`, `XOR 25.0%`), crosses above 50% at **`p* = 0.75`** (`XOR 100.0%`, `AND 66.7%`, `MAJ 66.7%`), and reaches **100.0%** at full rollout `p = 1.0` while passive regulator `R` stays at `0.0%` throughout (**H2 supported**).

---

## 2. A Regulator's Kill-Switch Can End Shadow Mode at `p = 0`

Now turn on the regulator's kill-switch (`k = 1.0, eps = 0.05`) while keeping live canary traffic at **zero (`p = 0.0`)**. The algorithm `A` still has zero direct causal effect on `U` or `H`. Yet because `R` monitors `A` and feeds its kill-switch back to `H` and `A`, the loop `A -> R -> H -> U -> A` closes through the regulator.

What happens depends sharply on the coordination rule (**H3 refuted** as a universal rule, confirmed under `XOR` and `MAJ`):

- **Under `XOR` (divergence monitoring):** `A` jumps from `0.0%` to **100.0% inclusion** even at `p = 0.0`, forming a unique 4-node complex `{U, H, A, R}` on 8/8 positive-`Phi` states (`mean Phi_4 = 0.436225` bits).
- **Under `MAJ`:** `A` crosses into the majority of winning complexes at **53.85%** (`R = 61.54%`), with `{A, R}` already winning 7/13 positive-`Phi` states.
- **Under `AND`:** `{U, H}` still holds 6/11 positive-`Phi` states, keeping `A` at **27.27%** (`R = 45.45%`).

In plain terms: **if a regulator acts on a shadow model's outputs to gate human operators, the shadow model is no longer merely watching—under divergence-based or majority rules, it is already inside the causal core of the organization before a single user is routed to it.**

---

## 3. At Full Rollout Plus Kill-Switch, the Algorithm and Regulator Expel Both Humans

Our biggest surprise arrived at full canary rollout with full kill-switch feedback (`p = 1.0, k = 1.0, eps = 0.05`). We pre-registered that `XOR` would integrate all four parties into `{U, H, A, R}` on at least 80% of positive-`Phi` states (**H4**).

Instead, **`{U, H, A, R}` won 0/16 states (0.0%) under `XOR`** (**H4 refuted**). Even though `XOR` had the highest 4-node integration (`mean Phi_4 = 0.754232` bits, and main-grid `mean Phi_4` strictly ordered `XOR 0.206293 > AND 0.031198 > MAJ 0.019866` bits), the two-node **Algorithm–Regulator loop `{A, R}`** integrated even more strongly (`mean Phi_max = 1.180736` bits), winning **16/16 states** and expelling both the User `U` (`0.0%`) and the Human Operator `H` (`0.0%`). Even under `AND` and `MAJ`, `{A, R}` became the single most frequent winning complex at `(1.0, 1.0)`.

When an algorithm replaces human actuation of users while a regulator tightly couples its kill-switch to that algorithm, **governance can collapse into an `{A, R}` compliance bubble that locks out both the people served and the operators overseeing them.**

---

## 4. Noise Sweep & PyPhi 4.0 Engineering Audit

- **Noise (`H5` refuted at `eps = 0.0`, monotonic for `eps >= 0.01`):** At `eps = 0.0`, deterministic dynamics render 12–15 of 16 states unreachable (`167` live `StateUnreachableError` states across 12 corner cells), depressing 16-state `mean Phi_max` below `eps = 0.01`. From `eps = 0.01` to `0.50`, all 12/12 curves decay strictly monotonically to `0.0`.
- **PyPhi 4.0 audit (`H6` supported, 8/9 reproduced):** Running exact IIT 4.0 on these networks reproduced 8 upstream PyPhi 4.0 defects without modifying a single byte of `site-packages/pyphi/` (77-file SHA-256 verified identical): negative raw `sia.phi` (`976/16,725`, min `-2.606495` bits), C2 raw relabeling asymmetries (`44/2,112`, max `0.819283` bits; `0` clamped), `Network(tpm, cm=None)` `22.12x` slowdown with `0.086043`-bit drift, `1e-9` ghost-edge sensitivity (`+3` edges, `8.47x` slowdown), `maximal_complex()` returning `NullPhiStructure` (`10/48` states, raising `AttributeError` on `.node_indices`), `ExplicitTPM.conditionally_independent()` crashing with a `ValueError` broadcast mismatch on valid 2D state-by-node TPMs (`pyphi/tpm.py:341`), live `StateUnreachableError` pickle-doubling across `ProcessPoolExecutor`, and `_cut_matrices(4, symmetric=True)` returning `32/63` asymmetric matrices.

---

*Full pre-registered hypotheses, exact code, and JSON results live in `org_frontier/studies/regulatory_sandbox_shadow_mode_n4/`.*
