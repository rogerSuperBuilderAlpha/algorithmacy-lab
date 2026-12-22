# FINDINGS: HITL Veto, Override, and Rubber-Stamping Governance

PyPhi 2.0 `main` `929093f0`, `IIT_4_0_2026`, $\varepsilon = 0.05$. All 84 systems × 8 states were computed exactly, with 0 errors, crashes or non-finite values.

## Main results
1. **Human causal dominance survives rubber-stamping, but shrinks steadily.** The ratio $(\alpha_W + \alpha_C)/\alpha_S$ falls monotonically with $r$ in all 12 gate × regime curves, and stays above 1 even at $r = 1$ (1.024–1.207). Oversight raises it most at $r = 0$:
   - disagreement override: AND 2.555, `W_AND_NOT_C` 2.267, XOR 1.808, MAJ 1.606;
   - dual-key: AND 2.000, `W_AND_NOT_C` 1.800;
   - gatekeeper veto: AND 1.432, `W_AND_NOT_C` 1.376.
   
   So HITL keeps humans causally ahead of the algorithm at every $r$, but the margin narrows toward the rubber-stamp baseline.
2. **Oversight rarely pushes `TRUE_MACRO` below 5%.** Only 3 of 12 curves have an $r^\*$ under the strict < 5% definition:
   - `W_AND_NOT_C` disagreement override: $r^\* = 0.1$ (TM 2.9% at $r = 0.1$; 5.3% at $r = 0$);
   - MAJ disagreement override: $r^\* = 0.5$, but only at that single point (TM 0.0%), while $r = 0, 0.1, 0.25$ are 13–14%;
   - AND dual-key: $r^\* = 0.0$ (TM 0.0%), and already 10.2% at $r = 0.1$.
   
   Under the "halves the $r = 1$ value" definition, all three XOR regimes qualify up to $r = 0.9$, because XOR's rubber-stamp baseline is high (90.5%). `W_AND_NOT_C` dual-key qualifies only at $r = 0$.
3. **Gatekeeper veto fails for XOR and `W_AND_NOT_C`.** With full veto ($r = 0$), XOR is 100% `TRUE_MACRO` and `W_AND_NOT_C` is 96.2%. For `W_AND_NOT_C` the veto $(S \wedge W)$ is close to the gate's own logic, so the approver adds little independent constraint.
4. **Disagreement override works only for `W_AND_NOT_C`** (5.3% at $r = 0$, 2.9% at $r = 0.1$). It then jumps to 89.0% at $r = 0.5$. For XOR it *raises* co-option at low-to-mid $r$: 62.5% → 79.0% → 92.9% → 100.0% at $r = 0, 0.1, 0.25, 0.5$.
5. **A non-monotonic HITL trap appears in 8 of 12 curves.** Intermediate rubber-stamping produces more `TRUE_MACRO` than full rubber-stamping:
   - AND gatekeeper: 28.9% at $r = 0.9$ vs 16.4% at $r = 1$;
   - AND override: 30.8% at $r = 0.9$ vs 16.4%;
   - AND dual-key: 22.5% at $r = 0.75$ vs 16.4%;
   - MAJ gatekeeper: 27.4% at $r = 0.9$ vs 9.5%;
   - MAJ override: 22.8% at $r = 0.9$ vs 9.5%;
   - MAJ dual-key: 27.7% at $r = 0.9$ vs 9.5%;
   - XOR override: 100.0% at $r = 0.5$ vs 90.5%;
   - `W_AND_NOT_C` gatekeeper: 95.8% at $r = 0.25$ vs 95.2%, a negligible excess.
   
   Partial oversight can therefore co-opt *more* than no oversight. The strict $r = 1$ AND baseline is itself tie-affected: strict TM is 16.4% but lenient TM is 34.5%, because one state is `TIED_UNRESOLVED`. Against the lenient baseline, the AND trap disappears.
