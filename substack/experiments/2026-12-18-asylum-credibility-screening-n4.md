# When an Automated Screener Judges Asylum Credibility, Appellate Review Brings the Applicant Back — But Not Always the Whole System

*Study:* [`org_frontier/studies/algorithmic_border_asylum_credibility_screening_n4/`](../../org_frontier/studies/algorithmic_border_asylum_credibility_screening_n4/)

When a border asylum office moves from a human officer interviewing an applicant to an automated credibility and risk screener, what happens to the causal structure of the decision? Does adding an appellate board restore a genuinely integrated four-party institution, or does it split the system into competing pairs?

We tested this directly using exact Integrated Information Theory (IIT 4.0) across **135 four-node networks** (**23,760 exact `sia` calculations**) modeling four actors: Applicant (`P`), Asylum Officer (`O`), Automated Credibility/Risk Screener (`A`), and Appellate Board (`B`). We swept automated screening weight `a` from `0.0` to `1.0` and appellate/officer review authority `r` from `0.0` to `1.0` across three decision rules — conjunctive (`AND`), parity/synergistic (`XOR`), and threshold majority (`MAJ`) — at channel noise `eps = 0.05`, plus noise sweeps from `eps = 0.0` to `0.50`.

This model uses the same equations as the lab's tax audit selection study (`org_frontier/studies/algorithmic_tax_audit_selection_n4/`), with the four roles renamed. The numbers match that study once the roles are mapped; here we read them for asylum screening.

## 1. Full Automation Without Review Expels the Applicant Completely

Under the traditional human interview (`a = 0, r = 0`), the Applicant and Asylum Officer form the unique causal core `{P, O}` in **100%** of positive-`Phi` states across all three rules.

Turn automated screening to full weight without appellate review (`a = 1, r = 0`), and the center of gravity moves completely to the Officer–Screener loop `{O, A}`. Across `AND`, `XOR`, and `MAJ`, `{O, A}` uniquely wins **100%** of positive-`Phi` states, pushing Applicant `P` and Appellate Board `B` to **0.0%** inclusion and 4-node integration `Phi_4` to **0.000000 bits**. Along the no-review slice (`r = 0`), applicant inclusion declines monotonically in every rule as automation rises — gradually under `AND` (`100% -> 66.7% -> 66.7% -> 33.3% -> 0%`) and `MAJ` (`100% -> 71.4% -> 66.7% -> 42.9% -> 0%`), and as a sudden drop between `a = 0.50` and `a = 0.75` under `XOR` (`100% -> 100% -> 100% -> 0% -> 0%`).

## 2. Appellate Review Restores the Applicant — But Majority Voting Splits the Institution

Adding full appellate review under full automation (`a = 1, r = 1`) brings Applicant `P` back into the winning complex in all three rules: **100%** under `AND` and `XOR`, and **57.14%** under `MAJ`.

Yet the four parties rarely act as a single unified whole:
- Under **`XOR`** (where every actor's state changes the outcome), the full 4-node complex `{P, O, A, B}` reaches **0.436225 bits** of mean `Phi_4`, but uniquely wins only **50.0%** of states — splitting evenly with the applicant–board dyad `{P, B}` (50.0%).
- Under **`AND`**, mean `Phi_4` drops to **0.047140 bits** with **0.0%** unique 4-node wins (`{P, B}` uniquely wins 50.0% of the 2 positive-`Phi` states, and the other is a tie).
- Under **`MAJ`**, 4-node integration disappears completely (**0.000000 bits**). Instead of uniting oversight, majority voting splits the process into two separate pairs: the applicant–board loop `{P, B}` (**57.14%**) and the officer–screener loop `{O, A}` (**42.86%**).

The same weakness shows up without automation (`a = 0, r = 1`): `AND` and `XOR` form a **100%** unique `{P, O, B}` triad, while `MAJ` gives **0%** triad wins and splits three ways into pairs (`{O, B}`, `{P, B}`, `{P, O}` at 33.33% each). Across the whole 75-cell main grid, mean 4-node integration strictly orders **`XOR (0.041260) > AND (0.013050) > MAJ (0.000448)` bits**.

## 3. Noise Can Raise Integration in a Majority-Rule Appellate Triad

We expected noise to steadily reduce integration from `eps = 0.0` to `0.50`. Every anchor did fall to exactly **0.0 bits** at `eps = 0.50`, and 8 of 12 curves decreased steadily. But on the `(0, 1) MAJ` appellate triad, moderate noise *increased* integration — from `0.000000` at `eps = 0.0` to `0.137861` at `0.01`, `0.144067` at `0.05`, peaking at **0.147779 bits at `eps = 0.15`** before falling to zero. At `(1, 1)`, the deterministic `eps = 0.0` corners also had a lower 16-state mean `Phi` than `eps = 0.01`, because states that cannot be reached in a deterministic system carry zero `Phi`.

## 4. What We Found in PyPhi 4.0 Along the Way

Following our standing lab rule, we audited pinned PyPhi `b78d0e342` (all 77 files verified unmodified by pre/post SHA-256) during the run and logged **8 of 9** upstream defects plus a node-relabeling bug caught by Control C2:
- **Relabeling invariance break:** Reversing node order on `(1, 1, MAJ, eps = 0.05)` changed the clamped winning `Phi` by up to **0.869202 bits** on **6 of 16 states** (and caused 177 raw `sia.phi` asymmetries up to 0.959215 bits).
- **Negative `sia.phi`:** **4,020 of 23,760** exact `sia` calls returned negative values (down to **-4.153616 bits**).
- **Round-trip `infer_cm` corruption:** `sbn2sbs -> sbs2sbn` float drift (`<= 2.22e-16`) injected **166 false edges** across **60 of 75** networks.
- Plus a `cm=None` **14.09x** slowdown, `NullPhiStructure` missing `.node_indices` on 16/16 zero-`Phi` states, `maximal_complex()` returning 74/96 single-node results, `conditionally_independent()` raising `ValueError`, `StateUnreachableError` doubling its message when pickled, and `_cut_matrices(4, symmetric=True)` returning 32/63 asymmetric matrices. A `1e-9` ghost edge doubled the inferred edges (`4 -> 8`) but did not slow this run down.

Every number above reproduces directly from `org_frontier/studies/algorithmic_border_asylum_credibility_screening_n4/run.py`.
