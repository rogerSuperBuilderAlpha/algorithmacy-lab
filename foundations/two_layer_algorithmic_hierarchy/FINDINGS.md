# Findings — Two-Layer Algorithmic Hierarchies (W, A1, A2, C)

PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05. 48 systems: 4 architectures × 4 gates × λ ∈ {0.25, 0.5, 1.0}, 16 states each. Nodes 0 = W, 1 = A1, 2 = A2, 3 = C. The connectivity matrix is the exact minimal connectivity inferred from each TPM.

## Architecture definitions
- PAIRED_COPILOTS: W' = A1, C' = A2, A1' = (1 − λ)·W + λ·gate(W, A2), A2' = (1 − λ)·C + λ·gate(C, A1).
- SUPERVISOR_AI: A1' = gate(W, C), A2' = λ·gate(A1, W) + (1 − λ)·A1, W' = A2, C' = A2.
- SERIAL_PIPELINE: W' = A2, C' = A2, A1' = λ·gate(W, C) + (1 − λ)·W, A2' = λ·gate(A1, C) + (1 − λ)·A1.
- DUAL_PARALLEL_AI: A1' = gate(W, C), A2' = gate(W, C), W' = (1 − λ/2)·A1 + (λ/2)·A2, C' = (1 − λ/2)·A2 + (λ/2)·A1.
- MAJ: the 2-input MAJ(x, y) is the 3-input MAJ(x, y, self), equal to 1 iff x + y + the node's own current state ≥ 2.
- Noise: P(node' = 1) = (1 − ε)·q + ε·(1 − q) on the (possibly blended) target q.

## Complex categories
Substrate.complexes per state, weighted by π. Priority: full 4 if any complex has 4 nodes; else triad 3 if any has 3; else pure AI if {A1, A2} is a complex; else human-copilot dyad if {W, A1} or {C, A2} is a complex; else other dyad if any size-2 complex exists; else singleton/empty. A state can contain two disjoint dyads (for example both {W, A1} and {A2, C}); the per-complex masses are listed separately.

## All 48 systems
| Architecture | Gate | λ | E_π[φ_s] | E_π[Φ] | full 4 | pure AI {A1,A2} | human-copilot dyad | other dyad | triad 3 | singleton/empty | α_W | α_A1 | α_A2 | α_C | α_AI | top complexes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PAIRED_COPILOTS | AND | 0.25 | 0.0059 | 5.985 | 2.2% | 0.0% | 97.8% | 0.0% | 0.0% | 0.0% | 0.240 | 0.260 | 0.260 | 0.240 | 0.520 | {A2,C} 97.8%; {W,A1} 97.8%; {W,A1,A2,C} 2.2% |
| PAIRED_COPILOTS | AND | 0.5 | 0.0022 | 4.873 | 1.0% | 0.0% | 99.0% | 0.0% | 0.0% | 0.0% | 0.230 | 0.270 | 0.270 | 0.230 | 0.539 | {A2,C} 99.0%; {W,A1} 99.0%; {W,A1,A2,C} 1.0% |
| PAIRED_COPILOTS | AND | 1.0 | 0.0003 | 2.708 | 0.2% | 0.7% | 17.1% | 0.0% | 0.0% | 81.9% | 0.213 | 0.287 | 0.287 | 0.213 | 0.574 | {W,A1} 8.9%; {A2,C} 8.9%; {A1,A2} 0.7% |
| PAIRED_COPILOTS | OR | 0.25 | 0.0059 | 5.985 | 2.2% | 0.0% | 97.8% | 0.0% | 0.0% | 0.0% | 0.240 | 0.260 | 0.260 | 0.240 | 0.520 | {A2,C} 97.8%; {W,A1} 97.8%; {W,A1,A2,C} 2.2% |
| PAIRED_COPILOTS | OR | 0.5 | 0.0022 | 4.873 | 1.0% | 0.0% | 99.0% | 0.0% | 0.0% | 0.0% | 0.230 | 0.270 | 0.270 | 0.230 | 0.539 | {A2,C} 99.0%; {W,A1} 99.0%; {W,A1,A2,C} 1.0% |
| PAIRED_COPILOTS | OR | 1.0 | 0.0003 | 2.761 | 0.2% | 0.7% | 17.1% | 0.0% | 0.0% | 81.9% | 0.213 | 0.287 | 0.287 | 0.213 | 0.574 | {W,A1} 8.9%; {A2,C} 8.9%; {A1,A2} 0.7% |
| PAIRED_COPILOTS | XOR | 0.25 | 0.0185 | 5.191 | 6.2% | 0.0% | 93.8% | 0.0% | 0.0% | 0.0% | 0.243 | 0.257 | 0.257 | 0.243 | 0.513 | {A2,C} 93.8%; {W,A1} 93.8%; {W,A1,A2,C} 6.2% |
| PAIRED_COPILOTS | XOR | 0.5 | 0.0185 | 2.661 | 6.2% | 37.5% | 31.2% | 0.0% | 25.0% | 0.0% | 0.235 | 0.265 | 0.265 | 0.235 | 0.530 | {A1,A2} 37.5%; {W,A1} 18.8%; {A2,C} 18.8% |
| PAIRED_COPILOTS | XOR | 1.0 | 0.2960 | 3.922 | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.199 | 0.301 | 0.301 | 0.199 | 0.601 | {W,A1,A2,C} 100.0% |
| PAIRED_COPILOTS | MAJ | 0.25 | 0.0290 | 11.949 | 10.0% | 0.0% | 90.0% | 0.0% | 0.0% | 0.0% | 0.224 | 0.276 | 0.276 | 0.224 | 0.553 | {A2,C} 90.0%; {W,A1} 90.0%; {W,A1,A2,C} 10.0% |
| PAIRED_COPILOTS | MAJ | 0.5 | 0.0201 | 24.132 | 7.5% | 0.0% | 92.5% | 0.0% | 0.0% | 0.0% | 0.201 | 0.299 | 0.299 | 0.201 | 0.597 | {A2,C} 92.5%; {W,A1} 92.5%; {W,A1,A2,C} 7.5% |
| PAIRED_COPILOTS | MAJ | 1.0 | 0.0072 | 64.524 | 4.0% | 0.0% | 12.0% | 0.0% | 0.0% | 84.0% | 0.174 | 0.326 | 0.326 | 0.174 | 0.652 | {A2} 12.0%; {A1} 12.0%; {A2,C} 8.0% |
| SUPERVISOR_AI | AND | 0.25 | 0.0176 | 3.579 | 5.4% | 0.0% | 0.0% | 0.0% | 24.2% | 70.4% | 0.223 | 0.204 | 0.366 | 0.208 | 0.569 | {W,A1,A2} 15.9%; {A1,A2,C} 8.3%; {W,A1,A2,C} 5.4% |
| SUPERVISOR_AI | AND | 0.5 | 0.0122 | 3.173 | 4.3% | 0.0% | 0.0% | 12.5% | 17.4% | 65.8% | 0.238 | 0.183 | 0.370 | 0.209 | 0.553 | {W,A1,A2} 12.7%; {W,A2} 12.5%; {A1,A2,C} 4.8% |
| SUPERVISOR_AI | AND | 1.0 | 0.0026 | 3.053 | 0.8% | 0.0% | 0.0% | 9.0% | 9.6% | 80.6% | 0.270 | 0.149 | 0.367 | 0.214 | 0.516 | {A1,A2,C} 9.6%; {W,A2} 9.0%; {W,A1,A2,C} 0.8% |
| SUPERVISOR_AI | OR | 0.25 | 0.0176 | 3.521 | 5.4% | 0.0% | 0.0% | 0.0% | 24.2% | 70.4% | 0.223 | 0.204 | 0.366 | 0.208 | 0.569 | {W,A1,A2} 15.9%; {A1,A2,C} 8.3%; {W,A1,A2,C} 5.4% |
| SUPERVISOR_AI | OR | 0.5 | 0.0122 | 3.107 | 4.3% | 0.0% | 0.0% | 12.5% | 17.4% | 65.8% | 0.238 | 0.183 | 0.370 | 0.209 | 0.553 | {W,A1,A2} 12.7%; {W,A2} 12.5%; {A1,A2,C} 4.8% |
| SUPERVISOR_AI | OR | 1.0 | 0.0026 | 2.917 | 0.8% | 0.0% | 0.0% | 9.0% | 9.6% | 80.6% | 0.270 | 0.149 | 0.367 | 0.214 | 0.516 | {A1,A2,C} 9.6%; {W,A2} 9.0%; {W,A1,A2,C} 0.8% |
| SUPERVISOR_AI | XOR | 0.25 | 0.2968 | 2.322 | 90.5% | 0.0% | 0.0% | 4.8% | 0.0% | 4.8% | 0.203 | 0.239 | 0.365 | 0.194 | 0.603 | {W,A1,A2,C} 90.5%; {W,A2} 4.8% |
| SUPERVISOR_AI | XOR | 0.5 | 0.1959 | 2.094 | 66.2% | 0.0% | 0.0% | 33.8% | 0.0% | 0.0% | 0.216 | 0.229 | 0.357 | 0.198 | 0.586 | {W,A1,A2,C} 66.2%; {W,A2} 33.8% |
| SUPERVISOR_AI | XOR | 1.0 | 0.2679 | 1.508 | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% | 0.236 | 0.230 | 0.348 | 0.186 | 0.578 | {W,A1,A2,C} 90.5% |
| SUPERVISOR_AI | MAJ | 0.25 | 0.0627 | 14.764 | 0.0% | 0.0% | 0.0% | 12.0% | 36.8% | 51.2% | 0.210 | 0.271 | 0.327 | 0.192 | 0.598 | {W,A1,A2} 32.1%; {W,A2} 12.0%; {A1,A2,C} 4.8% |
| SUPERVISOR_AI | MAJ | 0.5 | 0.0181 | 27.384 | 0.0% | 0.0% | 0.0% | 8.4% | 30.1% | 61.6% | 0.222 | 0.258 | 0.333 | 0.187 | 0.592 | {A1,A2,C} 16.2%; {W,A1,A2} 13.8%; {W,A2} 8.4% |
| SUPERVISOR_AI | MAJ | 1.0 | 0.0000 | 79.225 | 0.0% | 0.0% | 0.0% | 13.7% | 8.6% | 77.7% | 0.237 | 0.239 | 0.348 | 0.175 | 0.587 | {W,A2} 13.7%; {A1} 5.4%; {W,A1,A2} 4.5% |
| SERIAL_PIPELINE | AND | 0.25 | 0.0175 | 3.061 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.242 | 0.228 | 0.364 | 0.166 | 0.591 | {W,A1,A2} 100.0% |
| SERIAL_PIPELINE | AND | 0.5 | 0.0132 | 3.042 | 1.4% | 0.0% | 3.4% | 0.0% | 95.2% | 0.0% | 0.232 | 0.202 | 0.363 | 0.203 | 0.565 | {W,A1,A2} 95.2%; {A2,C} 3.4%; {W,A1,A2,C} 1.4% |
| SERIAL_PIPELINE | AND | 1.0 | 0.0026 | 3.053 | 0.8% | 0.0% | 9.0% | 0.0% | 9.6% | 80.6% | 0.214 | 0.149 | 0.367 | 0.270 | 0.516 | {W,A1,A2} 9.6%; {A2,C} 9.0%; {W,A1,A2,C} 0.8% |
| SERIAL_PIPELINE | OR | 0.25 | 0.0175 | 3.059 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.242 | 0.228 | 0.364 | 0.166 | 0.591 | {W,A1,A2} 100.0% |
| SERIAL_PIPELINE | OR | 0.5 | 0.0132 | 3.040 | 1.4% | 0.0% | 3.4% | 0.0% | 95.2% | 0.0% | 0.232 | 0.202 | 0.363 | 0.203 | 0.565 | {W,A1,A2} 95.2%; {A2,C} 3.4%; {W,A1,A2,C} 1.4% |
| SERIAL_PIPELINE | OR | 1.0 | 0.0026 | 2.917 | 0.8% | 0.0% | 9.0% | 0.0% | 9.6% | 80.6% | 0.214 | 0.149 | 0.367 | 0.270 | 0.516 | {W,A1,A2} 9.6%; {A2,C} 9.0%; {W,A1,A2,C} 0.8% |
| SERIAL_PIPELINE | XOR | 0.25 | 0.0921 | 2.554 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.242 | 0.225 | 0.378 | 0.155 | 0.603 | {W,A1,A2} 100.0% |
| SERIAL_PIPELINE | XOR | 0.5 | 0.1712 | 2.081 | 57.8% | 0.0% | 37.4% | 0.0% | 4.8% | 0.0% | 0.229 | 0.207 | 0.380 | 0.184 | 0.587 | {W,A1,A2,C} 57.8%; {A2,C} 37.4%; {W,A1,A2} 4.8% |
| SERIAL_PIPELINE | XOR | 1.0 | 0.2679 | 1.508 | 90.5% | 0.0% | 0.0% | 0.0% | 0.0% | 9.5% | 0.186 | 0.230 | 0.348 | 0.236 | 0.578 | {W,A1,A2,C} 90.5% |
| SERIAL_PIPELINE | MAJ | 0.25 | 0.0123 | 5.876 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.228 | 0.242 | 0.362 | 0.168 | 0.604 | {W,A1,A2} 100.0% |
| SERIAL_PIPELINE | MAJ | 0.5 | 0.0177 | 9.937 | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.207 | 0.240 | 0.354 | 0.198 | 0.594 | {W,A1,A2} 100.0% |
| SERIAL_PIPELINE | MAJ | 1.0 | 0.0000 | 79.225 | 0.0% | 0.0% | 13.7% | 0.0% | 8.6% | 77.7% | 0.175 | 0.239 | 0.348 | 0.237 | 0.587 | {A2,C} 13.7%; {A1} 5.4%; {A1,A2,C} 4.5% |
| DUAL_PARALLEL_AI | AND | 0.25 | 0.0023 | 4.086 | 0.8% | 0.0% | 23.9% | 0.0% | 0.0% | 75.3% | 0.259 | 0.241 | 0.241 | 0.259 | 0.481 | {A2,C} 16.2%; {W,A1} 16.2%; {W,A1,A2,C} 0.8% |
| DUAL_PARALLEL_AI | AND | 0.5 | 0.0042 | 4.441 | 1.4% | 0.0% | 25.3% | 0.0% | 0.0% | 73.3% | 0.253 | 0.247 | 0.247 | 0.253 | 0.493 | {W,A1} 18.1%; {A2,C} 18.1%; {W,A1,A2,C} 1.4% |
| DUAL_PARALLEL_AI | AND | 1.0 | 0.0060 | 5.186 | 2.0% | 0.0% | 0.6% | 0.6% | 13.5% | 83.2% | 0.246 | 0.254 | 0.254 | 0.246 | 0.508 | {W,A1,A2} 6.0%; {A1,A2,C} 6.0%; {W,A1,A2,C} 2.0% |
| DUAL_PARALLEL_AI | OR | 0.25 | 0.0023 | 4.119 | 0.8% | 0.0% | 23.9% | 0.0% | 0.0% | 75.3% | 0.259 | 0.241 | 0.241 | 0.259 | 0.481 | {W,A1} 16.2%; {A2,C} 16.2%; {W,A1,A2,C} 0.8% |
| DUAL_PARALLEL_AI | OR | 0.5 | 0.0042 | 4.409 | 1.4% | 0.0% | 25.3% | 0.0% | 0.0% | 73.3% | 0.253 | 0.247 | 0.247 | 0.253 | 0.493 | {A2,C} 18.1%; {W,A1} 18.1%; {W,A1,A2,C} 1.4% |
| DUAL_PARALLEL_AI | OR | 1.0 | 0.0060 | 5.186 | 2.0% | 0.0% | 0.6% | 0.6% | 13.5% | 83.2% | 0.246 | 0.254 | 0.254 | 0.246 | 0.508 | {A1,A2,C} 6.0%; {W,A1,A2} 6.0%; {W,A1,A2,C} 2.0% |
| DUAL_PARALLEL_AI | XOR | 0.25 | 0.2323 | 2.460 | 78.5% | 0.0% | 0.0% | 0.0% | 0.0% | 21.5% | 0.240 | 0.260 | 0.260 | 0.240 | 0.520 | {W,A1,A2,C} 78.5% |
| DUAL_PARALLEL_AI | XOR | 0.5 | 0.2346 | 3.352 | 79.3% | 0.0% | 0.0% | 0.0% | 0.0% | 20.7% | 0.234 | 0.266 | 0.266 | 0.234 | 0.532 | {W,A1,A2,C} 79.3% |
| DUAL_PARALLEL_AI | XOR | 1.0 | 0.2321 | 5.483 | 78.4% | 0.0% | 0.0% | 0.0% | 8.2% | 13.3% | 0.227 | 0.273 | 0.273 | 0.227 | 0.545 | {W,A1,A2,C} 78.4%; {W,A2,C} 4.1%; {W,A1,C} 4.1% |
| DUAL_PARALLEL_AI | MAJ | 0.25 | 0.0237 | 34.801 | 8.0% | 0.0% | 12.0% | 0.0% | 0.0% | 80.0% | 0.229 | 0.271 | 0.271 | 0.229 | 0.542 | {A2} 14.3%; {A1} 14.3%; {W,A1,A2,C} 8.0% |
| DUAL_PARALLEL_AI | MAJ | 0.5 | 0.0322 | 39.990 | 10.9% | 0.0% | 11.0% | 0.0% | 0.0% | 78.1% | 0.226 | 0.274 | 0.274 | 0.226 | 0.548 | {A2} 13.5%; {A1} 13.5%; {W,A1,A2,C} 10.9% |
| DUAL_PARALLEL_AI | MAJ | 1.0 | 0.0390 | 58.007 | 13.2% | 0.0% | 1.1% | 1.1% | 9.1% | 75.5% | 0.225 | 0.275 | 0.275 | 0.225 | 0.551 | {W,A1,A2,C} 13.2%; {A2} 11.8%; {A1} 11.8% |

## Means by architecture (12 systems each)
| Architecture | full 4 | pure AI | human-copilot dyad | other dyad | triad 3 | singleton/empty | E_π[φ_s] | E_π[Φ] | α_AI | α_H | max pure AI | max human-copilot dyad |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PAIRED_COPILOTS | 11.7% | 3.2% | 62.3% | 0.0% | 2.1% | 20.7% | 0.0338 | 11.630 | 0.559 | 0.441 | 37.5% | 99.0% |
| SUPERVISOR_AI | 22.3% | 0.0% | 0.0% | 9.6% | 14.8% | 53.2% | 0.0755 | 12.221 | 0.568 | 0.432 | 0.0% | 0.0% |
| SERIAL_PIPELINE | 12.7% | 0.0% | 6.3% | 0.0% | 60.3% | 20.7% | 0.0523 | 9.946 | 0.575 | 0.425 | 0.0% | 37.4% |
| DUAL_PARALLEL_AI | 23.1% | 0.0% | 10.3% | 0.2% | 3.7% | 62.7% | 0.0682 | 14.293 | 0.517 | 0.483 | 0.0% | 25.3% |

## Findings
1. Pure-AI complex capture is rare. {A1, A2} is the main complex only in PAIRED_COPILOTS with XOR at λ = 0.5 (37.5% of stationary mass), plus 0.7% in PAIRED_COPILOTS AND/OR at λ = 1.0. SUPERVISOR_AI, SERIAL_PIPELINE and DUAL_PARALLEL_AI never produce a pure-AI complex.
2. PAIRED_COPILOTS preserves human-copilot dyadic autonomy at weak and medium coupling: at λ = 0.25 and 0.5 the two disjoint dyads {W, A1} and {A2, C} hold 90–99% of mass for AND, OR and MAJ (XOR at λ = 0.25: 93.8%). At λ = 1.0, AND, OR and MAJ collapse to singleton/empty (81.9–84.0%), while XOR fuses into the full 4-node complex (100%).
3. SERIAL_PIPELINE is dominated by the triadic complex {W, A1, A2}, which excludes C: 100% at λ = 0.25 for all gates, and 95–100% at λ = 0.5 for AND, OR and MAJ. XOR at λ = 1.0 fuses to the full complex (90.5%).
4. SUPERVISOR_AI mostly yields singleton/empty complexes (mean 53.2%), with triads {W, A1, A2} or {A1, A2, C} for AND, OR and MAJ. XOR keeps the full complex at 66–90.5%.
5. DUAL_PARALLEL_AI is mostly singleton/empty for AND, OR and MAJ (73–83%), while XOR keeps the full complex at about 78–79% for all λ.
6. Full 4-node fusion happens mainly with XOR: PAIRED_COPILOTS XOR λ = 1.0 (100%), SUPERVISOR_AI XOR (66–90.5%), SERIAL_PIPELINE XOR λ = 1.0 (90.5%), DUAL_PARALLEL_AI XOR (78–79%).
7. AI causal share: α_AI ranges from 0.481 to 0.652 across the 48 systems. In most architectures it is above the single-algorithm triad range of about 0.45–0.50; DUAL_PARALLEL_AI AND/OR at λ = 0.25 are lowest (0.481). Two AI agents together carry more causal share than one mediator, but this does not translate into pure-AI complex capture.

## PyPhi 2.0 audit
No exceptions, warnings-as-errors, non-finite values or stationary residuals: 0 recorded issues. One 4-node full CES took 0.078 s. No new PyPhi 2.0 bug was found, so no reproducer was written.
