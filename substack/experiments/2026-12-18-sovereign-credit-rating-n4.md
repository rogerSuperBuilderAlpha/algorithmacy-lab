# When Quantitative Models Take Over Sovereign Credit Ratings, Institutional Inertia Out-Integrates Parity

When a rating agency replaces human sovereign credit committees with automated quantitative risk models, bond investors stop reacting to the analyst and start reacting to the model—while the model starts ingesting bond spreads directly. Does the Finance Ministry still sit inside the coordination system, or does the model–market loop seal itself off?

We ran an exact Integrated Information Theory (IIT 4.0) sweep in PyPhi across **135 four-node sovereign rating networks** (**22,111 exact `sia()` evaluations**) linking four roles: Finance Ministry (`M`), Rating Analyst (`N`), Quantitative Risk Model (`A`), and Institutional Bond Investor (`I`). We swept model automation (`a`) against sovereign-analyst committee dialogue and override (`d`) across three decision rules (`AND`, `XOR`, and status-quo majority `MAJ`).

## 1. Full automation expels the Ministry and the Analyst

Without committee override (`d = 0.0`), the shift from human judgment to automated scoring is a cliff, not a ramp. At `a = 0.0` and `a = 0.25`, the Finance Ministry and Rating Analyst (`{M, N}`) hold 100% of the winning complex. By `a = 0.75`, the quantitative model and bond market (`{A, I}`) take over 16 out of 16 states across every rule, dropping both `M` and `N` to `0.0%` inclusion (`mean Phi_4 = 0.000000` bits).

## 2. Committee override brings them back—with a surprise

Restoring full sovereign-analyst dialogue and committee override under full automation (`a = 1.0, d = 1.0`) brings both `M` and `N` back above `50%` across all three rules: `100.00%` under `XOR`, `66.67%` under `MAJ`, and `55.56%` under `AND`.

Here is where two of our pre-registered predictions failed:
- We predicted `XOR` would lead on 4-node integration (`Phi_4`). Instead, **`MAJ` beat `XOR` by `3.16x`** at `(1.0, 1.0)` (`0.364185` vs `0.115111` bits; `AND = 0.182093` bits) and led the entire 75-cell main grid (`0.034666 > 0.033294 > 0.031986` bits). Under `XOR`, shared inputs between `M`/`A` and `N`/`I` collapse 12 of 16 states to zero integration. Under `MAJ`, each actor's status-quo inertia (`x + y + self >= 2`) keeps its own memory distinct, giving the 4-party system much stronger irreducible integration.
- We also predicted that manual dialogue with the bond market (`a = 0.0, d = 1.0`) under `XOR` would form a clean 3-party triad `{M, N, I}`. Instead, it collapsed `16/16` states into the Analyst–Investor dyad `{N, I}`, leaving the Finance Ministry at `0.0%`.

All 12 noise curves (`eps` from `0.01` to `0.50`) decayed cleanly and monotonically to zero.

## 3. What our experiment caught inside PyPhi 4.0

Running exact IIT 4.0 at this scale also surfaced **10 reproducible upstream defects** in pinned PyPhi `b78d0e342`. The most striking: simply reversing the node labels `(M, N, A, I) -> (I, A, N, M)` on an identical network (`max |Delta TPM| = 0.0`) flipped even the **clamped** `sia.phi` of subsystem `MN` on `(1.0, 1.0, MAJ)` state `(1, 0, 1, 0)` from `0.0` to `+0.876872` bits (8 clamped breaks and 124 raw breaks across 1,056 evaluations). We also logged `3,142` negative raw `sia.phi` calls, `68/75` networks whose inferred connectivity mutated after a `sbn2sbs -> sbs2sbn` round-trip (`246` false edges), a `26.71x` slowdown from `cm=None`, and `309` live `StateUnreachableError` pickle message doublings.

Full code, exact JSON results, and the PyPhi upstream audit live in [`org_frontier/studies/algorithmic_sovereign_debt_credit_rating_n4/`](../../org_frontier/studies/algorithmic_sovereign_debt_credit_rating_n4/).
