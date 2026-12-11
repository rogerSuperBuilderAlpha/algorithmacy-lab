# heavy_light_switch_bisect — pre-registered hypotheses

Committed before any run code exists. Follow-up to #1378 (heavy_light_limit), backlog items 1 and 3.

Setup, unchanged from #1378: weights (1, 2, 1), quota 2, light P1 and heavy P2 share mistakes with
weight ρ, P3 independent. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max-φ state over reachable
states. #1378 saw the 3-part cut {P1}, {S P2}, {P3} as the MIP only for ρ = 0.65 to 0.80 at η = 0.2.

Method: bisect each switch on the predicate "MIP is the 3-part cut", six halvings each, so each
switch is bracketed to within 0.05 / 64 < 0.001. Lower bracket starts at (0.60, 0.65), upper at
(0.80, 0.85). Then a grid at η = 0.1, ρ = 0.50, 0.55, ..., 0.95.

- **C1 (control).** ρ = 0.60, 0.65, 0.80, 0.85 at η = 0.2 reproduce #1378's whole Φ
  (0.009348, 0.019516, 0.025524, 0.010435) to 5e-7. If not, stop.
- **H1.** At the lower switch, the max-φ state changes from 0000 to 1000 inside the same final
  bracket where the MIP changes.
- **H2.** Whole Φ jumps at the lower switch: across the final bracket (width < 0.001) it changes by
  more than 0.005.
- **H3.** Whole Φ is continuous at the upper switch: across the final bracket it changes by less
  than 0.001, and the max-φ state is 1000 on both sides.
- **H4.** At η = 0.1 the 3-part window still exists: at least one grid point has the 3-part cut as MIP.
