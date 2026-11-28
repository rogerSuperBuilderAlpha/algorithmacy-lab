# Does the fitted two-noise repair predict cells it has never seen?

Fixed before this study's computation.

## Gap

`two_noises_parity_hub` found that the product guess for a parity hub with both commit noise p and people noise q failed above the old crossing, and then (post-hoc, after evaluating two cuts in five cells) fitted a candidate to all 55 of its stored cells. A fit to the cells that suggested it is not a test. This study tests the candidate on cells that were not in that study.

## The candidate (frozen as written in `two_noises_parity_hub/FINDINGS.md` P2)

With m = n − 1, a = (1 − q)^m, g(p) = (1 − p)(1 + log2(1 − p)), F(m, q) = m · a · (1 + log2(1 − q)):

- effect φ = min( g(p) · a , (1 − p) · F(m, q) ).
- cause φ = system φ = 2^(2−n) · [effect φ] / (a + q^m).
- the two terms cross at q*(p, m) = 1 − (2(1 − p))^(1/m) / 2. Below it, the minimum is Cut P (the people's outgoing links cut); above it, Cut H (the hub's outgoing links cut), as named in `which_cut_wins`. The effect value of Cut P is g(p) · a and of Cut H is (1 − p) · F(m, q).

Predicted crossings (computed before any run): n = 3: 0.348080 (p = 0.15), 0.408392 (p = 0.30); n = 4: 0.403258, 0.440656; n = 5: 0.429071, 0.456121.

## Setup

Parity hub of n nodes at the all-ones state, whole system, PyPhi pin `b78d0e342`, `new_big_phi.sia` and `integration_value`. People noise q on each person's copy of the hub, commit noise p on the hub's output (the same construction as `two_noises_parity_hub`). Tolerance 1e-6.

- Grid R (new rates): n = 3, 4, 5; p in {0.02, 0.15, 0.30, 0.40}; q in {0.10, 0.25, 0.35, 0.45}: 48 cells. None of these p values was in the earlier study.
- Extra sizes: n = 6 at (p, q) = (0.15, 0.35) and (0.30, 0.45); n = 7 at (0.15, 0.40): 3 cells.
- Crossing cells X: n = 3, 4, 5 at p = 0.15 and p = 0.30, at q = q*(p, m) − 0.01 and q*(p, m) + 0.01 with the values above (rounded to six digits): 12 cells.

## Predictions

- **H1 (effect φ, 51 cells of R and the extra sizes).** Effect φ equals the candidate. 51 of 51.
- **H2 (cause and system φ, same 51 cells).** Cause φ and system φ both equal the candidate's value. 51 of 51.
- **H3 (which cut, 12 cells X).** The minimum effect cut matrix is Cut P at q* − 0.01 and Cut H at q* + 0.01. 12 of 12.
- **H4 (the cuts' values, 12 cells X).** Evaluated separately, the effect value of Cut P equals g(p) · a and of Cut H equals (1 − p) · F(m, q), in every cell and on both sides of the crossing. 24 of 24 values.
- **H5 (the crossing is where the formula says, 6 cell pairs).** In each of the 6 (n, p) pairs the effect φ at q* − 0.01 equals the Cut P term and at q* + 0.01 the Cut H term, and the two terms are on the predicted sides of each other (Cut P term smaller below, Cut H term smaller above) by at least 1e-4. 6 of 6.
- **H6 (specified state).** In every cell with q above the predicted crossing, the specified effect state has the hub in the state the parity of the people gives (hub off when m is even, on when m is odd) and all people on; at q below the crossing the same. That is, the specified effect state does not change across the crossing. Counted over the 12 X cells; 12 of 12. (This follows from the five cells seen in the earlier study, all of which had hub = parity, people on.)

## What would count as refutation

A hypothesis with even one miss is reported as refuted with the number that held and a list of misses.

## Exploration disclosed

The candidate was found in the earlier study by inspecting five cells (listed in `two_noises_parity_hub/FINDINGS.md`) and was then checked on all 55 stored cells; nothing in this study's cells was run or inspected before this file was committed.
