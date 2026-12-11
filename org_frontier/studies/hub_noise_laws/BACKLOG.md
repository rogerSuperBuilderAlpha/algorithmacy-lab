# Backlog: hub_noise_laws

1. Derive the cause and effect formulas from PyPhi's definitions (unconstrained and constrained repertoires of the all-ones
   state) instead of matching them to output. The conjunctive cause term is a Bayes factor: (1 − p) over the sum of the chances that each
   past state with the hub on produced the present.
2. The factor g(p) = (1 − p)(1 + log2(1 − p)) now appears in the "any yes" group (`noise_formula`), as n = 1 of that family,
   and as the whole noise dependence of the parity hub. Is it the φ of a single copied bit, and does it appear for every family
   whose mediator is a function of independent inputs?
3. Noise on the people instead of the hub, for the same two hubs (the "any yes" result was that effect φ is the same for both placements; test that here).
4. Larger hubs (n ≥ 8) at low noise, where the predicted rate for adding a person drops below 0.005.
5. The stored `parity_vs_conjunctive_noise` post said conjunctive hubs shed more normalised φ than parity. With the formulas that
   is the claim that Φ_conj(p)/Φ_conj(0) < g(p) for n ≥ 3; check it on the whole grid analytically.

Status: items 1–5 open as of 2026-11-28.

PR note: CI nudge after the atlas snapshot pin and resync.
