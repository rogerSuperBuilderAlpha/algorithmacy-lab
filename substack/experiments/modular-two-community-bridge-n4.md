# Weak Ties Break Silos Before They Build a Whole—and an Algorithmic Broker Breaks Both

*Study: [`studies/modular_two_community_bridge_n4/`](../../studies/modular_two_community_bridge_n4/) | Exact IIT 4.0 (`n = 4`, 204 unique networks, 34,058 `sia()` calls)*

Network sociology has a famous story about bridges. Mark Granovetter argued that weak ties link otherwise isolated clusters; Ronald Burt argued that whoever spans a structural hole between two groups captures brokerage power. In platform-mediated organizations, that bridge is increasingly an algorithmic intermediary rather than a second human peer.

We tested both claims in an exact Integrated Information Theory (IIT 4.0) model of two tightly coupled dyads—Community 1 (`{H1, O1}`) and Community 2 (`{H2, O2}`)—linked by a tunable bridge strength `b` from `0` (isolated silos) to `1` (full cross-community coupling), across four update rules (`XOR`, `MAJ`, `AND`, `OR`) and three noise levels (`0.0`, `0.05`, `0.15`). We compared three bridge designs:

1. **Symmetric human bridge (`sym_human_bridge`):** `H1` and `H2` listen to each other equally at strength `b`.
2. **Budget-matched algorithmic broker (`asym_broker_hub`):** An algorithmic broker `A` replaces `H2`, ingests `H1` at full strength `b`, and splits its return influence—`b/2` back to `H1` and `b/2` directly onto `O1` (bypassing `H1`).
3. **One-way algorithmic extraction (`asym_broker_oneway`):** `A` ingests `H1` at strength `b` with zero return signal.

## 1. Weak ties erode local silos long before they unify the organization

We predicted (H2) that a symmetric bridge would smoothly unify the two silos into a single 4-node complex by `b <= 0.6`. **That hypothesis failed.**

Under `XOR` at `eps = 0.05`:
- At `b = 0.00`, each isolated 2-node silo has high intrinsic integration (`1.671429` bits), while whole-system integration is exact `0.000000`.
- Raising the bridge through the weak-tie zone (`b = 0.10` to `0.50`) **slashes** winning silo integration by **78.9%** (down to `0.353486` bits at `b = 0.50`), while whole-system `Phi_4` barely climbs to `0.039702` bits—with **0%** 4-node complex wins.
- Between `b = 0.50` and `b = 0.60`, the system's weakest cut (MIP) flips abruptly from severing the bridge (`100.0%` -> `6.25%` -> `0.0%`), and `Phi_4` surges `3.58x` (`0.039702` -> `0.142329` bits).
- Yet the full 4-node complex still loses almost every state until a razor-sharp cliff at full deterministic coupling **`b* = 1.00`**, where unique 4-node wins jump from `6.25%` (at `b = 0.90`) to **`100.0%`** (`Phi_4 = 0.754232` bits) and pairwise congruent 2-relations surge **5.21x** (`6.00 -> 31.25`).

Under non-synergistic rules, unification barely happens at all: at `b = 1.00`, `MAJ` unifies only **12.5%** of states (`Phi_4 = 0.188558`), while exact De Morgan duals `AND` and `OR` unify **0.0%** of states (`Phi_4 = 0.094279`). Across `b > 0`, whole-system integration obeys a strict synergy hierarchy (H3 supported): **`XOR (0.235229) > MAJ (0.086351) > OR (0.048210) = AND (0.048210)`** bits (`XOR` is `4.88x` `AND/OR`).

## 2. One-way extraction integrates nothing; asymmetric brokerage destroys the whole and flips into late capture

- **One-way extraction (`asym_broker_oneway`, H4 supported):** Whole-system `Phi_4 = 0.000000` across all 60 configurations and `0%` 4-node wins. Reading across a structural hole without reciprocal causal feedback never creates an integrated organization.
- **Asymmetric algorithmic broker (`asym_broker_hub`, H5 refuted—with a twist):** Splitting the broker's return signal across `H1` and `O1` collapses whole-system `Phi_4` in **all 4 rules** (`XOR -91.3%` to `0.020510`, `MAJ -97.6%` to `0.002070` and exact `0.000000` at `b = 1.00`, `AND/OR -55.5%` to `0.021472`) and yields **0.0%** 4-node wins everywhere.
- **Why H5 failed on pooled inclusion:** Averaged over all `b > 0`, human `H1` actually stayed in the winning complex *more* often than broker `A` (`59.05%` vs `41.79%`, `-17.27 pp`), because at weak-to-moderate `b` the broker's full intake from `H1` destabilizes its own community `{A, O2}`. **But at strong coupling (`b = 0.90–1.00`) on `XOR`, the balance flips violently:** `H1` and `O1` are both trapped in noisy 50/50 mixtures (`b/2 = 0.50`), Community 1's silo collapses by **95.3%** (`1.671429 -> 0.077784`), and broker `A` captures **93.75%** of winning complexes against `H1`'s **6.25%** (**`+87.50 pp`**).

## 3. Noise and upstream PyPhi findings

Raising channel noise from `eps = 0.05` to `0.15` cuts pooled `Phi_4` by **46.29%** (`0.122878 -> 0.065993` bits, H6 supported). All three controls (C1 disconnected zero, C2 community-swap invariance with `0/880` clamped asymmetries, C3 `0/77` PyPhi files modified) passed, while the study reproduced **8/8** upstream PyPhi 4.0 defects—including `5,151` negative raw `sia.phi` values (min `-2.0`), `176/880` raw relabeling asymmetries (max `0.741726` bits), and `3,606` live `StateUnreachableError`s with pickle message doubling.

---

*Reproduce fast locally (< 25 s):* `python studies/modular_two_community_bridge_n4/study.py --quick --jobs 2`

