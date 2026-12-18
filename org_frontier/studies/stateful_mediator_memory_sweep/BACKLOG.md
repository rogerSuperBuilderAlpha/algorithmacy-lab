# Backlog — Stateful Mediator Memory Sweep

Follow-up lines opened by the findings and refutations in `FINDINGS.md`:

1. **Stochastic noise breaking the `Φ = 2.0` 2-node tie ceiling on `P_ledger` and `P_party_WM`:**
   In deterministic `n = 4` systems, `P_ledger` reaches `78.3%` whole-system irreducibility yet only `1.7%` full 4-node global core because 2-node deterministic loops saturate at `Φ = 2.0`. Test whether small execution noise (`ε ∈ {0.01, 0.05}`) breaks those 2-node ties and allows the 4-node shared ledger to claim the strict global maximal complex.
2. **Bilateral party memory (`{W, M_W, S, C, M_C}`, `n = 5`):**
   Here giving memory to `W` alone split the core into competing `{W, M_W}` and `{C, S}` dyads (68.3% vs 85.0%). Test whether giving *both* parties private memory registers restores symmetry or fractures the organization into two disconnected peripheral cores.
3. **Why 1-step `DELAY` beat both `PARITY_XOR` and `STICKY_OR` across all three placements:**
   In Part 2, pure 1-step delay (`M' = src`) achieved the highest mean `whole_phi_max` on `P_plat_SM` (`0.4375`), `P_party_WM` (`0.8750`), and `P_ledger` (`1.1191`). Characterize whether pure delay maximizes causal state diversity without introducing self-loop redundancy.
4. **Coupling readout rules under `P_plat_WCM`:**
   Extend the Part 2 paired canonical sweep to `P_plat_WCM` (party-profiling memory) to see whether `MODULATED_XOR` + user-profile memory drives full 4-node core attainment above `P_ledger`.
