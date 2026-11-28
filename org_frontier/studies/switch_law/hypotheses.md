# What decides when the coordinator's weakest seam changes? A formula for the switch rate

Fixed before this study's computation.

## Gap

`noise_formula` (post "One formula explains why two kinds of error give the same number") found that, with
coordinator-side noise, the minimum partition of an "any yes" group in the all-"no" state is the complete cut
at low error rates and a two-part cut (coordinator versus all people) at high ones, and that the switch rate
falls as people are added. A post-hoc scan bracketed it: n = 2: between 0.40 and 0.41; n = 3: 0.35 and 0.36;
n = 4: 0.32 and 0.33; n = 5: 0.29 and 0.30. `noise_formula/BACKLOG.md` item 2 asks for a formula.

## Where the formula comes from (disclosed)

After the `noise_formula` results were final I inspected one object, once: the whole-system PyPhi analysis
of n = 3 at r = 0.35 and r = 0.36 (coordinator-side noise, state 0000). At r = 0.35 the specified effect
state is 0000 with effect intrinsic information 0.5864712636081669. At r = 0.36 it is 1000 (coordinator
on, people off) with 0.5563849434538712, and the minimum partition has two parts. The stored
repertoires imply p = (1 − r)^3 = 0.274625 over an unconstrained value 1/16 for the first state, and
p = 1 − (1 − r)^3 = 0.737856 over 7/16 for the second. So the switch is a change of which state PyPhi
specifies, and the minimum partition follows. Nothing else was inspected. The general formula below was
generalised from those two states to any n and has not been run for other n.

## Formula

With a = (1 − r)^n:

- ii0(n, r) = a · log2(a · 2^(n+1)), the intrinsic information of the all-off state.
- ii1(n, r) = (1 − a) · log2( 2(1 − a) / (1 − 2^(−n)) ), the intrinsic information of the state "coordinator
  on, everyone else off".
- r*(n) is the rate at which ii0 = ii1. Below it the specified effect state is all-off; above it, "coordinator on".

Numerical roots (computed by bisection before any run): r*(2) = 0.409062, r*(3) = 0.357989,
r*(4) = 0.320830, r*(5) = 0.291648, r*(6) = 0.267997, r*(7) = 0.248445, r*(8) = 0.232016.

## Setup

Same as `noise_formula`: node S plus n parties, "any yes" rule, coordinator-side noise (mediator
placement) unless stated, state all nodes 0, PyPhi pin `b78d0e342`, `new_big_phi.sia` on the whole system.
Tolerance 1e-9 for intrinsic information, 1e-6 for φ.

## Predictions

- **H1 (the specified state, 108 cells).** Mediator placement, n = 2..5, r = 0.20, 0.21, …, 0.46 (the 108
  cells of the earlier scan, recomputed here to record the specified state). In every cell the specified
  effect state is all-off when r < r*(n) and "coordinator on, everyone else off" when r > r*(n). 108 of 108.
- **H2 (the intrinsic information, 108 cells).** In the same cells the specified effect state's intrinsic
  information equals max(ii0, ii1) to 1e-9. 108 of 108.
- **H3 (the seam follows the state, 108 cells).** In the same cells the minimum partition has two parts
  exactly when the specified effect state is "coordinator on", and n + 1 parts otherwise. 108 of 108, no
  exceptions allowed (the earlier scan already saw this pattern, so this is a consistency check on stored
  behaviour, not a new discovery).
- **H4 (new, n = 6).** At n = 6, r = 0.26 gives the complete cut (7 parts) and specified effect state
  all-off; r = 0.27 gives two parts and specified state "coordinator on". 2 of 2 cells.
- **H5 (new, n = 7).** At n = 7, r = 0.24 gives the complete cut (8 parts) and all-off; r = 0.25 gives two
  parts and "coordinator on". If the four-cell n = 7 run takes longer than 45 minutes, it is stopped and
  reported as not run.
- **H6 (φ after the switch).** In every cell of H1, H4 and H5 where the specified state is "coordinator on",
  effect φ equals p′ · log2(p′/q′) with p′ = 1 − (1 − r)^n and q′ = 1 − 2^(−n) (the `noise_formula` H8 formula).
- **H7 (people-side noise never switches).** With people-side noise (party placement), at r = 0.49 for
  n = 2..5, the specified effect state is all-off, and effect φ equals n · (1 − r)^n · (1 + log2(1 − r)) to 1e-6.
  4 of 4 cells.
- **H8 (what the switch does to the pairing).** In every mediator cell of H1, the system φ (the smaller of
  cause φ and effect φ) equals the effect φ when the specified state is "coordinator on", and cause φ equals
  the `noise_formula` formula in every cell. Count: the cause-formula match in 108 of 108.

## What would count as refutation

A hypothesis with even one miss is reported as refuted, with the number of cells that hold and a list of misses.

## Exploration disclosed

Only the one object described above was inspected before this file was written. The roots of ii0 = ii1 were computed
by bisection in a scratch script. Nothing in this study was run before this file was committed.
