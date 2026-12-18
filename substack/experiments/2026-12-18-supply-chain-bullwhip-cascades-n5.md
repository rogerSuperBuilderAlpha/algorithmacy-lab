# Adding a direct shortcut to a supply chain hollows out the middle tiers without uniting the whole chain

*Study: [`org_frontier/studies/supply_chain_bullwhip_cascades_n5/`](../../org_frontier/studies/supply_chain_bullwhip_cascades_n5/)*

Modern supply chains sit between two familiar promises. The first is the shared demand-forecast platform: give the retailer, distributor, and manufacturer the same live view of consumer demand, and the whole chain should act as one coordinated unit. The second is direct-to-consumer disintermediation: connect the consumer straight to the manufacturer, and cut out the lag in the middle.

We tested both promises in a five-node exact Integrated Information Theory (IIT 4.0) model of a supply chain: Consumer (`C`), Retailer (`R`), Distributor (`D`), Manufacturer (`M`), and Shared Demand-Forecast Platform (`F`). We compared four architectures — a plain bidirectional `Serial_Chain` (with `F` decoupled), `Platform_Broadcast` (`F` reads `C` and broadcasts to `R, D, M`), `Closed_Loop_Platform` (`F` exchanges signals bidirectionally with all four tiers), and `Bypass_Direct` (`Platform_Broadcast` plus a direct `C <-> M` shortcut) — across five platform coupling strengths ($\beta \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$), three ordering rules (`AND`, `XOR`, `MAJ`), and two noise levels ($\varepsilon \in \{0.05, 0.15\}$). Every control passed: decoupling `F` gave exact `0.000000`, removing fulfillment feedback (a one-way open chain) gave exact `0.000000` across all 2,496 subset checks, and relabeling the nodes preserved every positive whole-chain score to within `9.44e-16`.

All five of our pre-registered organizational predictions were refuted — and the refutations tell a cleaner story than our guesses did.

### 1. Full platform coupling kills majority-rule integration

Under strict consensus (`AND`) and mismatch-sensitive (`XOR`) rules, cranking up platform coupling $\beta$ from `0` to `1` raised five-node integration monotonically in all six topology-rule pairs. Under inclusive majority (`MAJ`), the opposite happened: in `Platform_Broadcast|MAJ` and `Bypass_Direct|MAJ`, partial coupling ($\beta = 0.75$) sustained positive five-node integration (`0.053099` and `0.006101` bits), whereas full coupling ($\beta = 1.0$) collapsed five-node integration to **exact zero**. When every tier treats a single surge signal as enough to over-order, turning the platform all the way up saturates the chain and destroys whole-system irreducibility.

### 2. Direct `C <-> M` shortcuts hollow out the middle without uniting the chain

We predicted that adding a direct `C <-> M` link (`Bypass_Direct` vs. `Platform_Broadcast` at $\beta = 1.0, \varepsilon = 0.05$ across all 32 states) would boost five-node integration by at least 20%. Instead, mean five-node integration **fell by 5.20%** (`0.139420` vs. `0.147067` bits). Yet the disintermediation half of our prediction came through starkly: whenever the five-node whole failed to win the complex census, middle-tier (`R` or `D`) membership dropped from **100.0% (55/55)** in `Platform_Broadcast` to **82.76% (24/29)** in `Bypass_Direct`, while direct `{C, M}` shortcut complexes jumped from **0.0% (0/55)** to **41.38% (12/29)**. Bypassing the middle tiers does not make the whole supply chain more integrated; it splits off a `{C, M}` core and leaves the middle behind.

### 3. Closing the platform loop locks `F` into the winning complex — even when sub-triads beat the whole

In `AND` and `MAJ`, `Closed_Loop_Platform` achieved the highest mean five-node integration (`0.121205` and `0.045852` bits), including a `3.8785`-bit spike on the all-surge state `11111` under `AND`. Even there, however, the five-node chain never won the full 26-subset complex census (**0.0% unique 5-node wins**): on `11111`, three overlapping triads (`CRF`, `RDF`, and `DMF`) tied at `4.600235` bits and outscored the whole chain. Under `XOR`, `Closed_Loop_Platform` and `Platform_Broadcast` tied at `0.414413` bits and `50.0%` (`16/32`) unique five-node wins — but closing the loop put the platform `F` inside **100% (32/32)** of winning complexes (`CRDMF: 16, RDF: 16`), compared to **50% (16/32)** under one-way broadcast (`CRDMF: 16, CR: 16`).

### 4. Strict consensus beats inclusive bullwhip by 8.9×, and noise hits `AND` hardest

Across all coupled grid cells ($\beta > 0$, both noise levels), mean five-node integration ordered `XOR (0.254383) > AND (0.117201) > MAJ (0.013173)`. Raising channel noise from $\varepsilon = 0.05$ to $\varepsilon = 0.15$ cut overall integration by **45.81%** (`0.166357 -> 0.090147`), hitting `AND` hardest (**-53.69%**), followed by `XOR` (**-42.14%**) and `MAJ` (**-40.97%**).

### 5. What this five-node run caught in PyPhi 4.0

Following our standing PyPhi audit rule, running 10,752+ exact five-node and subset `sia` evaluations surfaced four reproducible upstream issues in PyPhi 4.0 (all logged in `results/pyphi_audit.json`):
- Omitting `cm` (`pyphi/network.py:58–75`) defaulted to an all-ones matrix, causing a **127.89× slowdown** and **35/96 spurious negative `sia.phi` states** (worst `-0.657839`) on decoupled-`F` networks where exact $\Phi_5 = 0$.
- Negative `sia.phi` appeared on **29.69% (228/768)** of five-node grid states and broke node-relabeling invariance on **26/29 (89.7%)** negative states by up to **`1.000164` bits**, while all 27 positive states stayed invariant to `<= 9.44e-16`.
- `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578–582`) returned `NullPhiStructure` (no `.node_indices`) on **33.3% (16/48)** of calls and silently dropped tied winning complexes (e.g., returning only `DMF` when `CRF | RDF | DMF` tied at `4.600235` bits).
- A `1e-6` ghost coupling edge (`pyphi/tpm.py:446–476`) triggered a **753.82× slowdown** via exact `!=` in `infer_edge()` and returned spurious negative `sia.phi` of `-0.220897` bits even at `PRECISION = 13`.
