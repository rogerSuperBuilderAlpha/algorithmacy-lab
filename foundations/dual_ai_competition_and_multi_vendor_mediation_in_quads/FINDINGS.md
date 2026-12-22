# Findings: Dual-AI Competition and Multi-Vendor Mediation in Quads (Wave 184, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 60 systems (W, S1, S2, C), 4 worker processes, 478.37 s; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.3e-15.
- At c = 0, split_vendor_mediation and contrarian_red_team_ai are the same system for every gate: mean P(W = C) 0.760, E[phi_s] 0, alpha_AI 39.8%, alpha_H 60.2%, {W, S1, C} 62.1%, {W, C} 27.6%. The whole 4-node system has phi_s = 0 because S2 is a readout: nothing reads S2.
- ai_to_ai_crosscheck differs at c = 0 because both humans already read the S1/S2 average (as specified): mean P(W = C) 0.741, {W, C} 81.6%, E[phi_s] 0.0582.

## split_vendor_mediation: does splitting the two humans across two AI vendors restore {W, C} or cut the AI share?
**No. {W, C} shrinks, the combined AI share does not fall, and at full split both AIs are pulled into the whole system {W, S1, S2, C}.**
- Mean {W, C}: 27.6% (c = 0) -> 27.5% -> 28.0% -> 48.4% (c = 0.75) -> 20.8% (c = 1). Mean {W, S1, C}: 62.1% -> 21.6%.
- Mean {W, S1, S2, C}: 0% through c = 0.75, 38.0% at c = 1. At c = 1 it is dominant for LITERACY (52.0%) and AND (67.0%); MAJORITY stays {W, S1, C} dominant (71.9%); XOR stays {W, C} dominant (43.0%, {W, S1, S2, C} 33.1%).
- Mean alpha_AI = alpha_S1 + alpha_S2: 39.8% -> 41.0% -> 42.2% -> 41.6% -> 40.9%. Mean alpha_H: 60.2% -> 59.1%. Within the AI share, S2 grows 12.1% -> 19.0% and S1 falls 27.8% -> 21.9%.
- Mean P(W = C): 0.760 -> 0.722.
- Mean E[phi_s] of the whole system rises 0 -> 0.0136 -> 0.0287 -> 0.0455 -> 0.1109.
- AND is non-monotone: {W, C} reaches 95.2% at c = 0.75, then drops to 4.9% at c = 1 while {W, S1, S2, C} reaches 67.0%.

## contrarian_red_team_ai: does consulting a contrarian red-team AI free {W, C} and raise alpha_H, or wash out the AI signal?
**It frees {W, C}, but only by washing out the AI signal: the two humans stop agreeing (P(W = C) falls to about 0.5) and alpha_H barely changes.**
- Mean {W, C}: 27.6% -> 75.3% -> 95.2% -> 97.2% -> 96.8% (c = 1). At c = 1, {W, C} is above 93% for every gate: LITERACY 93.4%, MAJORITY 97.6%, XOR 97.6%, AND 98.8%.
- Mean P(W = C): 0.760 -> 0.651 -> 0.581 -> 0.538 -> 0.518. At c = 1 every gate is near 0.5: LITERACY 0.536, MAJORITY 0.512, XOR 0.512, AND 0.512.
- Mean alpha_H: 60.2% -> 59.8% -> 59.4% -> 59.1% -> 58.8%. Mean alpha_AI: 39.8% -> 41.2%. The humans do not gain causal share.
- Mean E[phi_s] = 0 at every c. Mean E[Phi] falls 11.53 -> 5.20.
- At c = 1 the averaged AI input 0.5 S1 + 0.5 S2 is the constant 0.5, so the AI channel carries no information about the humans.

## ai_to_ai_crosscheck: does AI-to-AI mutual verification form a closed machine complex {S1, S2}?
**Yes, but not alone: at c = 1 the system splits into two separate complexes, {S1, S2} and {W, C}, each present in 100% of the stationary mass, for every gate. The machines take most of the causal share.**
- Mean {S1, S2}: 0% (c = 0) -> 76.0% -> 77.6% -> 90.6% -> 100% (c = 1). Mean {W, C}: 81.6% -> 76.9% -> 77.6% -> 90.6% -> 100%.
- Mean {W, S1, S2, C}: 1.2% -> 23.1% -> 22.4% -> 9.4% -> 0%.
- Mean alpha_AI: 43.2% -> 47.6% -> 51.1% -> 55.5% -> 62.4%. Mean alpha_H: 56.8% -> 37.6%.
- Mean E[phi_s] peaks at the intermediate blend: 0.0582 -> 0.0812 -> 0.0994 (c = 0.5) -> 0.0504 -> 0 (c = 1). At c = 1 the two complexes are separate, so the whole system is reducible.
- Mean P(W = C): 0.741 -> 0.650. At c = 1 all four gates give the same system: P(W = C) 0.650, alpha_AI 62.4%, alpha_S1 = alpha_S2 = 31.2%.

## PyPhi 2.0 audit
- Max stationary residual 1.3e-15; 0 exceptions, 0 warnings, 0 non-finite values.
- cm = ones vs minimal cm on all 60 systems: 8 differences, all with |d phi_s| = 0 and only Phi changed. Largest: ai_to_ai_crosscheck / XOR / c = 0, d Phi 18.015. cm = None gives the same 8 differences. This is the known cm over-specification pattern (Bug #28). No new bug, no new reproducer.
- Script note: the first run computed P(W = C) against S2 (node index 2) instead of C (node index 3), a leftover from the Wave 180 template. It was fixed and the sweep rerun; all numbers here come from the rerun.
