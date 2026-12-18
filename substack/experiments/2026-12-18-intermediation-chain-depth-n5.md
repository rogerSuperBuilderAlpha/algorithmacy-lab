# Why Stacking Brokers Breaks a Chain—and Why Skipping One Broker Makes It Worse

*Exact IIT-4.0 experiments on 240 five-node intermediation chains (`org_frontier/studies/intermediation_chain_depth_n5/`)*

When two parties `A` and `B` cannot deal with each other directly, organizations and platforms stack intermediaries in between: `A <-> M1 <-> M2 <-> M3 <-> B`. A natural intuition is that if every link works in both directions, the whole five-party chain acts as one coordinated system—and if it feels sluggish, adding a shortcut between two middle brokers (`M1 <-> M3`) should tighten it up.

We tested that intuition across **240 exact five-node networks** using Integrated Information Theory 4.0 (via PyPhi 4.0, commit `b78d0e342`, `PRECISION = 13`, with a stub `graphillion` package disclosed). For every network, we computed exact whole-chain integration (`Φ_4`) and checked all 26 competing sub-groups of size 2 to 5 to see which group actually forms the dominant core.

## 1. By Five Nodes, a Linear Chain Almost Never Holds Together

When `A` and `B` talk directly (`L = 2`), they form the unique dominant core on **100%** of states under every rule and noise level we tested.

Stack three intermediaries between them (`L = 5`), and the whole chain almost completely dissolves into local pockets. Across all 12 symmetric five-node linear chains (four update rules × three noise levels), the full five-node chain is the unique dominant core on only **4 of 278 (1.44%)** active states—and all 4 happen in noiseless `XOR`. Add even 5% channel noise, and **0 of 206 (0.00%)** states keep the full five-node chain as the unique core. Instead, **93.5% (260 / 278)** of active states collapse onto local pairs or triples like `{A, M1}` or `{M3, B}`.

Peak whole-chain integration falls from `L = 2` to `L = 5` at 5% noise across all four rule classes:
- **Copy / average (`copy_maj`):** `1.6714 -> 0.2773` bits
- **Parity (`XOR`):** `1.6714 -> 0.4144` bits
- **Soft OR (`noisy_or`):** `1.6714 -> 0.9477` bits
- **Strict AND (`AND`):** `1.6714 -> 1.3839` bits

## 2. Weak Return Feedback Does Not Rescue a One-Way Chain

If messages flow mostly forward (`A -> M1 -> M2 -> M3 -> B`) with weak backward feedback `β_back`, cutting feedback to zero (`β_back = 0`) drops whole-chain integration to **0.0000** on **12 / 12** systems. Turning on 10% backward feedback (`β_back = 0.10`) barely moves the needle (`0.0132` to `0.0304` bits at 5% noise, **0 / 12** unique five-node cores), leaving the upstream `{A, M1}` pair in charge. Across all 12 rule-and-noise series, integration rises steadily with `β_back` (Spearman `ρ >= 0.80` in **12 / 12** series), with most of the jump happening only as feedback approaches full symmetry (`0.75 -> 1.0`).

## 3. Skip-Layer Broker Shortcuts Trap the Core Inside the Middle

What happens if you add a shortcut? We compared two ways to shorten the chain:
- **End-to-end bypass (`A <-> B`):** let the two endpoints talk directly, closing a five-node ring (`C_5`).
- **Skip-layer broker bypass (`M1 <-> M3`):** let the outer brokers bypass the middle broker `M2`.

The difference is stark:
- At matched weights (`γ ∈ {0.5, 1.0}`), **end-to-end bypass beats skip-layer bypass on 19 of 24 (79.2%)** comparisons.
- **Skip-layer bypass (`M1 <-> M3`) creates a 100% endpoint-exclusion trap.** At full weight (`γ = 1.0`), the full five-node chain is the unique core on **0 of 293 (0.00%)** active states. Every single active state (**293 / 293 = 100%**) is captured by a smaller group that leaves out `A`, `B`, or both—such as the broker pair `{M1, M3}` or the interior broker triangle `{M1, M2, M3}`.
- **End-to-end bypass (`A <-> B`) restores unique five-node cores on 60 of 283 (21.20%)** active states—and on **100% (48 / 48)** of active `XOR` states across all three noise levels. Even on a closed five-node ring, however, monotone rules (`AND`, `copy_maj`, `noisy_or`) still let local pairs outscore the whole ring on **187 / 283 (66.08%)** of active states, which refuted our pre-registered prediction that a closed ring would suppress endpoint exclusion below 25% across all rules.

## 4. Peak Score vs. System-Wide Reach

We expected parity (`XOR`) to hit the highest peak integration and collapse fastest under noise. The exact numbers showed the exact opposite—and separated two distinct kinds of integration:
- **Highest single-state peak (`ε = 0`):** `AND` reaches **4.0000 bits** on the five-node ring (and **2.0000** on the linear chain), ahead of `noisy_or` (**2.8572**), `XOR` (**1.0000**), and `copy_maj` (**0.6479**).
- **Best noise resilience and breadth:** As noise rises from 0% to 15% on the ring, `XOR` loses only **41.84%** of its peak integration—less than `copy_maj` (**46.01%**), `noisy_or` (**64.10%**), and `AND` (**69.23%**) — while keeping the full five-node ring as the unique core on **100%** of active states.

## 5. What We Found in PyPhi 4.0 Along the Way

Running 240 exact five-node chains also exposed five concrete upstream issues in PyPhi 4.0 (logged with reproducers in `results/pyphi_audit.json`):
- **Node-reversal asymmetry on negative `Φ`:** Positive `Φ_4` stayed invariant under `A <-> B` reversal (**0 / 153** mismatches, max diff `4.44e-16`), but PyPhi's early-stop on negative `sia.phi` broke reversal symmetry on **45 / 60 (75.0%)** symmetric five-node systems (up to **2.5912 bits** difference).
- **Silent tie-breaking in `maximal_complex()`:** Reversing `A <-> B` changed which tied subchain `maximal_complex()` returned on **24 / 60 (40.0%)** symmetric systems, and empty complexes returned `NullPhiStructure` without `.node_indices` on **73** calls.
- **Default all-ones connectivity slowdown:** Calling `pyphi.Network(tpm)` without an explicit sparse `cm` bypassed strong-connectivity short-circuiting, causing a **28.7×–41.2× slowdown** on decoupled and feedforward five-node chains.
- **Partition ordering & `infer_cm()`:** Pre-ordering `n = 5`'s 1,061 `SET_UNI/BI` partitions by ascending directed-cut TV halved median evaluations on `Φ <= 0` states (`4.0 -> 2.0`), and `ExplicitTPM.infer_cm()` still relies on exact floating-point `!=`.

*Study code, exact results, and PyPhi audit:* `org_frontier/studies/intermediation_chain_depth_n5/`
