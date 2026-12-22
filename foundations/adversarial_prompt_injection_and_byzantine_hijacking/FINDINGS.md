# Findings: Adversarial Prompt Injection and Byzantine Hijacking (Wave 174, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 90 systems, 4 worker processes; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.4e-15.
- cm = None vs cm = ones (Bug #28 check): 0 differences across all 90 systems.
- At a = 0 the three regimes are the same system for every gate: mean P(W = C) 0.765, P(W = 1) = P(C = 1) = 0.472, E[phi_s] 0.1183, a_S 34.6%, {W, S, C} 63.9%, {W, C} 28.1%.

## output_hijack_constant: does constant-output injection strip S's alpha_S while hijacking human alignment?
**It hijacks the humans' states but does not strip S's causal share. It does strip S's integration and S's place in the complex.**
- Human states move to 1: mean P(W = 1) = P(C = 1) rises 0.472 (a = 0) -> 0.649 -> 0.735 -> 0.790 -> 0.832 -> 0.868 (a = 1). Mean P(W = C) dips to 0.734 at a = 0.2, then rises to 0.795.
- Mean a_S falls only 34.6% -> 28.9%; mean a_H rises 65.4% -> 71.1%. S keeps its share because both humans still read S's current state, even though that state no longer depends on them.
- E[phi_s] falls 0.1183 -> 0 at a = 1. At a = 1 the minimal cm has no edge into S.
- Complexes: mean {W, S, C} 63.9% -> 0% (a >= 0.8); mean {W, C} 28.1% -> 100% at a = 0.8 and 1. At a = 1 all five gates are the same system: {W, C} 100%, P(W = 1) 0.868.
- AND resists longest: {W, S, C} is still the leading complex at a = 0.2 to 0.6 (54.0%, 54.2%, 56.1%).
- Answer: no, alpha_S is not stripped (34.6% -> 28.9%). Yes, human states are pulled toward 1 (0.472 -> 0.868), and the triad becomes a human dyad {W, C} driven by a constant S.

## targeted_inversion_byzantine: does anti-correlated sabotage preserve phi_s and alpha_S while destroying human-AI agreement?
**alpha_S is preserved at full inversion; phi_s is not, except for XOR. Human alignment P(W = C) falls but stays above 0.55.**
- Mean E[phi_s]: 0.1183 (a = 0) -> 0.0941 -> 0.0275 -> 0.0037 (a = 0.6) -> 0.0165 -> 0.0174 (a = 1). Near a = 0.5 the inverted and normal outputs cancel and S' is close to pure noise.
- Mean a_S: 34.6% -> 33.2% -> 30.2% -> 30.1% -> 33.4% -> 35.3% (a = 1). Full inversion keeps S's share.
- Mean P(W = C): 0.765 -> 0.684 -> 0.641 -> 0.617 -> 0.605 -> 0.604.
- XOR is symmetric: a = 1 (XNOR) matches a = 0 on phi_s (0.0872), a_S (36.5%) and P(W = C) (0.691); a = 0.2 matches a = 0.8.
- LITERACY at a = 1: {W, C} 58.4%, {W, S} 20.8%, {S, C} 20.8%, phi_s 0.
- MAJORITY at a = 1: {W, C} 100%, with {S} present in 44.6%; a_S 39.6%.
- Complexes overall: mean {W, C} peaks at 100% at a = 0.6 and is 75.6% at a = 1; {W, S, C} falls from 63.9% to 7.9%.
- The causal core is not flipped to an S-centred complex; {W, C} stays dominant.

## asymmetric_split_spoofing: does S split {W, C} and capture one human into {W, S} or {S, C}?
**It splits the humans' states strongly, and it partly splits the complex, mostly toward the unspoofed human {W, S} at partial spoofing and toward the spoofed human {S, C} at full spoofing. {W, C} stays the largest complex on average.**
- Mean P(W = C): 0.765 -> 0.664 -> 0.582 -> 0.514 -> 0.455 -> 0.404 (a = 1). This is the largest alignment drop of the three regimes.
- Mean {W, C}: 28.1% -> 70.4% -> 72.4% -> 83.7% -> 82.4% -> 65.2%.
- Mean {W, S}: 4.0% -> 10.1% -> 11.9% -> 13.4% -> 12.5% -> 10.1%. Mean {S, C}: 4.0% -> 0.9% -> 0% -> 0% -> 1.9% -> 14.9%.
- Mean a_W vs a_C: at a = 0.6, 35.5% vs 31.1%; at a = 1, 32.6% vs 31.9%. Mean a_S ends at 35.6%.
- LITERACY at a = 1: {S, C} 45.3% (dominant), {W, S} 27.3%, {W, C} 27.3%. Here the spoofed human's dyad with S leads.
- MAJORITY: {W, C} stays at or above 90.8% for a >= 0.2 (100% at a = 0.8 and 1), with {S} alongside in up to 57.2%.
- XOR at a = 1: {W, C} 63.2%, {W, S} 9.7%, {S, C} 9.7%, {W, S, C} 17.4%.
- COOPTIVE (OR) and AND are duals and match on structure.
- TRUE_MACRO strict is high: mean 86.5% at a = 0.2, 90.6% at a = 0.8, 79.9% at a = 1.

## PyPhi 2.0 audit
- Max stationary residual 1.4e-15; 0 exceptions, 0 warnings, 0 non-finite values.
- cm = None equals cm = ones in this PyPhi build; compared with the minimal cm on all 90 systems, there were 0 differences. No new bug, no new reproducer.
