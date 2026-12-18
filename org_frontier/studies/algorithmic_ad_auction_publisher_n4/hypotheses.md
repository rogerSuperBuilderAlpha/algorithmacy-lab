# Pre-Registered Hypotheses: Programmatic Ad Exchange, Advertiser, Publisher & Direct Reader Patronage (n = 4)

**Study**: `org_frontier/studies/algorithmic_ad_auction_publisher_n4`  
**Branch**: `study/dec18-ad-exchange-patronage-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed in study artifacts).

---

## 1. System Definition

We model a 4-node media monetization ecosystem `(U, B, A, X)` indexed `(0, 1, 2, 3)`:

- `U` (node 0): **Reader / User** (`0` = disengaged, `1` = engaged with the publisher)
- `B` (node 1): **Publisher** (`0` = idle / low output, `1` = publishing)
- `A` (node 2): **Advertiser** (`0` = not bidding, `1` = bidding)
- `X` (node 3): **Programmatic Ad Exchange** (`0` = no auction clearing, `1` = auction clearing / tracking active)

Default channel noise is `eps = 0.05` via the affine noise map `clip_eps(p) = eps + (1 - 2 * eps) * p`.

### Parameters

- **Ad-exchange mediation / behavioral tracking intensity**: `x_ad in {0.0, 0.25, 0.5, 0.75, 1.0}`. It routes `B <-> X <-> A` extraction and reduces the editorial responsiveness of `B` to `U`.
- **Direct reader patronage / subscription**: `s_pat in {0.0, 0.25, 0.5, 0.75, 1.0}`. It is direct `U <-> B` support that bypasses `X`.
- **Monetization / attention rule** `f_rule(b, a, x)` on `(B, A, X)`:
  - `AND`: `b AND a AND x`
  - `XOR`: `b XOR a XOR x`
  - `MAJ`: `1` iff `b + a + x >= 2`
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`.

### Transition Equations (State-by-Node TPM, LOLI order)

For each current state `(u, b, a, x) in {0, 1}^4`:

1. **Reader `U`**: `P(U' = 1) = clip_eps(b)`. Readers engage with publisher output.
2. **Publisher `B`**: a weighted blend of the reader signal and the exchange signal,
   `w_U = (1 - x_ad) + s_pat`, `w_X = x_ad`,
   `P(B' = 1) = clip_eps((w_U * u + w_X * x) / (w_U + w_X))`.
   - At `(x_ad = 1, s_pat = 0)`: `w_U = 0`, so `B` ignores `U` (full programmatic capture of editorial response).
   - At `(x_ad = 0)`: `w_X = 0`, so `B` copies `U`.
3. **Advertiser `A`**: `P(A' = 1) = clip_eps(x_ad * x)`. Advertisers bid through the exchange.
4. **Ad Exchange `X`**: `P(X' = 1) = clip_eps(x_ad * f_rule(b, a, x))`. At `x_ad = 0`, `X` (and `A`) are constant at `eps`.

In the **U-decoupled ad-tech control**, additionally `P(U' = 1) = 0.5` (no incoming edge to `U`) and `w_U = 0` (no outgoing edge from `U`), so `U` is causally isolated from the ad-tech block `{B, A, X}`.

### Design Size

- Main grid: `5 (x_ad) x 5 (s_pat) x 3 (rules) = 75` cells at `eps = 0.05`, each evaluated over all `16` binary states and all `11` multi-node candidate subsystems (`|M| >= 2`) with exact IIT 4.0 `sia` and inferred connectivity `cm = ExplicitTPM(tpm).infer_cm()`. Subsystems that are not strongly connected in `cm` are assigned `Phi = 0`.
- Noise sweep: `5 (eps) x 3 (rules) x 2 ((x_ad, s_pat) = (1.0, 0.0), (1.0, 1.0)) = 30` cells.
- Controls: C1 (U-decoupled ad-tech control), C2 (relabeling invariance on untied positive states), C3 (high-noise collapse at `eps = 0.50`).
- PyPhi 4.0 upstream audit probes (H6).

**Maximal-complex accounting**: For each state, the maximal complex is the multi-node subset with the largest `max(0, Phi)`, provided that value is `> 1e-12`. States where two or more subsets tie for the maximum are recorded as ties; a subset "wins" a state if it is among the tied winners ("any" share) and "uniquely wins" if it is the sole winner. Node inclusion is the share of states in which the node belongs to at least one winning subset. Shares "of positive states" use states with at least one positive subset as the denominator.

---

## 2. Explicit Controls (Pre-Registered)