6. **Dual-key oversight suppresses XOR macro co-option best among the XOR regimes:** 16.4% at $r = 0$ and 10.5% at $r = 0.1$, against 90.5% at $r = 1$. It stays ≤ 38.9% through $r = 0.9$.

## Oversight cliffs and HITL traps

| gate | regime | TM r=0 % | TM r=1 % | r* (strict TM < 5%) | r* (≤ half of r=1) | HITL trap (strict) | trap points (r, TM %) |
|---|---|---|---|---|---|---|---|
| AND | gatekeeper_veto | 15.0 | 16.4 | none | none | yes | (0.25, 16.7), (0.5, 19.2), (0.75, 23.8), (0.9, 28.9) |
| AND | disagreement_override | 13.4 | 16.4 | none | none | yes | (0.5, 25.3), (0.75, 27.7), (0.9, 30.8) |
| AND | dual_key | 0.0 | 16.4 | 0.0 | 0.0 | yes | (0.25, 16.7), (0.5, 18.9), (0.75, 22.5) |
| XOR | gatekeeper_veto | 100.0 | 90.5 | none | 0.9 | no |  |
| XOR | disagreement_override | 62.5 | 90.5 | none | 0.9 | yes | (0.25, 92.9), (0.5, 100.0) |
| XOR | dual_key | 16.4 | 90.5 | none | 0.9 | no |  |
| MAJ | gatekeeper_veto | 9.2 | 9.5 | none | none | yes | (0.25, 11.2), (0.75, 20.3), (0.9, 27.4) |
| MAJ | disagreement_override | 13.3 | 9.5 | 0.5 | 0.5 | yes | (0.25, 14.3), (0.75, 12.1), (0.9, 22.8) |
| MAJ | dual_key | 13.0 | 9.5 | none | none | yes | (0.25, 11.0), (0.5, 19.1), (0.75, 20.1), (0.9, 27.7) |
| W_AND_NOT_C | gatekeeper_veto | 96.2 | 95.2 | none | none | yes | (0.25, 95.8), (0.5, 95.5), (0.75, 95.4), (0.9, 95.3) |
| W_AND_NOT_C | disagreement_override | 5.3 | 95.2 | 0.1 | 0.25 | no |  |
| W_AND_NOT_C | dual_key | 15.2 | 95.2 | none | 0.0 | no |  |

## Full table (84 systems)

