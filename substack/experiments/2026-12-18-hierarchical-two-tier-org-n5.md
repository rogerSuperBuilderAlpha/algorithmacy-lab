# When Horizontal Coordination Helps — and When It Erases — a Two-Tier Hierarchy

**Study:** [`org_frontier/studies/hierarchical_two_tier_org_n5/`](../../org_frontier/studies/hierarchical_two_tier_org_n5/)  
**Date:** 2026-12-18

Organizations are rarely pure trees or flat teams. Most sit somewhere between a vertical chain of command and a matrix of horizontal peer links. Using exact Integrated Information Theory (IIT 4.0) via PyPhi on a 5-node two-tier organization — a top executive `E`, a human manager `M_H`, an algorithmic manager `M_A`, and two frontline workers `W1` and `W2` — we ran **72 unique networks** and **60,548 exact `sia()` evaluations** to measure what happens as vertical coupling (`v`) and horizontal peer coordination (`h`) vary across `AND`, `XOR`, and `MAJ` decision rules.

## Three findings that surprised us

1. **Horizontal coordination doubles whole-organization integration under `AND` and `XOR`, but destroys it under majority vote (`MAJ`).**  
   In a pure vertical tree (`v = 1, h = 0`, `eps = 0.05`), mean full-system `Phi_5` is `0.043247` bits for `AND`, `0.207207` for `XOR`, and `0.034658` for `MAJ` (mean `0.095037`). Turning on full horizontal peer links (`M_H <-> M_A` and `W1 <-> W2`, `v = 1, h = 1`) more than doubles `AND` to `0.089565` bits and `XOR` to `0.432655` bits (overall mean `0.174074`), yet drives `MAJ` to **exact `0.000000` bits**. Under majority voting, horizontal redundancy makes the 5-node boundary causally reducible: local sub-teams (`W1, W2` and manager-worker pairs) carry the integration instead.

2. **Even in a pure vertical tree, the executive is usually left out of the winning complex.**  
   We pre-registered a prediction (H2) that the executive `E` would appear in at least `75%` of winning complexes in a pure vertical hierarchy, since `E` is the sole bridge between the human-managed and algorithm-managed branches. The data refuted that: `E` is included in only **`41.7%`** of states at `(v = 1, h = 0)` (`25.0%` under `AND`, `50.0%` under `XOR` and `MAJ`). Tight manager-worker dyads (`M_H, W1` and `M_A, W2`) out-integrate the executive in more than half of all states.

3. **Whole-organization coherence is rare.**  
   Across all 27 main-grid networks (`864` network-state evaluations at `eps = 0.05`), the full 5-node organization wins the complex competition in just **`2.20%`** of states (`19 / 864`). The only regime where the whole organization holds together half the time is the fully coupled `XOR` matrix (`v = 1, h = 1`), at **`50.0%`** (`16 / 32` states).

## Controls and PyPhi 4.0 audit

All three controls passed: the `eps = 0.50` null gave exact `0.000000` bits across all 9 corner networks (C1), clamped node-relabeling invariance passed `2,496 / 2,496` checks with max diff `7.77e-16` (C2), and `0 / 77` PyPhi source files were modified (C3). Along the way, we reproduced **8 of 10** tracked PyPhi 4.0 upstream defects (including `4,034` negative raw `sia.phi` values down to `-4.080316` bits, `214` raw relabeling asymmetries, `17` ghost edges from a `1e-9` perturbation in `infer_cm()`, and `4,348` live `StateUnreachableError` pickle doublings), logged in [`results/pyphi_audit.json`](../../org_frontier/studies/hierarchical_two_tier_org_n5/results/pyphi_audit.json).