- **C1 (U-decoupled ad-tech control)**: Across the 15 U-decoupled cells at `s_pat = 0`, `x_ad in {0.0, 0.25, 0.5, 0.75, 1.0}`, all 3 rules (240 states), the inferred `cm` has row 0 and column 0 identically zero, `U` inclusion in maximal complexes is `0.0%`, and every winning subset is contained in `{B, A, X}`.
- **C2 (Relabeling invariance on untied positive states)**: Under the cyclic node relabeling `perm = (1, 2, 3, 0)` (`(U, B, A, X) -> (B, A, X, U)`) across all 3 rules at `(x_ad, s_pat) in {(0.5, 0.5), (1.0, 0.25), (1.0, 1.0)}` (9 networks, 144 state pairs), every state with `Phi_4 > 0` and no system cause/effect state tie satisfies `|Phi_4(orig) - Phi_4(perm)| <= 1e-12`. Tied positive states are reported separately as a PyPhi tie-break observation.
- **C3 (High-noise collapse at `eps = 0.50`)**: Across all 6 noise-sweep cells at `eps = 0.50` (3 rules x 2 points, 96 states), the TPM is identically `0.5`, the inferred `cm` is all zeros, and every multi-node subset has `Phi = 0`.

---

## 3. Pre-Registered Hypotheses (H1-H6)

- **H1 (Full programmatic mediation locks ad-tech and expels the reader)**: At `(x_ad = 1.0, s_pat = 0.0)`, in every rule (`AND`, `XOR`, `MAJ`), Reader `U` inclusion in maximal complexes is `0.0%`, and `{A, X}` + `{B, A, X}` combined win (any share) at least `75%` of positive states.
  - *Falsification*: Refuted if `U` inclusion exceeds `0%` in any rule, or if `{A, X}` + `{B, A, X}` capture is `< 75%` of positive states in any rule.

- **H2 (Critical mediation threshold `x_ad*`)**: At `s_pat = 0`, as `x_ad` increases from `0.0` to `1.0`, `U` inclusion is non-increasing at every grid step in all 3 rules, and there is a critical threshold `x_ad*` (the smallest grid `x_ad` at which `U` inclusion falls to `<= 50%`) with `0.25 <= x_ad* <= 1.0` in every rule.
  - *Falsification*: Refuted if `U` inclusion increases at any step in any rule, or if no such threshold exists in `[0.25, 1.0]` for any rule.

- **H3 (Direct reader patronage restores `{U, B}` disintermediation rather than 4-node integration)**: At `x_ad = 1.0`, raising `s_pat` from `0.0` to `1.0` strictly increases the `{U, B}` any-win share in all 3 rules, `{U, B}` any-win share at `(1.0, 1.0)` is strictly greater than the `{U, B, A, X}` any-win share in all 3 rules, and `U` inclusion at `(1.0, 1.0)` exceeds `50%` in all 3 rules.
  - *Falsification*: Refuted if any of the three conditions fails in any rule.

- **H4 (XOR parity monetization dominance)**: Across the active main grid (`x_ad > 0`), `XOR` achieves strictly higher grand-mean `mean_pos_phi_4 = mean(max(0, Phi_4))` and strictly higher `{U, B, A, X}` any-win rate than both `AND` and `MAJ`.
  - *Falsification*: Refuted if either `AND` or `MAJ` equals or exceeds `XOR` on either metric.

- **H5 (Noise decay)**: For each rule, at both `(x_ad, s_pat) = (1.0, 0.0)` and `(1.0, 1.0)`, the mean `Phi` of the best multi-node subset per state is non-increasing across `eps = 0.01 -> 0.05 -> 0.15 -> 0.30 -> 0.50` and is `0` at `eps = 0.50`.
  - *Falsification*: Refuted if the mean best-subset `Phi` increases at any step in any of the 6 curves, or is nonzero at `eps = 0.50`.

- **H6 (PyPhi 4.0 upstream audit, standing rule)**: Instrumenting these exact experiments against pinned PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`) will document at least 3 distinct, reproducible upstream PyPhi issues with exact `file:line` citations and quantitative measurements, drawn from: (a) `cm=None` default bypassing connectivity checks, (b) negative `sia.phi` values and relabeling breakdown, (c) `maximal_complex()` tie handling / `NullPhiStructure`, (d) `infer_edge()` ghost-edge slowdown, (e) `PRECISION = 6` vs `13`, (f) system-state tie-breaking.
  - *Falsification*: Refuted if fewer than 3 reproducible upstream issues are empirically observed and documented with exact `file:line` references.