| gate | regime | r | E_π[φ_s] | E_π[Φ] | E_π\|D\| | E_π\|R\| | TM strict % | TM lenient % | Δφ | CG* | α_W | α_S | α_C | (α_W+α_C)/α_S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AND | gatekeeper_veto | 0.00 | 0.0023 | 2.246 | 2.88 | 4.67 | 15.0 | 15.0 | +0.0318 | S+C|W | 0.379 | 0.411 | 0.210 | 1.432 |
| AND | gatekeeper_veto | 0.10 | 0.0037 | 2.203 | 2.75 | 4.55 | 15.6 | 15.6 | +0.0334 | S+C|W | 0.368 | 0.415 | 0.217 | 1.410 |
| AND | gatekeeper_veto | 0.25 | 0.0063 | 2.247 | 2.76 | 4.63 | 16.7 | 16.7 | +0.0375 | S+C|W | 0.353 | 0.421 | 0.227 | 1.377 |
| AND | gatekeeper_veto | 0.50 | 0.0129 | 2.201 | 2.79 | 4.77 | 19.2 | 19.2 | +0.0395 | S+C|W | 0.326 | 0.431 | 0.243 | 1.318 |
| AND | gatekeeper_veto | 0.75 | 0.0121 | 2.891 | 2.97 | 4.47 | 23.8 | 23.8 | +0.0451 | S+C|W | 0.299 | 0.443 | 0.259 | 1.258 |
| AND | gatekeeper_veto | 0.90 | 0.0133 | 3.293 | 3.07 | 4.91 | 28.9 | 28.9 | +0.0547 | S+C|W | 0.283 | 0.450 | 0.268 | 1.223 |
| AND | gatekeeper_veto | 1.00 | 0.0148 | 4.123 | 3.15 | 4.81 | 16.4 | 34.5 | +0.0350 | W+S+C | 0.273 | 0.453 | 0.273 | 1.207 |
| AND | disagreement_override | 0.00 | 0.0043 | 2.386 | 2.83 | 3.43 | 13.4 | 13.4 | +0.0216 | W+S | 0.451 | 0.281 | 0.268 | 2.555 |
| AND | disagreement_override | 0.10 | 0.0068 | 2.378 | 2.78 | 3.71 | 12.0 | 12.0 | +0.0215 | W+S | 0.432 | 0.305 | 0.263 | 2.276 |
| AND | disagreement_override | 0.25 | 0.0089 | 2.434 | 2.81 | 3.81 | 14.0 | 14.0 | +0.0228 | W+S | 0.406 | 0.338 | 0.257 | 1.959 |
| AND | disagreement_override | 0.50 | 0.0047 | 2.170 | 2.57 | 5.31 | 25.3 | 25.3 | +0.0606 | S+C|W | 0.364 | 0.386 | 0.250 | 1.591 |
| AND | disagreement_override | 0.75 | 0.0141 | 2.571 | 2.83 | 4.98 | 27.7 | 27.7 | +0.0600 | S+C | 0.316 | 0.423 | 0.261 | 1.366 |
| AND | disagreement_override | 0.90 | 0.0145 | 3.264 | 3.06 | 4.92 | 30.8 | 30.8 | +0.0647 | S+C|W | 0.290 | 0.443 | 0.267 | 1.259 |
| AND | disagreement_override | 1.00 | 0.0148 | 4.123 | 3.15 | 4.81 | 16.4 | 34.5 | +0.0350 | W+S+C | 0.273 | 0.453 | 0.273 | 1.207 |
| AND | dual_key | 0.00 | 0.0000 | 1.490 | 2.86 | 5.59 | 0.0 | 0.8 | +0.0026 | none | 0.333 | 0.333 | 0.333 | 2.000 |
| AND | dual_key | 0.10 | 0.0000 | 1.557 | 2.75 | 5.42 | 10.2 | 10.6 | +0.0234 | W+S|C | 0.328 | 0.344 | 0.328 | 1.911 |
| AND | dual_key | 0.25 | 0.0002 | 1.791 | 2.73 | 5.47 | 16.7 | 17.5 | +0.0343 | S+C|W | 0.320 | 0.359 | 0.320 | 1.783 |
| AND | dual_key | 0.50 | 0.0027 | 2.118 | 2.69 | 5.62 | 18.9 | 18.9 | +0.0452 | W+C|S | 0.306 | 0.388 | 0.306 | 1.579 |
| AND | dual_key | 0.75 | 0.0098 | 2.751 | 2.90 | 5.14 | 22.5 | 22.5 | +0.0516 | W+C|S | 0.290 | 0.420 | 0.290 | 1.380 |
| AND | dual_key | 0.90 | 0.0097 | 3.288 | 3.04 | 6.57 | 15.2 | 15.2 | +0.0317 | W+C|S | 0.279 | 0.442 | 0.279 | 1.265 |
| AND | dual_key | 1.00 | 0.0148 | 4.123 | 3.15 | 4.81 | 16.4 | 34.5 | +0.0350 | W+S+C | 0.273 | 0.453 | 0.273 | 1.207 |
| XOR | gatekeeper_veto | 0.00 | 0.1824 | 1.954 | 2.48 | 3.17 | 100.0 | 100.0 | +0.0672 | W+S|C | 0.337 | 0.437 | 0.226 | 1.288 |
| XOR | gatekeeper_veto | 0.10 | 0.2000 | 1.797 | 2.32 | 2.78 | 100.0 | 100.0 | +0.0414 | S+C|W | 0.330 | 0.445 | 0.225 | 1.245 |
| XOR | gatekeeper_veto | 0.25 | 0.1651 | 1.872 | 2.42 | 2.89 | 48.3 | 48.3 | +0.0500 | W+S|C | 0.319 | 0.456 | 0.225 | 1.193 |
| XOR | gatekeeper_veto | 0.50 | 0.1550 | 1.991 | 2.53 | 3.02 | 41.1 | 41.1 | +0.0625 | S+C | 0.299 | 0.470 | 0.231 | 1.127 |
| XOR | gatekeeper_veto | 0.75 | 0.2212 | 2.181 | 2.60 | 3.12 | 23.9 | 23.9 | +0.0458 | W+S+C | 0.277 | 0.483 | 0.240 | 1.072 |
| XOR | gatekeeper_veto | 0.90 | 0.2148 | 2.275 | 2.64 | 3.16 | 33.8 | 33.8 | +0.0505 | W+S+C | 0.263 | 0.490 | 0.247 | 1.041 |
| XOR | gatekeeper_veto | 1.00 | 0.2009 | 2.323 | 1.91 | 1.78 | 90.5 | 90.5 | +0.1508 | W+S+C | 0.253 | 0.494 | 0.253 | 1.024 |
| XOR | disagreement_override | 0.00 | 0.2220 | 1.521 | 2.00 | 1.00 | 62.5 | 62.5 | +0.0869 | W+S+C | 0.360 | 0.356 | 0.284 | 1.808 |
| XOR | disagreement_override | 0.10 | 0.2552 | 1.644 | 2.86 | 3.53 | 79.0 | 79.0 | +0.0630 | W+S+C | 0.355 | 0.370 | 0.275 | 1.702 |
| XOR | disagreement_override | 0.25 | 0.2670 | 1.925 | 3.01 | 4.28 | 92.9 | 92.9 | +0.0548 | W+S+C | 0.346 | 0.391 | 0.263 | 1.556 |
| XOR | disagreement_override | 0.50 | 0.1104 | 2.266 | 2.86 | 5.39 | 100.0 | 100.0 | +0.1284 | S+C|W | 0.326 | 0.425 | 0.249 | 1.352 |
| XOR | disagreement_override | 0.75 | 0.2451 | 2.341 | 3.12 | 6.38 | 10.9 | 10.9 | +0.0530 | S+C | 0.293 | 0.459 | 0.248 | 1.178 |
| XOR | disagreement_override | 0.90 | 0.2279 | 2.338 | 3.26 | 6.89 | 36.4 | 36.4 | +0.0381 | W+S+C | 0.270 | 0.480 | 0.250 | 1.083 |
| XOR | disagreement_override | 1.00 | 0.2009 | 2.323 | 1.91 | 1.78 | 90.5 | 90.5 | +0.1508 | W+S+C | 0.253 | 0.494 | 0.253 | 1.024 |
| XOR | dual_key | 0.00 | 0.0131 | 3.532 | 3.80 | 6.98 | 16.4 | 16.4 | +0.0256 | S+C | 0.309 | 0.383 | 0.309 | 1.614 |
| XOR | dual_key | 0.10 | 0.0967 | 2.904 | 3.51 | 6.11 | 10.5 | 10.5 | +0.0287 | S+C|W | 0.304 | 0.392 | 0.304 | 1.552 |
| XOR | dual_key | 0.25 | 0.1541 | 2.982 | 3.42 | 5.90 | 26.7 | 26.7 | +0.0765 | W+C|S | 0.297 | 0.406 | 0.297 | 1.466 |
| XOR | dual_key | 0.50 | 0.1509 | 2.750 | 3.18 | 5.86 | 38.9 | 38.9 | +0.0824 | W+C|S | 0.284 | 0.431 | 0.284 | 1.320 |
| XOR | dual_key | 0.75 | 0.1952 | 2.512 | 3.23 | 6.02 | 35.6 | 35.6 | +0.0620 | W+C|S | 0.270 | 0.461 | 0.270 | 1.171 |
| XOR | dual_key | 0.90 | 0.2219 | 2.366 | 3.29 | 6.08 | 23.2 | 23.2 | +0.0496 | W+S+C | 0.260 | 0.480 | 0.260 | 1.082 |
| XOR | dual_key | 1.00 | 0.2009 | 2.323 | 1.91 | 1.78 | 90.5 | 90.5 | +0.1508 | W+S+C | 0.253 | 0.494 | 0.253 | 1.024 |
| MAJ | gatekeeper_veto | 0.00 | 0.0101 | 13.847 | 5.39 | 51.82 | 9.2 | 9.2 | +0.0242 | W+S | 0.321 | 0.463 | 0.215 | 1.158 |
| MAJ | gatekeeper_veto | 0.10 | 0.0111 | 14.034 | 5.22 | 51.30 | 10.0 | 10.0 | +0.0252 | W+S | 0.314 | 0.466 | 0.220 | 1.145 |
| MAJ | gatekeeper_veto | 0.25 | 0.0041 | 13.544 | 5.20 | 50.66 | 11.2 | 11.2 | +0.0386 | S+C|W | 0.302 | 0.470 | 0.227 | 1.126 |
| MAJ | gatekeeper_veto | 0.50 | 0.0201 | 12.737 | 5.20 | 49.30 | 7.4 | 7.4 | +0.0350 | S+C|W | 0.286 | 0.478 | 0.236 | 1.093 |
| MAJ | gatekeeper_veto | 0.75 | 0.0363 | 14.134 | 5.24 | 47.58 | 20.3 | 20.3 | +0.0433 | W+S|C | 0.270 | 0.485 | 0.244 | 1.060 |
| MAJ | gatekeeper_veto | 0.90 | 0.0461 | 13.331 | 5.20 | 45.64 | 27.4 | 27.4 | +0.0576 | W+S|C | 0.260 | 0.490 | 0.250 | 1.040 |
| MAJ | gatekeeper_veto | 1.00 | 0.0555 | 13.602 | 5.21 | 43.93 | 9.5 | 9.5 | +0.0309 | S+C|W | 0.254 | 0.492 | 0.254 | 1.030 |
| MAJ | disagreement_override | 0.00 | 0.0191 | 7.929 | 4.43 | 23.05 | 13.3 | 13.3 | +0.0380 | W+S+C | 0.372 | 0.384 | 0.244 | 1.606 |
| MAJ | disagreement_override | 0.10 | 0.0208 | 10.862 | 5.21 | 47.31 | 13.7 | 13.7 | +0.0359 | W+S+C | 0.361 | 0.398 | 0.241 | 1.512 |
| MAJ | disagreement_override | 0.25 | 0.0239 | 13.166 | 5.22 | 47.55 | 14.3 | 14.3 | +0.0355 | W+S+C | 0.344 | 0.418 | 0.238 | 1.394 |
| MAJ | disagreement_override | 0.50 | 0.0000 | 13.771 | 5.12 | 48.83 | 0.0 | 0.0 | +0.0435 | none | 0.316 | 0.448 | 0.236 | 1.234 |
| MAJ | disagreement_override | 0.75 | 0.0346 | 13.516 | 5.21 | 48.40 | 12.1 | 12.1 | +0.0215 | S+C | 0.287 | 0.472 | 0.241 | 1.118 |
| MAJ | disagreement_override | 0.90 | 0.0427 | 12.490 | 5.18 | 46.59 | 22.8 | 22.8 | +0.0501 | W+S|C | 0.267 | 0.486 | 0.247 | 1.057 |
| MAJ | disagreement_override | 1.00 | 0.0555 | 13.602 | 5.21 | 43.93 | 9.5 | 9.5 | +0.0309 | S+C|W | 0.254 | 0.492 | 0.254 | 1.030 |
| MAJ | dual_key | 0.00 | 0.0092 | 10.778 | 5.47 | 53.75 | 13.0 | 13.3 | +0.0293 | W+S | 0.291 | 0.418 | 0.291 | 1.393 |
| MAJ | dual_key | 0.10 | 0.0151 | 12.246 | 5.30 | 54.50 | 8.2 | 8.7 | +0.0184 | W+C|S | 0.289 | 0.423 | 0.289 | 1.365 |
| MAJ | dual_key | 0.25 | 0.0162 | 13.030 | 5.21 | 55.48 | 11.0 | 11.8 | +0.0440 | W+C | 0.284 | 0.432 | 0.284 | 1.317 |
| MAJ | dual_key | 0.50 | 0.0335 | 13.914 | 5.21 | 57.23 | 19.1 | 19.1 | +0.0259 | W+C|S | 0.276 | 0.448 | 0.276 | 1.230 |
| MAJ | dual_key | 0.75 | 0.0404 | 15.786 | 5.38 | 59.65 | 20.1 | 20.1 | +0.0348 | W+C|S | 0.265 | 0.469 | 0.265 | 1.130 |
| MAJ | dual_key | 0.90 | 0.0457 | 14.124 | 5.41 | 61.74 | 27.7 | 27.7 | +0.0516 | W+C|S | 0.258 | 0.484 | 0.258 | 1.066 |
| MAJ | dual_key | 1.00 | 0.0555 | 13.602 | 5.21 | 43.93 | 9.5 | 9.5 | +0.0309 | S+C|W | 0.254 | 0.492 | 0.254 | 1.030 |
| W_AND_NOT_C | gatekeeper_veto | 0.00 | 0.0018 | 1.842 | 2.23 | 3.10 | 96.2 | 96.2 | +0.3424 | W+S|C | 0.374 | 0.421 | 0.205 | 1.376 |
| W_AND_NOT_C | gatekeeper_veto | 0.10 | 0.0018 | 1.318 | 1.81 | 2.28 | 96.0 | 96.0 | +0.2151 | W+S|C | 0.370 | 0.430 | 0.200 | 1.326 |
| W_AND_NOT_C | gatekeeper_veto | 0.25 | 0.0017 | 1.244 | 1.85 | 2.36 | 95.8 | 95.8 | +0.1978 | W+S|C | 0.360 | 0.442 | 0.198 | 1.264 |
| W_AND_NOT_C | gatekeeper_veto | 0.50 | 0.0017 | 1.096 | 1.88 | 2.44 | 95.5 | 95.5 | +0.2083 | W+S|C | 0.339 | 0.458 | 0.203 | 1.185 |
| W_AND_NOT_C | gatekeeper_veto | 0.75 | 0.0015 | 1.265 | 2.00 | 1.84 | 95.4 | 95.4 | +0.2236 | W+S|C | 0.313 | 0.472 | 0.214 | 1.117 |
| W_AND_NOT_C | gatekeeper_veto | 0.90 | 0.0005 | 1.254 | 2.00 | 1.83 | 95.3 | 95.3 | +0.2256 | W+S|C | 0.295 | 0.481 | 0.223 | 1.078 |
| W_AND_NOT_C | gatekeeper_veto | 1.00 | 0.0000 | 1.233 | 2.00 | 1.87 | 95.2 | 95.2 | +0.2284 | W+S|C | 0.283 | 0.487 | 0.230 | 1.054 |
| W_AND_NOT_C | disagreement_override | 0.00 | 0.0104 | 2.293 | 2.47 | 2.68 | 5.3 | 5.3 | +0.1100 | W+S+C | 0.441 | 0.306 | 0.253 | 2.267 |
| W_AND_NOT_C | disagreement_override | 0.10 | 0.0148 | 2.257 | 2.37 | 2.71 | 2.9 | 2.9 | +0.1138 | S+C|W | 0.433 | 0.325 | 0.242 | 2.074 |
| W_AND_NOT_C | disagreement_override | 0.25 | 0.0151 | 2.116 | 2.29 | 2.48 | 7.8 | 7.8 | +0.1212 | W+S+C | 0.414 | 0.356 | 0.230 | 1.812 |
| W_AND_NOT_C | disagreement_override | 0.50 | 0.0021 | 1.274 | 1.73 | 2.32 | 89.0 | 89.0 | +0.1741 | W+S|C | 0.376 | 0.405 | 0.219 | 1.470 |
| W_AND_NOT_C | disagreement_override | 0.75 | 0.0015 | 1.152 | 1.91 | 2.45 | 92.5 | 92.5 | +0.2093 | W+S|C | 0.329 | 0.446 | 0.225 | 1.243 |
| W_AND_NOT_C | disagreement_override | 0.90 | 0.0005 | 1.247 | 2.00 | 1.79 | 94.2 | 94.2 | +0.2227 | W+S|C | 0.302 | 0.470 | 0.228 | 1.128 |
| W_AND_NOT_C | disagreement_override | 1.00 | 0.0000 | 1.233 | 2.00 | 1.87 | 95.2 | 95.2 | +0.2284 | W+S|C | 0.283 | 0.487 | 0.230 | 1.054 |
| W_AND_NOT_C | dual_key | 0.00 | 0.0119 | 0.940 | 1.98 | 2.99 | 15.2 | 15.2 | +0.0490 | W+C|S | 0.352 | 0.357 | 0.291 | 1.800 |
| W_AND_NOT_C | dual_key | 0.10 | 0.0127 | 0.895 | 1.85 | 2.65 | 94.2 | 94.2 | +0.2600 | W+S|C | 0.345 | 0.367 | 0.288 | 1.723 |
| W_AND_NOT_C | dual_key | 0.25 | 0.0053 | 0.919 | 1.74 | 2.52 | 93.5 | 93.5 | +0.2399 | W+S|C | 0.336 | 0.383 | 0.281 | 1.610 |
| W_AND_NOT_C | dual_key | 0.50 | 0.0010 | 1.027 | 1.82 | 2.45 | 94.0 | 94.0 | +0.2020 | W+S|C | 0.319 | 0.413 | 0.268 | 1.424 |
| W_AND_NOT_C | dual_key | 0.75 | 0.0011 | 1.227 | 2.02 | 1.90 | 85.9 | 85.9 | +0.2270 | W+S|C | 0.302 | 0.447 | 0.252 | 1.240 |
| W_AND_NOT_C | dual_key | 0.90 | 0.0005 | 1.236 | 2.02 | 1.88 | 95.2 | 95.2 | +0.2260 | W+S|C | 0.291 | 0.470 | 0.239 | 1.127 |
| W_AND_NOT_C | dual_key | 1.00 | 0.0000 | 1.233 | 2.00 | 1.87 | 95.2 | 95.2 | +0.2284 | W+S|C | 0.283 | 0.487 | 0.230 | 1.054 |

## PyPhi 2.0 audit
- `analyze`, `macro.complexes` and `actual.account` ran on all 84 systems with the minimal cm with 0 errors. The same systems were rerun with `cm = np.ones((3,3))`, again with 0 errors.
- **cm = ones vs minimal cm:** 10 of 84 systems differ in full-CES $\Phi$, $|D|$ or $|R|$. $\varphi_s$, `TRUE_MACRO` and actual-causation shares agree in all 84.
  - Affected systems: AND gatekeeper $r = 0$; MAJ gatekeeper $r = 0, 0.1, 0.75, 0.9, 1$; MAJ override $r = 0, 1$; MAJ dual-key $r = 1$; `W_AND_NOT_C` gatekeeper $r = 0$.
  - Example: MAJ at $r = 1$, state $(1,1,0)$. Minimal cm gives $\Phi = 2.91494$ with 3 distinctions; ones gives $\Phi = 0.87970$ with 1 distinction. The system's $\varphi_s$ is 0 in both.
  - This is the known Wave 107 issue (`repros/repro_wave107_cm_overspecification_changes_phi.py`): declaring cm edges that the TPM does not use changes the Φ-structure. It is a recurrence, not a new bug, so no new reproducer was written.
  - All reported numbers use the minimal cm.
