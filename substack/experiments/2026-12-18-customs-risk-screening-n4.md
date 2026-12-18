# When Automated Customs Screening Expels the Officer, Restoring Feedback Either Unifies the Port or Bypasses the Algorithm

*Exact IIT 4.0 results from `org_frontier/studies/algorithmic_customs_border_screening_n4/` (102 systems, 18,107 exact `sia` evaluations).*

Modern border compliance is no longer a two-party exchange between a customs broker and a border officer. Shipments pass through an **Importer/Broker (`X`)**, a **Human Customs Officer (`O`)**, an **Automated Risk-Scoring Engine (`R`)**, and a **Post-Clearance Audit Authority (`A`)**. Using Integrated Information Theory (IIT 4.0) via PyPhi, we measured which group of actors actually forms the irreducible coordinating unit (the winning complex) as ports delegate auto-holds to the risk engine (`d`) and as officers feed discretionary inspection outcomes back into the system (`i`).

## What Happened

We pre-registered six hypotheses before running a single PyPhi calculation. Five held (`H2–H6`) and one failed in an instructive way (`H1`):

1. **Full auto-hold delegation without officer feedback (`d = 1, i = 0`) expels the human officer—but does not build an automated triad.**
   As expected, cutting off officer feedback while delegating auto-holds drops the human officer `O` to **`0.0%` inclusion** across every decision rule (`AND`, `XOR`, `MAJ`) and drives 4-node integration `Phi_4` to `0.0`. Yet our prediction that the remaining automated triad `{X, R, A}` would capture at least half of positive states was **refuted**: `{X, R, A}` won only `2/14` states (`14.3%`) under `AND`, `2/16` (`12.5%`) under `MAJ`, and `0/16` (`0.0%`) under `XOR`. Without the human officer, the remaining compliance loop fractures into dyads led by the broker–audit pair `{X, A}`.

2. **Turning officer discretionary inspection feedback back on (`d = 1, i = 1`) splits sharply by decision rule.**
   Restoring officer feedback brings `O` back into the winning complex in every rule (`83.3%` `AND`, `100.0%` `XOR`, `75.0%` `MAJ`). Across all three rules combined, unique 4-node `{X, O, R, A}` integration stays below half (`17/44 = 38.64%`), confirming `H2`—but the rules diverge dramatically:
   - Under **`XOR`** (contradiction-sensitive parity screening), officer feedback locks all four actors into a single irreducible system on **`16/16` states (`100%`)**, with `mean Phi_4 = 2.262697` bits (`3.000000` bits in the deterministic limit).
   - Under **`AND`** (strict consensus) and **`MAJ`** (majority voting), 4-node unification almost never happens (`1/12 = 8.3%` in `AND`, `0/16 = 0.0%` in `MAJ`). Instead, the human triad **`{X, O, A}`** becomes the top winning complex, squeezing the automated risk engine `R` down to `41.7%` (`AND`) and `37.5%` (`MAJ`) inclusion.

3. **Decision rule and noise govern whole-system integration.**
   Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` ordered cleanly as **`XOR (0.334036) > AND (0.066034) > MAJ (0.015007)` bits** (`H3`), and decayed strictly monotonically with noise `eps` to `0.0` at `eps = 0.50` (`H4`). Under high delegation (`d in {0.75, 1.0}`), post-clearance audit `A` remained in the winning complex more often than broker `X` in `XOR` (`91.25%` vs `81.88%`) and `MAJ` (`68.75%` vs `56.25%`), though not in `AND` (`67.22%` vs `74.15%`) (`H5`).

## Why This Matters for Algorithmacy

Adding a "human-in-the-loop" checkbox to an automated border-screening pipeline does not automatically produce a unified human–machine institution. When screening rules rely on consensus (`AND`) or majority vote (`MAJ`), restoring human officer feedback rescues the officer by forming a human–broker–audit loop `{X, O, A}` that sidelines the risk engine. Only when the decision architecture is sensitive to disagreement (`XOR`) does officer feedback bind importer, officer, algorithm, and auditor into one integrated 4-node system.

## Upstream PyPhi 4.0 Audit

Following our standing lab rule, we audited PyPhi 4.0 (`b78d0e342`) throughout the run and reproduced **7 of 9** checked upstream defects in `results/pyphi_audit.json`, including:
- `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) causing `infer_cm()` to inject **`383` false edges across all `75/75` main-grid networks** (`PYPHI-CUST-04`),
- a **`293.81x`** `sia()` slowdown from a single `1e-6` ghost-edge perturbation (`PYPHI-CUST-03`) and a **`35.87x`** slowdown from `cm=None` (`PYPHI-CUST-02`),
- **`2,206`** negative raw `sia.phi` values down to `-1.557156` bits (`PYPHI-CUST-01`),
- `ExplicitTPM.conditionally_independent()` crashing on 2D SBN TPMs (`PYPHI-CUST-05`),
- `SystemPartition` ignoring `direction` in `__eq__`/`__hash__` and `Cut.from_json()` leaving `list`s instead of `tuple`s (`PYPHI-CUST-08`), and
- `StateUnreachableError` doubling its message when pickled across `ProcessPoolExecutor` workers (`PYPHI-CUST-09`).
