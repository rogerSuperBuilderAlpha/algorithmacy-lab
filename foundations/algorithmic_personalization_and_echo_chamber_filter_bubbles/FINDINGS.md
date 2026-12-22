# Findings: Algorithmic Personalization and Echo-Chamber Filter Bubbles (Wave 171, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 90 systems, 4 worker processes; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.8e-15.
- At p = 0 the three regimes are the same system for every gate: mean P(W = C) 0.765, mean {W, C} complex mass 28.1%, {W, S, C} 63.9%, singletons {W}, {C} 0%, mean a_S 34.6%, a_H 65.4%.

## Q1. ECHO_CHAMBER_SELF_MIRRORING: does self-mirroring fracture {W, S, C} into singletons {W} and {C}, or does {W, C} survive and grow?
**{W, C} survives and grows. Self-mirroring that replaces only the S slot cuts S out and leaves the human dyad, not isolated humans.**
- Mean {W, C} complex mass: 28.1% (p = 0) -> 31.3% -> 33.4% -> 64.7% (p = 0.6) -> 81.1% -> 84.0% (p = 1). Mean {W, S, C}: 63.9% -> 65.0% (p = 0.4) -> 17.0% (p = 0.6) -> 0% (p >= 0.8).
- Singletons {W} and {C} appear but stay a minority: mean 0% (p = 0), 18.3% (p = 0.6), 18.9% (p = 0.8), 16.0% (p = 1). At p = 1 every gate has {W, C} 84.0% and {W} + {C} 16.0% (MAJ: {S} + {W} + {C}).
- Human alignment rises: mean P(W = C) 0.765 (p = 0) -> 0.840 (p = 1); every gate reaches 0.840 at p = 1.
- Mean a_S falls 34.6% -> 18.3%; mean a_H rises 65.4% -> 81.7%. E_pi[phi_s] falls 0.1183 -> 0 (at p = 1, S is a readout only).
- TRUE_MACRO strict rises 21.4% -> 84.0%.
- At p = 1 the minimal cm has no outgoing edge from S (except S -> S for MAJ, whose gate reads its own state).

## Q2. POLARIZING_FILTER_BUBBLE: at what p* does P(W = C) drop near 0.5 and {W, C} collapse into isolated singletons?
**p* = 1.0 on this grid, and the collapse is abrupt: at p = 0.8 the dyad still holds.**
- Mean P(W = C): 0.765 (p = 0) -> 0.783 -> 0.787 -> 0.773 -> 0.724 (p = 0.8) -> 0.500 (p = 1). Every gate is exactly 0.500 at p = 1.
- Mean {W, C} complex mass: 28.1% (p = 0), 51.8%, 41.3%, 50.2%, 61.6% (p = 0.8), 0% (p = 1).
- Singleton {W} and {C} mass: 0%, 17.5%, 30.0%, 33.8%, 38.4% (p = 0.8), 100% (p = 1). At p = 1 every gate has {W} and {C} in 100% of stationary mass (MAJ also has {S} in 50%).
- XOR is the most fragile before the endpoint: at p = 0.8, {W} + {C} singletons 59.2% vs {W, C} 40.8%, P(W = C) 0.668.
- At p = 1 each human only copies itself: the minimal cm keeps W -> W, C -> C and the links into S, and drops all peer and S -> human links.
- TRUE_MACRO strict: 61.6% at p = 0.8, 0% at p = 1.
- So as long as any peer link remains (p <= 0.8), humans stay aligned and {W, C} survives; isolation needs total self-echo.

## Q3. BIFURCATED_ENGAGEMENT_PUSH: how far does P(W = C) fall, and does the opposing push destroy {W, C} or isolate it as a pure dyad?
**The push lowers alignment below chance but does not destroy {W, C}; it isolates {W, C} as a pure dyad.**
- Mean P(W = C): 0.765 (p = 0) -> 0.665 -> 0.588 -> 0.529 -> 0.484 -> 0.452 (p = 1). Every gate ends at 0.452. At p = 1, P(W = 1) = 0.655 and P(C = 1) = 0.345 in every gate.
- Mean {W, C} complex mass: 28.1% (p = 0) -> 78.8% -> 82.1% -> 100% (p = 0.6, 0.8, 1). Singletons {W}, {C} stay at 0% for all p. No state has no complex.
- At p = 1, S has no outgoing edge to the humans, while W and C still read each other, so {W, C} is a dyad with S as a separate readout (MAJ: "{S} + {W, C}" in 54.8%).
- Mean a_S falls only 34.6% -> 27.2%, because S still records the humans.
- TRUE_MACRO strict peaks at 96.7% (p = 0.4) and falls to 45.2% at p = 1, equal to the aligned mass P(W = C) = 0.452.
- Polarization in state (W and C pushed apart) is therefore compatible with integration in structure: the two humans form one complex precisely because they keep talking to each other.

## Q4. PyPhi 2.0 audit
- Stationary residuals: max 1.8e-15 over 90 systems.
- cm = ones vs minimal cm on all 90 systems: 1 difference, ECHO_CHAMBER_SELF_MIRRORING / XOR / p = 0.2: max |d phi_s| = 0, max |d Phi| = 0.579. This is the known cm over-specification pattern (Bug #28); no new bug, no new reproducer.
- 0 exceptions, 0 warnings, 0 non-finite values.
