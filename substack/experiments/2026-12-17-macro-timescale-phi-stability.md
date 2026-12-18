# Observing an organization on a slower cadence can erase integration—or create it out of nowhere

*2026-12-17 · study: `org_frontier/studies/macro_timescale_phi_stability/`*

Organizations rarely measure coordination at the speed it actually happens. A platform updates decisions every step, while managers and researchers log outcomes every two, three, or four steps. We tested what happens to exact IIT 4.0 integration ($\Phi$) and core group membership across 132 three- and four-node coordination systems when we step the same Markov transition matrix forward by $k = 1, 2, 3, 4$ steps ($P_k = P_1^k$), both cleanly ($\varepsilon = 0$) and with 5% micro-step noise ($\varepsilon = 0.05$).

## What we found

- **Stepping to a slower cadence collapses most clean triads.** Out of 81 deterministic systems that are irreducibly integrated ($\Phi > 0$) at $k = 1$, **45 (55.56%)** collapse to $\Phi = 0$ at $k = 2$, and **58 (71.60%)** collapse at least once across $k \in \{2, 3, 4\}$.
- **Bipartite hubs always decouple at even steps; cycles follow a GCD rule.** All **11 / 11** integrated hub-and-spoke mediation systems collapse to $\Phi = 0$ at $k = 2$ because the hub decouples from the parties every second step, then re-couples at $k = 3$. Pure $n$-cycles do not merely fail when $n$ divides $k$—the pure 4-cycle collapses at **both** $k = 2$ and $k = 4$ because $\gcd(4, 2) = 2$ splits it into two disconnected pairs. Integration survives if and only if $\gcd(n, k) = 1$.
- **A reducible system at $k = 1$ can emerge as irreducibly triadic at $k = 3$.** We predicted zero deterministic emergence, and we were proved wrong. One deterministic one-sided directive system (`n3_dir1_C_xor_S_S_AND`: $W' = S$, $S' = W \land C$, $C' = C \oplus S$) has $\Phi = 0$ at $k = 1$ and $k = 2$, yet reaches **$\Phi = 0.830075$** at $k = 3$ (and persists at $\Phi = 0.196688$ under 5% noise). Under 5% noise with node-marginal projection, **15 of 46 (32.6%)** $k = 1$-reducible systems show $\Phi > 0$ at some $k > 1$.
- **Noise softens collapse, but parity oscillation survives.** Adding 5% execution noise drops the $k = 2$ collapse rate from 55.56% to **37.14%** (-18.41 percentage points). Even so, median $\Phi$ across the 100 three-node systems does not decay smoothly: it goes `0.3368 -> 0.0000 -> 0.0140 -> 0.0012`, bouncing back at $k = 3$.
- **The core group shrinks and shifts.** Among 60 deterministic systems whose full group holds the maximal complex at $k = 1$, **35 (58.33%)** lose the full-group core at $k = 2$, and **21 of 36 (58.33%)** surviving triads shift which subset holds the modal maximal complex.
- **Slower noisy matrices break conditional independence almost everywhere—and PyPhi hides the loss when converted.** At $\varepsilon = 0.05$ and $k = 2$, **126 of 132 (95.45%)** systems produce $P_2 = P_1^2$ that violates conditional independence and raises `ConditionallyDependentError` in default `pyphi.Network(P_2)`. Converting with `state_by_state2state_by_node(P_2)` or turning validation off silently accepts **126 / 126** with zero warnings while dropping a median total-variation distance of **0.129** (up to **0.297**). Along the way, we logged **7 concrete upstream PyPhi 4.0 bugs**, including `ExplicitTPM(T_2d).conditionally_independent()` crashing 14/14 times on 2D state-by-node TPMs and `ExplicitTPM.infer_cm()` inventing **934 spurious edges** from $10^{-17}$ floating-point rounding.

## Why it matters

Triadic irreducibility is not a timescale-free property of an organization chart. Measuring a hub-mediated system at twice its natural update cadence can make an irreducibly triadic system look completely dyadic, while measuring a reducible directive loop every three steps can reveal genuine three-way integration that is invisible one step at a time.

Numbers, controls, every hypothesis verdict, and the PyPhi upstream audit: [`FINDINGS.md`](../../org_frontier/studies/macro_timescale_phi_stability/FINDINGS.md).
