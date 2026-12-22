# Findings: Memory Persistence and Stateful AI Context Accumulation (W, S, C, M)

Wave 175. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps applied after mixing, exact minimal cm inferred from each TPM. 60 exact 4-node (W, S, C, M) systems: 3 memory architectures x 4 S gates x memory retention m in {0, 0.25, 0.5, 0.75, 1.0}. Node order W, S, C, M; M is the persistent memory / context store. Row field x is m. Max stationary residual 9.8e-16. No exceptions, warnings or non-finite values.

Gates of S: LITERACY g = 0.5 W + 0.5 C; MAJORITY g = MAJ(W, S, C); XOR g = W xor C; COOPTIVE g = AND(W, C). The gate name COOPTIVE is not defined anywhere else in the lab or sprint scripts, so it is implemented as AND(W, C); this assumption should be checked against the brief's intent.

Base mediated triad (Waves 152/166 style): W' = S, C' = S, S' = g.
- SELF_PERSISTING_AI_MEMORY: M' = m M + (1-m) S; S' = (1-m) g + m M; W' = C' = S.
- SHARED_HUMAN_AI_CONTEXT_LOG: M' = m M + (1-m) MAJ(W, S, C); W' = C' = (1-m) S + m M; S' = g.
- HUMAN_OWNED_PRIVATE_MEMORY: M' = m M + (1-m) (0.5 W + 0.5 C); W' = C' = (1-m) S + m M; S' = g.

Complex mass for a set counts the stationary mass of states in which that set is one of the complexes (several complexes can coexist, e.g. {M} alongside {W, S, C}). {W, C} is never a complex in any of the 60 systems (max 0.0%), because in the base triad the humans copy S and never read each other.

## Findings

**SELF_PERSISTING_AI_MEMORY: stateful AI memory forms a closed {S, M} complex and absorbs causal share from {W, C}, until full retention freezes M into a singleton.** Mean {S, M} complex mass rises 0.0% -> 40.2% -> 71.3% -> 83.1% (m = 0.75), while {W, S, C} falls 53.2% -> 6.8%. Mean alpha_S + alpha_M rises monotonically 59.6% -> 62.5% -> 66.4% -> 70.2% -> 74.6%, and mean alpha_H = alpha_W + alpha_C falls 40.4% -> 25.4%. At m = 1.0, M keeps its own state and S copies M, so M is a singleton complex in 100% of mass, {S, M} is 0%, phi_s = 0 and all gates are identical (alpha_S = alpha_M = 37.3%). P(W=C) stays 0.905 for all m because both humans copy S. Strict TRUE_MACRO is about 85% for m = 0.25 to 0.75 (CG* = SM) and 0% at m = 1.

**SHARED_HUMAN_AI_CONTEXT_LOG: a shared context log neither strengthens {W, C} nor creates a 4-node complex; causal share moves from S to M.** {W, C} is 0.0% throughout. The 4-node complex {W, S, C, M} appears only at m = 0.5 (mean 3.7%; XOR 5.1%, COOPTIVE 9.7%), and {W, C, M} reaches only a mean 3.5% (m = 0.25) and 5.1% (m = 0.5). {M} alone is a complex in 83.5% (m = 0.25), 77.7% (m = 0.5) and 100% (m >= 0.75). Mean alpha_S falls monotonically 36.2% -> 13.6%, alpha_M rises 13.9% -> 45.6%, and alpha_H falls 50.0% -> 40.8%. {W, S, C} falls 53.2% -> 0.0%. Mean P(W=C) dips from 0.905 to 0.809 at m = 0.5 and returns to 0.905 at m = 1, where humans read only the frozen M.

**HUMAN_OWNED_PRIVATE_MEMORY: human-owned memory does not shield {W, C} or alpha_H; it behaves much like the shared log and ends identically at m = 1.** {W, C} is 0.0% throughout. Human-side complexes appear only partially: {W, C, M} reaches a mean 26.2% at m = 0.25 (MAJORITY 58.4%, COOPTIVE 46.5%), and {W, S, C, M} a mean 18.2% at m = 0.5 (LITERACY 50.3%). Mean alpha_H falls monotonically 52.5% -> 47.6% -> 44.1% -> 42.8% -> 40.8%, while alpha_M rises 12.3% -> 45.6% and alpha_S falls 35.2% -> 13.6%. At m = 1.0 the shared-log and human-owned architectures are identical for every gate (M frozen, humans read M): alpha_M 45.6% > alpha_H 40.8%, {M} alone 100%. Mean P(W=C) dips to 0.796 at m = 0.5.

