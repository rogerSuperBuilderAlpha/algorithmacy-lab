# Give an Algorithm 50% of the Vote, and All Three Humans Disappear From the System

When three human stakeholders share a decision with an algorithmic proposer, how should the humans vote? Should one human be able to veto the algorithm (1-of-3 `OR`), should they use a 2-of-3 majority (`MAJ`), should they require 3-of-3 unanimity (`AND`), or should every single human vote flip the outcome (3-input parity `XOR`)?

We tested all four rules in an exact 5-node Integrated Information Theory (IIT 4.0) study—three humans `(H1, H2, H3)`, an algorithmic proposer `A`, and a binding institutional outcome `O`—across **84 five-node networks** and **60,770 exact `pyphi.new_big_phi.sia()` calculations** ([`org_frontier/studies/collective_quorum_veto_threshold_n5/`](../../org_frontier/studies/collective_quorum_veto_threshold_n5/)).

The headline result was sharper than we predicted: **by the time the algorithm holds just 50% of the decision weight (`a = 0.50`), all three humans are expelled from the winning integrated complex 100% of the time—under every single voting rule.**

---

## Why 50/50 Shared Authority Expels Every Human

In our model, the outcome `O` blends the algorithm's proposal `A` (weight `a`) with the human quorum aggregate `Q(H1, H2, H3)` (weight `1 - a`), while all four agents observe the outcome `O` on the next step (with symmetric bit-flip noise `eps = 0.05`).

Before running the experiment, we predicted that a high-synergy parity quorum (`PARITY_XOR`) would keep humans inside the winning complex at `a = 0.50`. It did not.

At `a = 0.50` and `a = 0.75`, the 2-node algorithm-outcome loop `{A, O}` uniquely won **32 out of 32 states (100%)** across `k1_OR`, `k2_MAJ`, `k3_AND`, and `PARITY_XOR`. Per-human inclusion dropped to **0.0%** everywhere.

The structural reason is simple: the algorithm `A` has a **direct 1-to-1 channel** to `O`, while the three humans have to share the other half of the weight through a 3-input voting bottleneck. At `a = 0.50`, the 2-node algorithmic loop integrates `0.299` to `0.316` bits of `Phi`, while the 5-node whole system integrates at most `0.0058` bits. The tight dyad beats the diffuse committee in every state.

---

## What Happens When Humans Still Hold 75% of the Weight (`a = 0.25`)?

At `a = 0.25` (75% human quorum weight, 25% algorithmic weight), the four voting rules split into a striking trade-off between **staying in the room at all** and **acting as a unified group**:

- **2-of-3 Majority (`k2_MAJ`):** Keeps *at least one* human in the winning complex **85.7% of the time** (`{A, O}` wins only 4 of 28 positive-`Phi` states)—the highest any-human inclusion of any rule. **The catch:** its 4-node human quorum `Phi_4` and 5-node whole-system `Phi_5` are both **0.000000 bits everywhere**. Because any 2-of-3 majority state has a redundant voter who can be cut without changing `O`, majority rule never integrates the committee as a whole; it survives only as fractured 2-node `{H_j, O}` pairs.
- **Unilateral Veto (`k1_OR`) and Unanimity (`k3_AND`):** Exact mathematical twins by De Morgan duality (`0/4,160` clamped `Phi` differences). At `a = 0.25`, they keep at least one human in the complex **50.0% of the time** (22.2% per human) and achieve small positive whole-system `Phi_5` (`0.001367` bits; `0.004325` bits at `a = 0.50`).
- **Contrastive Parity (`PARITY_XOR`):** Achieves the highest whole-system `Phi_5` (`0.002237` bits main-grid mean; `0.005788` bits at `a = 0.50`) and the highest *per-human* inclusion at `a = 0.25` (**40.0%**), because whenever humans win, **all three win together** as the intact 4-node complex `{H1, H2, H3, O}` (8/20 states). Yet `{A, O}` still wins the other 12/20 states.

Even at pure human governance (`a = 0.0`), `k1_OR` and `k3_AND` beat `PARITY_XOR` on average 4-node `Phi_4` (`0.116335` vs `0.054973` bits), while `k2_MAJ` sits at `0.000000`—yet `PARITY_XOR` is the **only** rule where all three humans stay unified on 100% (8/8) of positive-`Phi` states.

---

## Noise Can Wake Up a Deadlocked Majority

Across 12 noise curves (`eps` from `0.0` to `0.50`), 9 decayed smoothly to zero, but 3 jumped upward when we added 1% noise (`eps = 0.01`):

- Under pure-human 2-of-3 majority (`k2_MAJ, a = 0.0`), deterministic feedback locks the group into unanimous states where no single voter is pivotal, giving **0.000000 bits**. Adding `1%` noise unlocks 2-to-1 split states and jumps winning `Phi` to **0.203860 bits**.
- At `a = 0.50`, `k1_OR` and `k3_AND` similarly rise from `0.350717` bits at `eps = 0.0` to `0.360414` bits at `eps = 0.01`.

---

## What This Run Caught in PyPhi 4.0

Running exact `n = 5` sweeps also surfaced **8 of 10** upstream PyPhi 4.0 software defects (with `0/77` library files modified on disk):

- Passing `cm=None` to `pyphi.Network` on `n = 5` caused a **134.97× slowdown** (`0.0086 s -> 1.1541 s`) and **0.283731 bits of `Phi` drift**.
- Calling `ExplicitTPM(tpm_2d).conditionally_independent()` on a valid `(32, 5)` state-by-node TPM **crashed** with a shape-broadcast `ValueError` at `pyphi/tpm.py:341`.
- `_cut_matrices(5, symmetric=True)` at `pyphi/partition.py:721` returned **992 / 1,023 (96.97%) asymmetric matrices**.
- Raw `sia.phi` went negative on **4,649 / 60,770 calls (7.65%)** down to `-4.307221` bits, with **781 / 3,328** raw node-relabeling asymmetries (up to `0.729214` bits) and **275 / 4,160** raw De Morgan violations (up to `0.766405` bits), though clamping `max(0, phi)` eliminated all clamped discrepancies (`0/3,328` and `0/4,160`).

Every number, script, and JSON artifact is in [`org_frontier/studies/collective_quorum_veto_threshold_n5/`](../../org_frontier/studies/collective_quorum_veto_threshold_n5/).
