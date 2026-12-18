# Privacy gates trap federated learning inside the aggregator—and peer validation makes hospitals bypass it

**Date**: 2026-12-18  
**Study**: [`org_frontier/studies/federated_learning_consortium_n5/`](../../org_frontier/studies/federated_learning_consortium_n5/)  
**Method**: Exact IIT 4.0 (`pyphi.new_big_phi.sia`, pinned PyPhi 4.0 commit `b78d0e342`, 39 systems, 10,176 exact `sia` evaluations)

---

Cross-institutional federated learning promises a five-party coordination loop: two hospitals (`H1`, `H2`) train locally, send updates to a central aggregator (`A`), stay within a differential-privacy accountant's budget (`P`), and serve a downstream clinical user (`U`). On paper, all five nodes belong to one integrated consortium.

We tested whether that five-node consortium actually integrates as a single causal whole under exact IIT 4.0—and whether adding peer cross-silo and clinical user validation (`v`) can rescue integration when differential-privacy clipping (`dp`) tightens.

## What we ran

We swept privacy/clipping bottleneck strength $dp \in \{0.0, 0.25, 0.50, 1.0\}$ against peer cross-silo and user-validation feedback $v \in \{0.0, 0.50, 1.0\}$ across three update rules (`AND`, `XOR`, `MAJ`) at baseline channel noise $\varepsilon = 0.05$ (36 core systems), plus 3 high-noise collapse controls at $\varepsilon = 0.50$. All 36 core systems are strictly mirror-symmetric under swapping the two hospitals ($H_1 \leftrightarrow H_2$).

## Three core findings

### 1. Privacy bottlenecks trap causal integration inside the aggregator–accountant pair `{A, P}`
Without peer/user validation ($v = 0.0$), downstream users `U` have **0.0%** inclusion across all 12 systems (Control C1 passed). As privacy clipping rises from $dp = 0.25$ to $dp = 0.50$, internal capture inside `{A, P}` or `{H1, H2, A}` accounts for **85.71%** (`12/14`) of positive-$\Phi$ states on `AND`, **100.0%** (`50/50`) on `XOR`, and **93.33%** (`56/60`) on `MAJ` (**H2 supported**). At full clipping ($dp = 1.0, v = 0.0$), **100%** of positive-$\Phi$ states collapse into the two-node aggregator–accountant dyad `{A, P}` (`AND 8/8`, `XOR 16/16`, `MAJ 24/24`), leaving `H1`, `H2`, and `U` at **0.0%** inclusion (**H1 supported**).

### 2. Peer and user validation never unlocks a 5-node consortium—it creates a peer-hospital bypass
We predicted (**H3**) that turning on peer cross-silo and clinical user validation ($v \in \{0.50, 1.0\}$) at intermediate clipping ($dp \in \{0.25, 0.50\}$) would unlock 5-node `{H1, H2, A, P, U}` maximal-complex wins. **H3 was cleanly refuted**: across all 1,152 core system-states, the 5-node consortium won **0** states—not a single unique or tied win on `AND`, `XOR`, or `MAJ`.

Why? Because raising $v$ does generate small positive $\Phi_5$ on `XOR` (mean `0.017943` bits) and `AND` (mean `0.013662` bits), but it simultaneously creates a much tighter **peer hospital dyad `{H1, H2}`** that outcompetes the full consortium. At $(dp = 0.50, v = 1.0)$, `{H1, H2}` captures **32/32** states on `XOR` (mean $\Phi = 1.402154$ bits), **13/30** on `MAJ`, and **8/18** on `AND`. Downstream users `U` only enter winning complexes through intermediate 3- and 4-node subsets (`MAJ` reaches `8.59%` mean `U` inclusion across the 4 interior cells, edging out `XOR` at `7.81%` and `AND` at `0.00%`—refuting **H4**'s claim that `XOR` would dominate both $\Phi_5$ and `U` inclusion).

### 3. A 0.70-bit hospital-swap symmetry bug in PyPhi 4.0
Because every network in the grid is bit-for-bit symmetric under $H_1 \leftrightarrow H_2$, swapping `H1` and `H2` should leave $\Phi$ unchanged. Instead, PyPhi 4.0 violated positive-$\Phi$ mirror symmetry on **16 of 893** untied positive pairs (**98.21%**, refuting **H5**'s 99% threshold)—and all 16 were sign flips across zero of **0.699275 bits**! On `XOR` at $(dp = 0.0, v = 0.50)$, the 2-node subset `{H1, H2}` returned `-0.268026` bits in state `(1,0,0,0,0)` and `+0.431248` bits in its exact mirror `(0,1,0,0,0)`.

Our mandatory PyPhi 4.0 audit (`results/pyphi_audit.json`, **H6 supported**) reproduced 5 upstream issues in total: that 0.70-bit symmetry sign flip plus `327/1,445` negative-$Phi$ symmetry breaks (`pyphi/subsystem.py:977`), a **77.94×** slowdown from `Network(tpm, cm=None)` defaulting to a dense all-ones matrix (`pyphi/network.py:58`), a **625.70×** ghost-edge slowdown from `infer_edge()` using exact `!=` (`pyphi/tpm.py:446`), 2D `ExplicitTPM.conditionally_independent()` crashing and `config.override(PROGRESS_BARS=False)` firing a spurious warning, and an unreachable `partitions == "GENERAL"` branch at `pyphi/new_big_phi/__init__.py:352`.

## Bottom line

Adding a privacy gate to federated learning does not merely attenuate signal—it shifts the system's causal core into the `{A, P}` compliance loop. Adding peer cross-silo validation does not glue all five parties together either; it lets the hospitals form a direct `{H1, H2}` loop that bypasses both the aggregator–accountant stack and the downstream clinical user.
