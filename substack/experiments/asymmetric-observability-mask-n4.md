# Asymmetric Omniscience Breaks Organizational Integration: Exact IIT-4.0 Results on Partial Observability

When an organization deploys an algorithmic intermediary, a common architecture emerges: the algorithm sees everything — human inputs, shared outcomes, and regulatory signals — while human operators and regulators see only a compressed summary or an algorithmic report. Intuition suggests that giving the algorithm full visibility should at least keep the core system tightly integrated, even if it sidelines the human and regulator.

Using exact Integrated Information Theory (IIT 4.0) via PyPhi on a four-node system — Human (`H`), Algorithm (`A`), Outcome (`O`), and Regulator (`R`) — we tested that intuition directly across **140 networks** and **24,640 exact `sia()` evaluations** spanning seven observability architectures, four update rules (`MAJ`, `OR`, `AND`, `XOR`), and five noise levels (`eps = 0.0` to `0.30`).

## 1. Symmetric Transparency Beats One-Sided Omniscience by 6.6× to 7.6×

Every comparison favored **symmetric observability** over one-sided algorithmic omniscience:

- Pooled across noisy regimes (`eps > 0`), full symmetric transparency (`sym_k3`, where all four nodes observe all three others) achieves a mean full-system integration of **`0.6314` bits** (`1.1327` bits at `eps = 0.05`).
- Masking the human and regulator down to two inputs (`asym_k2`) or a single summary input (`asym_k1_O`, `asym_k1_A`) while keeping `A` and `O` omniscient cuts full-system integration by **more than 85%**, down to **`0.0929–0.0953` bits** (`0.1498–0.1555` bits at `eps = 0.05`).
- Even when everyone has partial visibility (`sym_k2`, two inputs per node), symmetric partial observability (`0.0977` bits pooled; `0.1600` at `eps = 0.05`) still edges out asymmetric omniscience (`asym_k2`, `0.0929` pooled; `0.1498` at `eps = 0.05`).
- Most strikingly, a **symmetric one-input ring** (`sym_k1`, where each node observes one unique predecessor) achieves **`1.0820` bits** pooled (`1.5085` at `eps = 0.05`) and **100% full-system complex wins** (`320/320` states). Restricting only `H` and `R` to one input while giving `A` and `O` all three inputs (`asym_k1_O`, `asym_k1_A`) drops integration **9.4×** to `0.1149` bits and slashes full-system wins to **`5.6%`** (`18/320`).

## 2. Five Pre-Registered Predictions Failed — and Each Failure Taught Something Sharp

We pre-registered six falsifiable hypotheses before running a single PyPhi calculation. Only one (**H1**, symmetric transparency dominance) held. The five refutations expose how asymmetric masking actually works:

1. **Masking expels `H` and `R`, but doesn't make `A` omnipotent (H2 refuted):** Dropping `H` and `R` to one-input opacity cuts their average inclusion in the winning complex by **35.6 percentage points** (`50.3% → 14.7%`). Yet `A`'s inclusion does not stay above `75%` — it falls to `31.2%` (when `H, R` see `O`) or `49.4%` (when `H, R` see `A`), because **`50.6%`** of all states (`162/320`) collapse to zero integration altogether.
2. **Summary-only and AI-mediated opacity are mathematically identical here (H3 refuted):** Because `A` and `O` share the same 3-input visibility and rules, swapping `A ↔ O` is an exact graph isomorphism. Both `asym_k1_O` and `asym_k1_A` produce identical `Φ* = 0.2617` bits and `Φ_4 = 0.1149` bits.
3. **Restoring regulator visibility rescues the human too (H4 refuted):** Giving the regulator `R` full 3-input visibility while leaving `H` masked to `O` (`asym_H_masked_R_full`) boosts full-system `Φ_4` by **`+51.1%`** (`0.1149 → 0.1737` bits). We predicted `R` would out-include `H` by at least `15` points, but the gap was only **`+8.8` points** (`34.4%` vs. `25.6%`) because `R`'s visibility into `H` pulls `H` partially back into the winning complex (`17.5% → 25.6%`).
4. **Majority voting collapses under asymmetric masking (H5 refuted):** Across the asymmetric architectures, `AND` and `OR` match identically by bit-flip duality (`0.0789` bits each), `XOR` leads at `0.3147` bits, and `MAJ` drops to last place (`0.0435` bits) — hitting exact `0.0000` full-system `Φ_4` at `eps = 0.05` under `asym_k1_O` and `asym_k1_A`.
5. **A little noise rescues masked majority systems (H6 refuted):** Rather than decaying monotonically with noise, `9` architecture–rule pairs peak at `eps = 0.05` above deterministic `eps = 0.0`. On `asym_k1_O/A` under `MAJ`, deterministic unreachability crushes `Φ*` to `0.0346` bits, whereas `5%` noise unlocks all 16 states and lifts `Φ*` **12.9×** to `0.4448` bits.

## Takeaway

In an organization coordinated through an algorithmic intermediary, **asymmetric visibility is not a free lunch**. Concentrating full observability in the algorithm while compressing what humans and regulators see does not merely marginalize human oversight — it hollows out the causal integration of the entire four-node system. Restoring visibility to an independent regulator recovers half of the lost full-system integration and pulls the masked human back into the causal loop, while symmetric transparency remains the only regime that keeps the whole system integrated.

*Full code, pre-registered hypotheses, exact tables, controls (C1–C3), and the PyPhi 4.0 upstream defect audit (`8/9` defects reproduced, `0/77` PyPhi files modified) live in [`studies/asymmetric_observability_mask_n4/`](../../studies/asymmetric_observability_mask_n4/).*
