# A simple cut check beats both causal emergence and ΦID at spotting real integration

*2026-12-17 · study: `org_frontier/studies/psi_phiid_vs_phi_n4_boundary/`*

Researchers often reach for cheaper stand-ins when exact Integrated Information Theory (IIT 4.0) `Φ` is too slow to run. Two of the most popular stand-ins in the literature are **Rosas causal emergence (`Ψ`)** and **Integrated Information Decomposition (`ΦID`)**. Both measure information flow across time, and both are widely used as proxies for whether a multi-part system acts as an irreducible whole.

We tested both frameworks head-to-head against exact IIT-4.0 `Φ` and against our own zero-PyPhi directional-cut feature (`max_state_min_dircut_tv`) across **234** three- and four-node coordination systems spanning directive hubs (`D2`/`D3`), non-directive peer and cycle networks, and strongly-connected dyads (networks that look fully wired together yet still collapse to exact `Φ = 0`).

## What we found

- **The directional-cut check dominates both emergence proxies.** Across all 234 systems, `max_state_min_dircut_tv` hits **AUC 0.9580** (Spearman `ρ = +0.7539`) for predicting exact `Φ > 0` with **zero false negatives (0 / 185)**. It beats every `Ψ` and `ΦID` measure on both `n = 3` (**AUC 0.9925** vs. `0.8747`) and `n = 4` (**AUC 0.9344** vs. `0.8222`) by more than **0.11 AUC**.
- **`Ψ` and `ΦID` fail badly on strongly-connected dyads.** On the 39 strongly-connected systems whose exact `Φ` is zero, exact CCS-`ΦID` `Φ_R` fires a false positive on **39 / 39 (100.0%)**, and Rosas `Ψ_whole` fires on **34 / 39 (87.2%)**. `max_state_min_dircut_tv` screens **32 / 39 (82.1%)** cleanly at exact zero (only 7 false positives).
- **Two sharp failure modes in `Ψ` and `ΦID`:**
  - *Nonlinear macro `Ψ` fires even on independent bits.* On completely non-interacting identity bits (Control `C1`), maximizing Rosas `Ψ` over binary macros returns **+1.0 bit** (via the parity macro `XOR`), even though the nodes never communicate. Meanwhile, whole-system `Ψ_whole` misses **100% (29 / 29)** of pure and joint routed cycles whose exact `Φ` is 2.0–3.0.
  - *Directive hubs invert `Φ` vs. `Ψ` and zero out `ΦID` synergy.* On directive command hubs, Rosas `Ψ` and `ΦID` `Φ_R` score parity rules (`XOR`: `Ψ = 1.0`, `Φ_R = 1.0`) strictly above monotone rules (`AND/OR`: `Ψ = 0.13–0.19`, `Φ_R = 0.25–0.50`) — the exact opposite of IIT-4.0 `Φ` (`AND/OR = 2.0–3.0` vs. `XOR = 0.25–0.50`). And because the hub-isolating bipartition puts all inputs to the hub on one side, cross-partition `ΦID` persistent synergy (`STS`) collapses to `0.0` on every directive hub.
- **Full-core prediction is harder for every proxy.** When we tighten the target from `Φ > 0` to whether the full group holds the maximal complex, all three families drop — `max_state_min_dircut_tv` drops from `0.9580` to **`0.8276`**, still well ahead of `ΦID Φ_R` (`0.6458`) and Rosas `Ψ_whole` (`0.4392`).

## Why it matters

Information-theoretic emergence proxies measure *statistical synergy* or *aggregate mutual information* across a global transition matrix. Exact IIT-4.0 integration asks a stricter interventional question: whether any directional cut leaves the system's reachable cause-effect power intact. A direct, zero-PyPhi check of that cut structure beats both `Ψ` and `ΦID` by a wide margin—and explains why strongly-connected organizational hubs can look deeply "emergent" to information proxies while remaining causally reducible.
