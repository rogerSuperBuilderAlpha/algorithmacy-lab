# What Happens When an Executive Bypasses the Middle of a Five-Stage AI Delegation Chain?

Most AI deployments in large organizations are no longer a single human prompting a single model. They are multi-hop delegation chains: a **Principal (`P`)** sets direction for a **Human Manager (`M`)**, who directs an **Orchestrator AI (`A1`)**, which dispatches a **Worker AI (`A2`)** that changes an **Institutional Outcome (`O`)**.

We tested this exact five-node chain—`P → M → A1 → A2 → O`—using exact Integrated Information Theory 4.0 (`pyphi.new_big_phi.sia()`) across **87 unique five-node networks** and **90,701 exact `sia()` evaluations** (68,237 in the main sweep plus 22,464 in node-relabeling controls). We swept two real-world governance levers:
1. **Bottom-up audit feedback (`fb`):** closing the 5-hop loop by feeding Institutional Outcome `O` back to Principal `P`.
2. **Direct Principal-to-Worker bypass (`bp`):** opening a direct `P ↔ A2` override and telemetry channel that skips both the Human Manager `M` and the Orchestrator AI `A1`.

## Four Findings

1. **An open five-hop chain has zero integration.** Without feedback or bypass (`fb = 0.0, bp = 0.0`), `max Φ = 0.000000` bits across every subset, every state, and every decision rule (`AND`, `XOR`, `MAJ`). Pure top-down delegation never forms a unified system.
2. **Closing the five-hop audit loop works under sensitive parity logic, but suffers severe causal dilution under consensus rules.** At `(fb = 1.0, bp = 0.0, eps = 0.05)`, `XOR` integrates all five nodes `{P, M, A1, A2, O}` on `16/32` states (`mean Φ_5 = 0.450503` bits). Under `AND` and `MAJ`, five-hop integration collapses to `1/32` (`0.044783` bits) and `3/32` (`0.017732` bits).
3. **Even partial executive bypass hollows out the middle tier.** Turning on just 50% direct `P ↔ A2` bypass (`bp = 0.50`) while keeping full audit feedback (`fb = 1.0`) slashes `XOR` five-node integration by **96.9%** (`0.450503 → 0.014181` bits, `0/32` 5-node wins) and expels `M` and `A1` completely under `AND` and `MAJ`.
4. **Full bypass plus audit creates a 3.5× stronger triad under `XOR`—but an outcome-blind dyad under `AND` and `MAJ`.** At `(fb = 1.0, bp = 1.0)`, `M` and `A1` drop to `0.00%` inclusion across every rule. Under `XOR`, the shortened three-node loop `{P, A2, O}` wins **`32/32` states at `1.587858` bits**—more than **3.52×** the integration of the intact five-node chain. Under `AND` and `MAJ`, however, the Principal–Worker dyad `{P, A2}` captures every integrated state and expels the Institutional Outcome `O` (`0.00%` inclusion).

## Noise and Software Audit

Across the nine active corner-rule noise curves (`eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), all nine decay monotonically to `0.000000` from `eps = 0.01` onward, but both audited `MAJ` corners jump upward between `0.0` and `0.01`—including `(1.0, 0.0, MAJ)` rising from `0.027160` to `0.032041` bits with zero unreachable states (pure stochastic resonance).

Our standing PyPhi 4.0 (`b78d0e342`) audit reproduced **8 of 10** upstream defects, most notably **54 clamped node-relabeling asymmetries out of 14,976 comparisons** (up to `0.431248` bits under `MAJ`), `1,092` negative raw `sia.phi` values (min `-2.271696` bits), `992/1,023` asymmetric `_cut_matrices(5, symmetric=True)` outputs, and `backward_tpm()` (`pyphi/tpm.py:699`) raising `StateUnreachableError` even when `VALIDATE_SUBSYSTEM_STATES = False`.

*Full code, pre-registered hypotheses, exact tables, and audit telemetry: `org_frontier/studies/delegated_proxy_chain_n5/`.*
