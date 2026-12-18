# Statutory Fair Hearings Restore Claimant Standing Without Re-Integrating an Automated Welfare Bureaucracy

*2026-12-18 — Foundations Experiment (`algorithmic_welfare_benefits_eligibility_n4`)*

When a state agency delegates public-benefits eligibility to an automated scoring engine, administrative law relies on a specific safeguard: the **statutory fair hearing**. If the algorithm denies a claim, the claimant can appeal to an administrative law judge or audit board, which can review the record and remand the decision.

Does that safeguard actually re-integrate the agency into a unified human-and-algorithmic decision system? Or does it leave the bureaucracy split into competing fragments?

We tested this directly using exact Integrated Information Theory (IIT 4.0) via PyPhi on a 4-node model of public-benefits administration:
- **`C`** — Claimant / Citizen
- **`W`** — Human Caseworker
- **`E`** — Automated Eligibility Engine
- **`B`** — Appeals / Audit Board

Across **156 network configurations** and **25,909 exact `sia` evaluations** (sweeping automated delegation `d` from `0` to `1`, statutory fair-hearing coupling `h` from `0` to `1`, three combination rules `AND`, `XOR`, `MAJ`, five noise levels, deterministic anchors, and three passing controls), the numbers point to a clear structural result.

## 1. Without a Fair Hearing, Automation Expels Both Citizen and Caseworker

At full automated delegation with no fair-hearing coupling (`d = 1.0, h = 0.0, eps = 0.05`), **both the Claimant (`C`) and the Human Caseworker (`W`) drop to `0.0%` inclusion** in the winning causal complex across every logic rule (`AND`, `XOR`, and `MAJ`).

Instead, the Automated Eligibility Engine and Audit Board (`{E, B}`) capture **`100.0%` of positive states** (`4/4` in `AND`, `8/8` in `XOR`, `4/4` in `MAJ`). The citizen and caseworker become downstream recipients of automated notices with no reciprocal causal grip on the core loop. Our pre-registered hypothesis **H1** is supported.

## 2. Fair Hearings Bring the Claimant Back — But Never Re-Integrate All Four Nodes

Turning statutory fair-hearing coupling all the way up (`h = 1.0`) under full delegation (`d = 1.0`) makes all four nodes strongly connected and restores Claimant `C` inclusion from `0.0%` to **`100.0%` in `XOR` and `AND`** and **`62.5%` in `MAJ`** (**H2 supported**).

Yet our pre-registered **H3** — that full fair hearing would make the 4-node system `{C, W, E, B}` the outright winning complex on at least 25% of positive states — was **cleanly refuted (`0.0%` unique 4-node wins in all three rules)**:
- Under **`XOR`**, even though whole-system integration climbs to `0.754232` bits, all `16/16` states end in an exact tie between two overlapping triads: `{B, C, E}` (claimant–engine–board) and `{B, E, W}` (caseworker–engine–board). The appeals board and algorithm mediate two separate loops rather than reunifying claimant and caseworker.
- Under **`AND`**, the single positive state ends in a 3-way dyad tie `{B, C} | {B, E} | {B, W}` around the board.
- Under **`MAJ`**, positive states fragment across five different 2- and 3-node subcomplexes.

Across the entire 75-cell main grid, mean clamped `Phi_4` strictly ordered **`XOR (0.076705) > AND (0.032538) > MAJ (0.000937)`** bits (**H4 supported**), and `XOR` and `AND` decayed monotonically with channel noise `eps` to `0.0` at `eps = 0.50`, while `MAJ` remained at `0.0` across all five noise levels on the four anchor regimes (**H5 refuted**).

## 3. Upstream PyPhi 4.0 Audit (8/9 Reproduced)

Alongside the substantive study, we ran an empirical audit of pinned PyPhi 4.0 (`b78d0e342`) on the study's own networks (**H6 supported**, `results/pyphi_audit.json`), reproducing 8 upstream issues:
- `5,199` negative `sia.phi` calls across the main grid (down to `-1.504560` bits).
- `20.21x` slowdown when passing `cm=None` on sparse `(XOR, d=1, h=0)` (defaults to 16-edge full CM instead of 8-edge exact support) and `15.43x` ghost-edge slowdown on `MAJ`.
- `maximal_complex()` returning 1-node singletons on `31/64` tested states, flipping winners under node relabeling on `2/64` states, and returning `NullPhiStructure` objects that lack `.node_indices` (`AttributeError`).
- `sbn2sbs -> sbs2sbn` round-trip float drift (`2.22e-16`) mutating `ExplicitTPM.infer_cm()` on `45/75` main-grid networks (`122` false edges).
- `ExplicitTPM(2d_sbn).conditionally_independent()` raising `ValueError`, and `StateUnreachableError` doubling its message after pickling.

Full code, exact CSV/JSON outputs, and audit reproducers live in [`org_frontier/studies/algorithmic_welfare_benefits_eligibility_n4/`](../../org_frontier/studies/algorithmic_welfare_benefits_eligibility_n4/).
