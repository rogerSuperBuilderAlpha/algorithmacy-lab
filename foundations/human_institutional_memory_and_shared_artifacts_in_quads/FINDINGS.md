# Findings: Human Institutional Memory and Shared Artifacts in Quads (Wave 192, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- Nodes: W = 0, S = 1, M = 2, C = 3. P(W = C) compares nodes 0 and 3.
- 60 systems, 4 worker processes, 338.99 s; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.4e-15.
- At k = 0 the three regimes are the same system for every gate: mean P(W = C) 0.767, E[phi_s] 0, alpha_H 61.1%, alpha_S 26.4%, alpha_M 12.5%, {W, S, C} 64.0%, {W, C} 28.3%. The whole 4-node system has phi_s = 0 because M is a readout: nothing reads M.
- AND and OR give nearly the same results in every regime (De Morgan symmetry under noise).
- {S, M} never appears as a complex, and no state has an empty complex set, in any of the 60 systems.

## human_authored_shared_artifact: do humans reading their own shared record replace the AI?
**Yes, structurally. The AI drops out of the complex and {W, M, C} takes the place of {W, S, C}. The humans' combined share stays about the same; share moves from S to M.**
- Mean {W, S, C}: 64.0% (k = 0) -> 53.2% -> 13.2% -> 0% -> 0% (k = 1). Mean {W, M, C}: 0% -> 0% -> 38.8% -> 51.2% -> 63.7%.
- At k = 1 every gate has {W, M, C} dominant at 63.7%, with {W, C}, {W, M}, {M, C} at 12.1% each. This matches the baseline {W, S, C} structure with M in place of S.
- Mean alpha_S: 26.4% -> 24.0% -> 21.8% -> 18.3% -> 14.6%. Mean alpha_M: 12.5% -> 16.6% -> 20.3% -> 22.4% -> 24.7%.
- Mean alpha_H: 61.1% -> 59.4% -> 57.9% -> 59.2% -> 60.7%.
- Mean E[phi_s] peaks at the half blend: 0 -> 0.0289 -> 0.0594 (k = 0.5) -> 0.0291 -> 0.
- Mean P(W = C): 0.767 -> 0.715 (k = 0.5) -> 0.758 (k = 1).
- Mean {W, C}: 28.3% -> 44.7% -> 48.1% -> 48.8% -> 12.1%.

## rag_grounded_ai: does an AI that grounds itself in the shared record give the humans more say?
**No. The record gets tied into the whole system {W, S, M, C}, and the human share falls.**
- Mean {W, C}: 28.3% -> 75.9% (k = 0.25) -> 66.5% -> 33.3% -> 28.3% (k = 1). Partial grounding frees {W, C}; full grounding does not.
- Mean {W, S, M, C}: 0% through k = 0.5, 45.3% (k = 0.75), 42.0% (k = 1). At k = 1 it is dominant for all four gates (AND/OR/XOR 42.0%, MAJORITY 42.0%).
- Mean {W, M, C}: 0% at every k. The humans and the record never form a complex without the AI.
- Mean alpha_H: 61.1% -> 58.5% -> 56.5% -> 54.9% -> 52.8%. Mean alpha_S: 26.4% -> 24.8%. Mean alpha_M: 12.5% -> 22.4%.
- Mean E[phi_s]: 0 -> 0.0315 -> 0.0699 -> 0.1414 (k = 0.75) -> 0.1242.
- Mean P(W = C): 0.767 -> 0.702.
- At k = 1 the AI copies M, so all four gates give the same system: P(W = C) 0.702, {W, S, M, C} 42.0%.

## ai_authored_documentation: what happens when the AI writes the record that humans read?
**The record becomes an extension of the AI. Human share falls the most of the three regimes, and at k = 1 the full complex {W, S, M, C} is dominant for three of four gates.**
- Mean alpha_H: 61.1% -> 56.9% -> 53.7% -> 52.7% -> 51.3%. Mean alpha_M: 12.5% -> 25.0%. Mean alpha_S: 26.4% -> 23.7%.
- Mean {W, C}: 28.3% -> 43.4% -> 73.7% -> 87.7% (k = 0.75) -> 42.8%.
- Mean {W, S, M, C}: 0% through k = 0.5, 10.0% (k = 0.75), 49.6% (k = 1). At k = 1 it is dominant for AND (54.7%), OR (54.7%) and MAJORITY (58.2%); XOR stays {W, C} dominant (52.6%, {W, S, M, C} 30.8%).
- Mean {W, M, C}: 0% at every k.
- Mean E[phi_s]: 0 -> 0.0294 -> 0.0635 -> 0.0863 -> 0.0907.
- Mean P(W = C): 0.767 -> 0.726.

## Comparison at k = 1
| Regime | {W, M, C} | {W, S, M, C} | {W, C} | alpha_H | alpha_S | alpha_M | E[phi_s] |
|---|---|---|---|---|---|---|---|
| human_authored_shared_artifact | 63.7% | 0% | 12.1% | 60.7% | 14.6% | 24.7% | 0 |
| rag_grounded_ai | 0% | 42.0% | 28.3% | 52.8% | 24.8% | 22.4% | 0.1242 |
| ai_authored_documentation | 0% | 49.6% | 42.8% | 51.3% | 23.7% | 25.0% | 0.0907 |

Only the human-authored record puts the record inside a human complex. When the AI reads or writes the record, the record is absorbed into the full four-node complex and the human share drops by about 8 to 10 points.

## PyPhi 2.0 audit
- Max stationary residual 1.4e-15; 0 exceptions, 0 warnings, 0 non-finite values.
- cm = ones vs minimal cm on all 60 systems: 23 differences, all with |d phi_s| = 0 and only Phi changed. Largest: human_authored_shared_artifact / OR / k = 1, d Phi 1.621. cm = None gives the same 23 differences. This is the known cm over-specification pattern (Bug #28). No new bug, no new reproducer.