**PyPhi 2.0 audit:** 60/60 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 9.80e-16. cm = ones vs minimal cm on all 60 systems: phi_s identical everywhere; Phi differs in 1 system, SHARED_HUMAN_AI_CONTEXT_LOG MAJORITY m = 0.0 (delta 2.31). cm = None on a Substrate resolves to the all-ones matrix in all 60 systems, and cm = None vs cm = ones gives identical phi_s and Phi in every state, so the cm = None vs cm = ones check (Bug #28) shows no difference; the only sensitivity is the known cm over-specification effect already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py. No new reproducer was written. Observation: MAJORITY gives very large finite Phi at intermediate retention (mean E_Phi up to 505.2 for self-persisting MAJORITY at m = 0.25).

# Wave 175 means over 4 S gates

| regime | m | aW | aS | aC | aM | aH | aS+aM | P(W=C) | E_phi_s | E_Phi | TM strict | SM | WSC | WCM | WSCM | M alone | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SELF_PERSISTING_AI_MEMORY | 0.0 | 20.2% | 47.1% | 20.2% | 12.5% | 40.4% | 59.6% | 0.905 | 0.00000 | 5.76 | 30.8% | 0.0% | 53.2% | 0.0% | 0.0% | 0.0% | 42.0% |
| SELF_PERSISTING_AI_MEMORY | 0.25 | 18.7% | 42.3% | 18.7% | 20.2% | 37.5% | 62.5% | 0.905 | 0.02172 | 142.47 | 84.7% | 40.2% | 43.2% | 0.0% | 0.0% | 59.8% | 0.0% |
| SELF_PERSISTING_AI_MEMORY | 0.5 | 16.8% | 40.0% | 16.8% | 26.4% | 33.6% | 66.4% | 0.905 | 0.03248 | 98.01 | 85.0% | 71.3% | 22.0% | 0.0% | 0.0% | 28.7% | 0.0% |
| SELF_PERSISTING_AI_MEMORY | 0.75 | 14.9% | 38.8% | 14.9% | 31.4% | 29.8% | 70.2% | 0.905 | 0.01554 | 53.26 | 85.4% | 83.1% | 6.8% | 0.0% | 0.0% | 16.9% | 0.0% |
| SELF_PERSISTING_AI_MEMORY | 1.0 | 12.7% | 37.3% | 12.7% | 37.3% | 25.4% | 74.6% | 0.905 | 0.00000 | 2.36 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% |
| SHARED_HUMAN_AI_CONTEXT_LOG | 0.0 | 25.0% | 36.2% | 25.0% | 13.9% | 50.0% | 50.0% | 0.905 | 0.00000 | 7.97 | 16.8% | 0.0% | 53.2% | 0.0% | 0.0% | 0.0% | 39.7% |
| SHARED_HUMAN_AI_CONTEXT_LOG | 0.25 | 22.6% | 31.2% | 22.6% | 23.6% | 45.2% | 54.8% | 0.840 | 0.05299 | 128.00 | 25.1% | 0.0% | 46.1% | 3.5% | 0.0% | 83.5% | 0.0% |
| SHARED_HUMAN_AI_CONTEXT_LOG | 0.5 | 21.3% | 26.9% | 21.3% | 30.6% | 42.6% | 57.4% | 0.809 | 0.05378 | 142.10 | 31.4% | 0.0% | 37.7% | 5.1% | 3.7% | 77.7% | 0.0% |
| SHARED_HUMAN_AI_CONTEXT_LOG | 0.75 | 21.0% | 21.4% | 21.0% | 36.6% | 42.0% | 58.0% | 0.832 | 0.02198 | 86.02 | 16.2% | 0.0% | 35.8% | 0.0% | 0.0% | 100.0% | 0.0% |
| SHARED_HUMAN_AI_CONTEXT_LOG | 1.0 | 20.4% | 13.6% | 20.4% | 45.6% | 40.8% | 59.2% | 0.905 | 0.00000 | 4.45 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% |
| HUMAN_OWNED_PRIVATE_MEMORY | 0.0 | 26.2% | 35.2% | 26.2% | 12.3% | 52.5% | 47.5% | 0.905 | 0.00000 | 7.09 | 12.7% | 0.0% | 53.2% | 0.0% | 0.0% | 0.0% | 39.7% |
| HUMAN_OWNED_PRIVATE_MEMORY | 0.25 | 23.8% | 29.1% | 23.8% | 23.3% | 47.6% | 52.4% | 0.833 | 0.06750 | 40.81 | 15.7% | 0.0% | 46.5% | 26.2% | 2.0% | 71.8% | 0.0% |
| HUMAN_OWNED_PRIVATE_MEMORY | 0.5 | 22.1% | 24.8% | 22.1% | 31.0% | 44.1% | 55.9% | 0.796 | 0.07243 | 58.70 | 21.3% | 0.0% | 27.1% | 0.0% | 18.2% | 81.8% | 0.0% |
| HUMAN_OWNED_PRIVATE_MEMORY | 0.75 | 21.4% | 19.8% | 21.4% | 37.4% | 42.8% | 57.2% | 0.827 | 0.02672 | 35.29 | 12.3% | 0.0% | 35.3% | 0.0% | 0.0% | 100.0% | 0.0% |
| HUMAN_OWNED_PRIVATE_MEMORY | 1.0 | 20.4% | 13.6% | 20.4% | 45.6% | 40.8% | 59.2% | 0.905 | 0.00000 | 4.45 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% |
