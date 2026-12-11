# correlated_errors_n4 — pre-registered hypotheses

Committed before any run code exists. Follow-up to #1361 (quorum_correlated_errors) at a larger group.

#1361 found, for three parties, that a fully shared reading error (ρ = 1) drives the majority hub's
Φ to 0, while OR and AND stay positive and equal. Our reading, not tested in #1361: majority is
self-dual (flipping every input flips the output), so a shared flip carries no information the hub
can integrate; OR and AND are duals of each other, so they match.

Setup: one hub S and n static parties, equal weights, error model copied from #1361 (with
probability ρ every observed bit flips together with probability η, otherwise independent flips at
η). η = 0.2. Whole-system Φ = max over reachable states of the SIA φ, exact IIT 4.0 (PyPhi pin
`b78d0e342`).

Cases: n = 4, quotas 2 and 3, ρ = 0, 0.5, 1. Then n = 5, quota 3 (a self-dual majority), ρ = 1,
run last; if it does not finish before the stream's stop time it is reported as not run.

- **C1 (control).** n = 3, quota 2, η = 0.2 reproduces #1361's majority values at ρ = 0 and 1
  (0.036624 and 0) to 5e-7.
- **H1.** For n = 4, quota 2 and quota 3 (duals of each other) give the same whole Φ at every ρ, to 1e-6.
- **H2.** For n = 4 neither quota is self-dual, so whole Φ stays above 1e-6 at ρ = 1.
- **H3.** For n = 4, quota 2, whole Φ strictly falls from ρ = 0 to 0.5 to 1.
- **H4.** For n = 5, quota 3 (self-dual), whole Φ is 0 (≤ 1e-9) at ρ = 1.
