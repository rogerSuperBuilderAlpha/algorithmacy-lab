# Swapping the two kinds of noise

Fixed before any computation in this study (committed before `run.py` existed).

## Gap

`extreme_g` left open the form of the extra factor g(ε; η) on 1-of-n (OR_n) and n-of-n (AND_n) votes when the party-side
flip rate ε is above the reading noise η (η: the coordinator S misreads the parties; ε: each party flips its copy of
S). It measured g at η = 0.1, 0.2, 0.3 and offered no formula.

## What I saw while choosing this design (disclosed, so the test below is not a blind one)

Reading the stored `extreme_g` values for OR3 (n = 3), I noticed, after that study was merged, that its whole-Φ numbers
at swapped noise levels coincide: whole Φ(η = 0.2, ε = 0.1) = whole Φ(η = 0.1, ε = 0.2) = 0.759267, and whole
Φ(η = 0.3, ε = 0.1) = whole Φ(η = 0.1, ε = 0.3) = 0.364139 (the η = 0.1 row at ε = 0.3, the η = 0.3 row at ε = 0.1).
Combined with the measured law "whole Φ(η, ε) = (1 − ε)^n whole Φ(η, 0) for ε ≤ η", this suggests the single law
below, which would give g for ε > η in closed form. I checked it by hand with a calculator at three stored OR3 points (η, ε) = (0.1, 0.2), (0.1, 0.3), (0.2, 0.3) and
the stored values (0.759267, 0.364139, 0.255746) agree to the printed digits; I did not check anything else. Nothing
at the noise levels below has been computed.

## Model

As in `extreme_g`: node 0 = S, nodes 1..n = parties; parties copy S; S's next state is 1 iff the weighted sum of parties
reaches the quota; input noise η as in probe 464 `input_tpm`; party-side flips ε (each party column p → p(1 − ε) + (1 − p)ε).
Whole Φ = largest full-group raw φ over reachable states (IIT 4.0, PyPhi pin `b78d0e342`). Written W(η, ε).

## The law being tested

**W(η, ε) = (1 − min(η, ε))^n · W(max(η, ε), 0)**, with W(x, 0) the whole Φ with only input noise x. For ε ≤ η this is
the known (1 − ε)^n law; for ε > η it gives g(ε; η) = [W(ε, 0) / W(η, 0)] · [(1 − η) / (1 − ε)]^n. It implies the
symmetry W(η, ε) = W(ε, η).

## Cases

Noise values 0.05, 0.15, 0.25, 0.35, 0.45 (none used in `extreme_g`'s OR3 grids for η; ε = 0.05 … 0.45 appear there only
for η = 0.1 / 0.2 / 0.3).
- n = 3: OR3 (1,1,1) q1 and AND3 (1,1,1) q3, ten ordered pairs (η, ε): (0.05,0.15) (0.15,0.05) (0.05,0.35) (0.35,0.05)
  (0.15,0.25) (0.25,0.15) (0.15,0.45) (0.45,0.15) (0.25,0.35) (0.35,0.25), plus W(x, 0) for the five noise values.
- n = 4, 5: OR4, AND4 (five nodes) and OR5 (six nodes), four ordered pairs (0.05,0.35) (0.35,0.05) (0.15,0.25) (0.25,0.15),
  plus W(x, 0) for 0.05, 0.15, 0.25, 0.35.
- Non-extreme: MAJ3 (1,1,1) q2 and (1,1,2) q2, the same four ordered pairs, symmetry only (no formula is claimed).

## Outcomes (relative tolerance 1e-9)

- **H1.** For OR3 and AND3, all 20 ordered pairs satisfy the law.
- **H2.** For OR4, AND4 and OR5, all 12 ordered pairs satisfy the law (n = 4, 5; the first run of an OR5 pair with η ≠ ε).
- **H3.** The symmetry W(η, ε) = W(ε, η) holds for OR3, AND3, OR4, AND4, OR5 at every swapped pair
  (5 + 5 + 2 + 2 + 2 = 16 pairs).
- **H4 (a guess, not the law).** The symmetry W(η, ε) = W(ε, η) fails for at least one of the two non-extreme rules
  (MAJ3, (1,1,2) q2) at at least one of the two swapped pairs (0.05/0.35, 0.15/0.25). I expect it to fail because
  those rules have more than one curve (`factor_crossover`), but I have no argument.
- **H5.** For the ordered pair (0.05, 0.35) at OR3, g = [W(0.35, 0)/W(0.05, 0)]·(0.95/0.65)^3 within 1e-9 relative
  (this is H1 restated as g; scored once, for the post).
