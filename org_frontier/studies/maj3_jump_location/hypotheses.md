# Hypotheses: where does the majority-of-three score jump at flip noise 0.44? (written before any new Φ was computed)

## What is being tested

`majority_eta_curve` computed whole Φ of MAJ3 (three parties, quota 2; S plus three parties) on a coarse reading-noise grid η ∈ {0, 0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30}, flip noise ε = 0.31 and 0.44
(`dummy_party_noise.noisy_tpm((1,1,1), 2, eta, eps)`). At ε = 0.44 the score went from 0.022776 (η = 0.15) to 0.073984 (η = 0.20), while at ε = 0.31 it was smooth. That jump was labelled post-hoc and left unexplained.
This study locates it (η to 0.001) and asks how it depends on ε. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states.

## What I already saw (disclosed)

The stored `majority_eta_curve` results for MAJ3 at both ε values (all eight η, all states): at every one of those 16 cases three or four states tie for strongest (000 plus 0111 and 1000, with 1111 at some points), so the strongest value is a tie of the symmetric states.
I computed no MAJ3 Φ at any other η or ε. Everything below that is not on those grids is a guess.

## Definitions

A **jump** is a pair of neighbouring points on the 0.01 η grid from 0.10 to 0.30 where Φ(next)/Φ(previous) > 1.5. (Smooth growth over one 0.01 step is about 1.1 or less in the stored data.)
The **jump location** is the smaller point of that pair on the 0.01 grid, and then the smaller point of the pair of neighbouring points on a 0.001 grid (η to 0.001) inside it.

## Grid

- ε = 0.44: η = 0.10, 0.11, …, 0.30 (21 points); then the 0.001 grid inside the jump interval.
- ε = 0.31, 0.34, 0.37, 0.40, 0.48: η = 0.10, 0.11, …, 0.30 (21 points each); a 0.001 refinement wherever a jump is found.
- Every reachable state at every point.

## Predictions

- **H1 (location box).** At ε = 0.44 there is exactly one jump on η = 0.10 … 0.30, and its 0.01-grid location is in {0.16, 0.17, 0.18} (i.e. it lies between 0.16 and 0.19). Predicted: yes. (Chance for one of five 0.01 intervals in 0.15 to 0.20 about 60% for a 3-interval box, so this is weak.)
- **H2 (a true step).** At the 0.001 level the jump is one step: Φ(next)/Φ(previous) > 2.0 at a single pair of 0.001-neighbours, and every other 0.001 pair in the refined interval has a ratio < 1.05. Predicted: yes.
- **H3 (size).** The ratio across that single step is between 2.3 and 3.2. (The 0.15 → 0.20 ratio on the coarse grid was 3.25 and includes smooth growth.) Predicted: inside.
- **H4 (moves with ε).** A jump exists at ε = 0.48 at a smaller η than at ε = 0.44, and at ε = 0.40 there is either no jump or one at a larger η than at ε = 0.44. Predicted: both parts true.
- **H5 (none at low ε).** No jump on η = 0.10 … 0.30 at ε = 0.31 or ε = 0.34. Predicted: none at either.
- **H6 (ties persist).** At every point of the 0.01 grids at ε = 0.44, both below and above the jump, the strongest value is shared by at least three states. Predicted: yes.
- **H7 (decline after).** At ε = 0.44, Φ decreases monotonically on the 0.01 grid from the first point above the jump to 0.30 (the stored coarse values 0.0740, 0.0697, 0.0647 do). Predicted: yes.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted (not tested if the premise is missing, e.g. no jump at ε = 0.44). Post-hoc findings after the run are labelled post-hoc and not scored.
