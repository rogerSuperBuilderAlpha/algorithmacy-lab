# Closed formulas for hubs under commit noise, and when adding a person helps

Fixed before this study's computation.

## Gap

`parity_vs_conjunctive_noise` (agenda #8) swept parity and conjunctive hubs under commit flip-noise at n = 3 and 4
and found the same verdict threshold (0.5) but gave no formula for the Φ curves. `noise_formula` found that,
for "any yes" under noise, adding one person raises Φ only below a noise rate that falls with group size, and
`noise_formula/BACKLOG.md` item 4 asks for the same kind of formula on other families. This study derives
formulas for the hub families of agenda #47 under commit noise and tests them on group sizes and rates that were never
computed.

## Where the formulas come from (disclosed)

I read two things before writing this file, and nothing else:

1. The stored sweep `parity_vs_conjunctive_noise/results/sweep.csv` (n = 3, 4; p = 0 to 0.49). The parity values satisfy
   Φ(n, p) = 2^(2−n) · g(p) with g(p) = (1 − p)(1 + log2(1 − p)) at every stored p I tried (0.05, 0.1, 0.2, 0.25, 0.3,
   0.4, 0.49); n = 3 and n = 4 give the same g.
2. One PyPhi inspection (`new_big_phi.sia`, once, for n = 3 at p = 0.1 and 0.25, and n = 4 at p = 0.1; both families,
   every state): the cause value, the effect value, the specified states and the cut for each. For the conjunctive
   hub the all-ones state is the only state with positive φ, the cut is every node alone, and the printed values were:
   n = 3, p = 0.1: cause 1.188722, effect 1.426466; n = 3, p = 0.25: cause 0.5, effect 0.75; n = 4, p = 0.1:
   cause 1.220583, effect 1.952933. For parity all states give the same φ, equal to the cause value, and the effect
   value equals g(p) for both n.

The conjunctive formulas below were fitted by hand to these three (n, p) points and checked against the one further
stored value n = 4, p = 0.25 (0.37891032) before writing this file. They are tested here on cases that were never computed.

## Model

Hub of n nodes: node 0 is the hub, nodes 1..n−1 copy the hub. Conjunctive hub: hub′ = AND of nodes 1..n−1.
Parity hub: hub′ = XOR of nodes 1..n−1. Commit noise p: the hub's next value is flipped with probability p.
These are the models in `parity_vs_conjunctive_noise/analyze_families.py`. Evaluated at the all-ones state with
`new_big_phi.sia` on the whole system (PyPhi pin `b78d0e342`); system φ is the smaller of cause φ and effect φ.

## Formulas

Let g(p) = (1 − p)(1 + log2(1 − p)).

Parity hub:
- effect φ = g(p); cause φ = 2^(2−n) · g(p); system φ = 2^(2−n) · g(p).

Conjunctive hub:
- effect φ = (1 − p) · log2( (1 − p) / ( p + 2^(1−n)(1 − 2p) ) ).
- Let c = (1 − p) / (1 + (2^(n−1) − 2) p). Cause φ = c · log2( c · 2^(n−1) ).
- System φ = the smaller of the two.

Predicted values of the noise rate at which adding one more person stops helping a conjunctive hub (solved numerically
for conjunctive system φ(n + 1, p) = φ(n, p) before any run): n = 2→3: 0.321876; 3→4: 0.109728; 4→5: 0.039424;
5→6: 0.015089; 6→7: 0.006070. Below the rate the larger hub has the larger φ; above it, the smaller.

## Predictions

Grids. P1 = {0.005, 0.01, 0.02, 0.03, 0.05, 0.10, 0.12, 0.20, 0.25, 0.30, 0.31, 0.33, 0.45, 0.49} (conjunctive, n = 2..6),
plus n = 7 at p = 0.005, 0.01, 0.10. P2 = {0.01, 0.05, 0.10, 0.20, 0.25, 0.30, 0.45, 0.49} (parity, n = 3..6), plus n = 7
at p = 0.10. Tolerance 1e-6 absolute.

- **H1.** Conjunctive effect φ equals the formula in 73 of 73 cells (5 sizes × 14 rates + 3).
- **H2.** Conjunctive cause φ equals the formula in the same 73 of 73 cells.
- **H3.** In the same cells cause φ ≤ effect φ (+1e-9), so system φ equals cause φ. 73 of 73.
- **H4.** Parity effect φ equals g(p) in 33 of 33 cells (4 sizes × 8 rates + 1).
- **H5.** Parity cause φ equals 2^(2−n) · g(p) in the same 33 of 33 cells, and system φ equals cause φ.
- **H6 (halving).** For parity, system φ(n + 1) / system φ(n) = 1/2 to 1e-9 for every n and p on which both were run:
  n = 3→4, 4→5, 5→6 at the eight P2 rates (24 pairs) and 6→7 at p = 0.10 (1 pair). 25 of 25.
- **H7 (adding a person, conjunctive).** For each transition n → n + 1 with the predicted rate p*, system φ(n + 1) >
  system φ(n) at the grid rate just below p* and < at the grid rate just above: 2→3 at 0.31 (up) and 0.33 (down);
  3→4 at 0.10 (up) and 0.12 (down); 4→5 at 0.03 (up) and 0.05 (down); 5→6 at 0.01 (up) and 0.02 (down); 6→7 at
  0.005 (up) and 0.01 (down). 10 of 10 sign checks.
- **H8 (conjunctive above parity).** For n = 3..6 at the eight P2 rates, conjunctive system φ is larger than parity
  system φ. 32 of 32.
- **H9 (control).** At the stored sweep points n = 3, 4 and p = 0.10, 0.25 for both families, the new computation
  reproduces the stored `sweep.csv` φ to 1e-6. 8 of 8.

## What would count as refutation

Any cell outside tolerance counts against the hypothesis that covers it; a hypothesis with even one miss is reported as
refuted, with the number of cells that hold and a list of the misses.

## Exploration disclosed

Only the two items listed under "Where the formulas come from" were inspected before this file was written. The predicted
rates were found by bisection on the formulas in a scratch script. Nothing was computed with PyPhi for this study before
this file was committed.
