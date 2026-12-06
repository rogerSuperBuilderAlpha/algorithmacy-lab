# Two kinds of noise on an "all yes" hub: a prediction derived from the parity result

Fixed before this study's computation.

## Gap

`two_noises_repair` showed that for the parity hub the effect φ with commit noise p and people noise q is the smaller of two cut values. `two_noises_repair/BACKLOG.md` item 2 asks whether the same pair of cuts is in play for the conjunctive ("all yes") hub. Single-noise results already stored: commit noise (`hub_noise_laws`): effect φ = (1 − p) · log2((1 − p) / h0) with h0 = 2^(−m)(1 − 2p) + p and m = n − 1 people; people noise (`noise_formula`, also `hub_placements`): effect φ = F(m, q) = a · log2(a · 2^m) with a = (1 − q)^m.

## The prediction, and how it was obtained (disclosed)

I read the two single-noise formulas as the values of two cuts, by analogy with the parity study, with no PyPhi run or inspection for this study: 

- Cut P (the people's outgoing links cut, so the hub's reading of the people is replaced by chance): V_P = (1 − p) · a · log2((1 − p) / h0).
- Cut H (the hub's outgoing links cut, so the people no longer hear the hub): V_H = (1 − p) · F(m, q) = (1 − p) · a · log2(a · 2^m).
- Effect φ = min(V_P, V_H) = (1 − p) · a · log2( min( (1 − p) / h0, (2(1 − q))^m ) ).
- The two cross where (1 − p)/h0 = (2(1 − q))^m, i.e. at q* = 1 − ((1 − p)/h0)^(1/m) / 2. Below q* Cut P is the minimum; above it Cut H.
- At p = 0 this is F(m, q) for every q > 0 (Cut H always), the stored people-noise result; at q = 0 it is the stored commit-noise result.

Predicted crossings (computed before any run): n = 3: 0.133975 (p = 0.10), 0.244071 (p = 0.20); n = 4: 0.174518, 0.286234; n = 5: 0.217458, 0.322629.

## Setup

Conjunctive hub of n nodes (hub = node 0, "all yes" of the m people; people copy the hub), whole system at the all-ones state, PyPhi pin `b78d0e342`, `new_big_phi.sia`, `integration_value` for the effect direction. People noise q flips each person's copy of the hub, commit noise p flips the hub's output. Cut P and Cut H have the cut matrices defined in `which_cut_wins` (P: row 0 zero, other rows ones off the diagonal; H: hub row [0,1,…,1], each person's entry for the hub 0, others 1). Tolerance 1e-6.

- Grid G: n = 3, 4, 5; p in {0.05, 0.10, 0.20}; q in {0.02, 0.05, 0.10, 0.20, 0.30}: 45 cells.
- Crossing cells X: n = 3, 4, 5 at p = 0.10 and p = 0.20, at q* − 0.01 and q* + 0.01 (rounded to six digits): 12 cells.

## Predictions

- **H1 (effect φ, 45 grid cells).** Effect φ equals the formula. 45 of 45.
- **H2 (crossing cells, 12).** The minimum effect cut matrix is Cut P at q* − 0.01 and Cut H at q* + 0.01. 12 of 12.
- **H3 (values of the cuts, 12 cells X).** Evaluated separately, Cut P's effect value equals V_P and Cut H's equals V_H, both sides. 24 of 24 values.
- **H4 (the crossing cells' effect φ).** In the 12 cells X the effect φ equals the formula. 12 of 12.
- **H5 (state).** The specified effect state is all-ones in every cell of G and X. 57 of 57.

## What would count as refutation

A hypothesis with even one miss is reported as refuted with the number that held and a list of misses; a repair found afterwards is post-hoc and labelled so.

## Exploration disclosed

Nothing for this study was run or inspected before this file was committed. The reading of stored single-noise formulas as cut values is my inference, not tested for the conjunctive hub.
