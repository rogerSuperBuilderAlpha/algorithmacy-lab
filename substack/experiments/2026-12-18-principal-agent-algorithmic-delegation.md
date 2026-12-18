# Who Actually Runs the Loop? Auditing an Algorithm Can Expel the Boss

**Study:** [`org_frontier/studies/algorithmic_delegation_principal_agent_n4/`](../../org_frontier/studies/algorithmic_delegation_principal_agent_n4/)  
**Date:** 2026-12-18  

When an organization hands coordination between a manager (the **Principal**, `Pr`) and a worker (the **Agent**, `Ag`) over to an **Algorithm** (`Al`), the standard fix for accountability is to bolt on an **Audit Monitor** (`Mo`).

But *where* you wire the monitor changes who actually holds the system together.

In our latest exact Integrated Information Theory (IIT 4.0) study, we built a four-node delegation model (`Pr, Ag, Al, Mo`) and ran **53,504 exact `sia` evaluations** across **304 unique networks** (515 experimental cells) using PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`; note that `graphillion` on this host is a minimal stub unused by whole-system `sia`). We varied three things:
- **Agent incentives:** `Aligned`, `Misaligned` (hidden-action opposition), or `Gaming` (ignoring the Principal to optimize the algorithmic metric).
- **Audit wiring:** `OneWay_Passive_Audit` (`Mo` only watches), `TwoWay_Sanction_Audit` (`Mo` directly sanctions `Ag` and `Al`), or `Principal_Mediated_Audit` (`Mo` reports to `Pr`, who steers `Al`).
- **Delegation weight `d`**, **monitoring strength `m`**, **aggregation rule** (`AND`, `MAJ`, `XOR`), and **noise `ε`**.

All four pre-registered quantitative controls passed cleanly. Out of six pre-registered hypotheses, one was supported and five were informatively refuted—and the refutations point to one sharp governance lesson.

---

### 1. Passive auditing is causally invisible

Under `OneWay_Passive_Audit` (`Ag, Al → Mo` with no feedback), the monitor entered the winning irreducible complex on **0.00%** of positive states across all 54 active-monitoring cells, and 4-node integration `WHOLE_4` was exactly **`0.000000` bits** (**H1 supported**). A dashboard that only logs behavior without closing a causal loop is not part of the governing system.

### 2. Direct automated sanctioning expels the Principal—even when the worker is aligned

We expected `TwoWay_Sanction_Audit` (`Mo ↔ Ag, Al`) to lock onto a three-node `{Ag, Al, Mo}` enforcement triad. It went even further: it fractured down to a tight **2-node `{Al, Mo}` monitor–algorithm dyad** (dyads won **87.1%–91.5%** of positive states) and pushed the Principal out of the winning complex.

Under `TwoWay_Sanction_Audit` ($d \ge 0.5, m \ge 0.5$), Principal inclusion dropped to **27.9%** even when the agent was **`Aligned`**, and **19.8%** under **`Gaming`**. Even at peak `XOR` ($d = 1, m = 1$), 4-node `WHOLE_4` integration reached `0.7542` bits yet won **0.0%** of states.

### 3. Routing the audit *through* the Principal is the only way to integrate all four nodes—and it even recaptures metric gaming

Under `Principal_Mediated_Audit` (`Mo → Pr → Al`), pooled 4-node integration was **34.6% higher** (`0.114986` vs `0.085435` bits) and 4-node exclusion wins were **4.06× higher** (**9.16%** vs **2.26%**) than under `TwoWay_Sanction_Audit`.

More surprisingly, at full delegation and full monitoring ($d = 1.0, m = 1.0$, `XOR`), `Principal_Mediated_Audit` hit **`1.5085` bits** with **100.0%** 4-node `WHOLE_4` wins under **both `Aligned` and `Gaming`**. Our fine 5×5 $(d, m)$ sweep revealed a sharp phase transition under `Gaming`: as monitoring `m` rises from `0.25` to `0.50`, agent–algorithm capture (`{Ag, Al}`) spikes to **75%** and Principal inclusion falls to **25%**; then at `m = 0.75` and `m = 1.00`, the system snaps to **100% 4-node integration** and **0% capture**. Because the monitor reports to the Principal, the agent's attempt to game the algorithm ends up closing the full `Pr → Al → Ag → Mo → Pr` loop.

There is a catch, though: `Principal_Mediated_Audit` is also where **surveillance-without-agent (`{Pr, Al, Mo}`)** appears—winning **11.4%** of positive states under `Gaming` (and **20.0%** under `AND, d = 1, m = 1`), compared to **0.69%** under `TwoWay_Sanction_Audit`.

### 4. Hidden-action misalignment cuts whole-system integration nearly in half

When the agent actively opposes the Principal (`Misaligned`), pooled 4-node `WHOLE_4` integration drops by **46.22%** (`0.118355 → 0.063652` bits; **-66.1%** under `Principal_Mediated_Audit`). Noise decays top-complex integration monotonically in **12 / 12 (100%)** series, though dyadic subcomplexes at `d = 0.5, m = 0.5` retain ~35%–61% of their `Φ` even at 20% bit-flip noise (mean drop **50.92%** from `ε = 0.02` to `0.20`).

### 5. What this run surfaced for upstream PyPhi 4.0

Running 53,504 exact evaluations also logged nine concrete PyPhi 4.0 findings in `results/pyphi_audit.json`: **4,969 (9.29%)** negative `sia.phi` calls (down to **`-2.109045` bits**), **40** exact symmetry breaks on `Φ ≤ 0` (`0` on `Φ > 0`), **3,199 (5.98%)** `system_state` ties (including a `0.178641`-bit spread across tied pairs), **8 / 8 (100%)** `maximal_complex()` winner flips under `Pr ↔ Ag` swap on tied states, **14.91×–21.74×** slowdown from default `cm=None`, `StateUnreachableError` pickling corruption, and `ExplicitTPM.conditionally_independent()` crashing on valid 2D state-by-node TPMs.

---

**Bottom line:** If you want an algorithm and an auditor to stay accountable to human leadership, do not wire the auditor to sanction the algorithm directly—that creates a self-contained `{Al, Mo}` bureaucracy that locks the Principal out. Route the audit back through the Principal, and watch out for the middle ground (`m = 0.50`), where partial monitoring maximizes agent–algorithm capture before strong oversight closes the loop.
