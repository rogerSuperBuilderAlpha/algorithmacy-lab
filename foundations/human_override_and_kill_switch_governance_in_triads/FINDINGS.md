# Findings: Human Override and Kill-Switch Governance in Triads (Wave 196, IIT 4.0 2026)

- PyPhi 2.0 main `929093f0` (2.0.0rc5.dev206+g929093f0); formalism IIT_4_0_2026; eps = 0.05 on all nodes; minimal cm.
- 90 systems (W, S, C), 4 worker processes, 97.9 s; 0 errors, 0 warnings, every stationary distribution unique; max stationary residual 1.4e-15.
- At v = 0 the three mechanisms are identical for every gate: mean P(W = C) 0.752, E[phi_s] 0.1074, alpha_S 35.2%, alpha_H 64.8%, {W, S, C} present 59.1%, {W, C} present 34.8%.
- No state has an empty complex set in any of the 90 systems. {W} and {C} never appear as complexes. {S} appears only for MAJORITY.

## unanimous_human_veto: when both humans agree, they override S
**Yes. {W, C} becomes present in every state, the human share rises, and at v = 1 the triad splits (phi_s = 0) because S no longer affects the humans when they agree.**
- Mean {W, C} present: 34.8% (v = 0) -> 34.2% -> 39.1% -> 79.3% -> 100% (v = 0.8) -> 100% (v = 1). Mean {W, S, C} present: 59.1% -> 20.7% -> 0% -> 0%.
- Mean alpha_H: 64.8% -> 66.7% -> 68.6% -> 70.4% -> 72.1% -> 74.0%. Mean alpha_S: 35.2% -> 26.0%.
- Mean E[phi_s]: 0.1074 -> 0.1059 -> 0.1052 -> 0.0771 -> 0.0361 -> 0.
- Mean P(W = C): 0.752 -> 0.840.
- At v = 1 all five gates give the same TPM: P(W = C) 0.840, {W, C} 100%. alpha_H is 77.5% for AND/OR, 73.0% for XOR/XNOR, 69.0% for MAJORITY.

## unilateral_kill_switch: W forces S off when W = 0
**No. The triad stays integrated, S keeps its share, and the human share barely moves. The effect is asymmetric: W gains share and C loses it.**
- Mean {W, S, C} present: 59.1% -> 58.3% -> 57.3% -> 56.1% -> 54.6% -> 65.4% (v = 1). Mean {W, C} present: 34.8% -> 31.7%.
- Mean alpha_S: 35.2% -> 33.8%. Mean alpha_H: 64.8% -> 66.2%.
- Mean alpha_W: 32.4% -> 35.2%. Mean alpha_C: 32.4% -> 31.0%. For OR at v = 1, alpha_W is 39.4% and alpha_C is 25.6%.
- Mean E[phi_s]: 0.1074 -> 0.1167. Mean P(W = C): 0.752 -> 0.766.
- AND is unchanged at every v, because AND(W, C) is already 0 whenever W = 0.
- XNOR at v = 1 equals the AND baseline exactly.

## mutual_veto_gate: S fires only when both humans are 1
**Only for XOR. At v = 1, OR, XNOR and MAJORITY become exactly the AND baseline, AND never changes, and only XOR frees {W, C}.**
- AND is unchanged at every v, because AND(W, C) * W * C = AND(W, C).
- At v = 1, OR, XNOR and MAJORITY each have the same TPM as the AND baseline: {W, S, C} present 71.4%, {W, C} 28.6%, alpha_H 68.1%.
- XOR at v = 1 forces S off in every state: {W, C} present 100%, E[phi_s] 0, alpha_H 71.1%, P(W = C) 0.795.
- Mean {W, C} present: 34.8% -> 34.4% -> 35.3% -> 50.6% -> 52.6% -> 42.9% (v = 1).
- Mean alpha_H: 64.8% -> 68.7%. Mean alpha_S: 35.2% -> 31.3%.
- Mean E[phi_s]: 0.1074 -> 0.1166 (v = 0.2) -> 0.0959 (v = 1).

## Comparison at v = 1 (means over 5 gates)
| Mechanism | {W, C} present | {W, S, C} present | alpha_H | alpha_S | E[phi_s] | P(W = C) |
|---|---|---|---|---|---|---|
| baseline (v = 0) | 34.8% | 59.1% | 64.8% | 35.2% | 0.1074 | 0.752 |
| unanimous_human_veto | 100% | 0% | 74.0% | 26.0% | 0 | 0.840 |
| unilateral_kill_switch | 31.7% | 65.4% | 66.2% | 33.8% | 0.1167 | 0.766 |
| mutual_veto_gate | 42.9% | 57.1% | 68.7% | 31.3% | 0.0959 | 0.790 |

Only the unanimous human veto reliably restores {W, C} and moves causal share to the humans. A one-sided kill switch leaves the AI inside the triad, and a mutual veto gate mostly turns the AI into an AND gate.

## PyPhi 2.0 audit
- Max stationary residual 1.4e-15; 0 exceptions, 0 warnings, 0 non-unique stationary distributions.
- cm = ones vs minimal cm on all 90 systems: 4 differences, all in unanimous_human_veto (XOR v = 0.2 and 0.4, XNOR v = 0.2 and 0.4), and all only in E[Phi] (largest |d Phi| 0.084). In those systems the minimal cm has S not connected to itself. This is the known cm over-specification pattern (Bug #28). No new bug, no new reproducer.
