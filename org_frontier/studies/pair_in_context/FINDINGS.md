# Findings: the pair law (alone and in context) and triad versus pair

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 21bc4731d0ea29e216aceb4ef651ef6ceff034b4. All numbers from `results/results.json`. Fresh grid: 43 cells = commit noise p in {0.05, 0.11, 0.20, 0.30, 0.40} x people noise q in {0.03, 0.08, 0.12, 0.18, 0.25, 0.35, 0.45}, plus 4 cells with p = q, plus 4 designed cells at the b = 1 tie value of q (p = 0.10 and 0.20, with q at the tie to float precision and at the tie + 0.001).

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 people-only pair has phi 0 (hub held on) | 43/43, <= 1e-9 | 43/43 (largest |phi| 0) |
| C2 three-party closed form matches PyPhi | 43/43, <= 1e-6 | 43/43 (largest difference 4.4e-16) |
| H1 stand-alone pair: phi and reported cut | 43/43 each, 1e-9; doubling at the 4 cells p = q only | 43/43 phi (largest difference 2.2e-16), 43/43 cut strings; '0110' (both links) at exactly the 4 p = q cells |
| H2 pair in a triad (b = 1), both pairs | 43/43 each, 1e-9; doubling at the 2 designed tie cells only | 43/43 phi each (largest 3.3e-16), 43/43 cut strings; '0110' at exactly the 2 tie cells; the same p with q + 0.001 are undoubled |
| H3 pair in the four-party hub (b = 2) | 43/43, 1e-9 | 43/43 phi (largest 2.2e-16), 43/43 cut strings; no ties in this case |
| H4 sign of (triad - best pair) as the laws predict | 43/43; triad above in 41 cells, below in the 2 tie cells | 43/43; triad above the best pair in 41 cells (ratio triad/pair up to 1.857) and below it at (p = 0.10, q = 0.115385: triad 1.1163, pair 1.2883) and (p = 0.20, q = 0.241379: 0.5491, 0.6923) |

All hypotheses held as written; no bar was missed.

## What the derivation says (confirmed)
- PyPhi's cause table weights each held-on background person's past state by the likelihood of the whole present state. The hub's likelihood factor sums over system states to 1 if all background people were on and to 2p otherwise, so the weight of "all on" is 1/(1+2p(2^b-1)), whatever q is. That is why a pair cut from a triad (b = 1) is weaker on the cause side than the stand-alone pair (b = 0): the hub's chance of firing given the person is on drops from 1-p to c_b.
- The effect side does not change with b, and never binds in the pair. The two families (hub->person with value Lh, person->hub with value Ls_b) compete; the smaller sets phi, and at an exact tie the both-links cut carries twice the phi with the same normalised phi, so PyPhi's tie rule (smallest of normalised phi, then largest phi) reports it. The doubling is exact, not approximate.
- Power: had I used the stand-alone formula for the in-context pairs, it would have been wrong in 43 of 43 cells (b = 1) and 43 of 43 (b = 2); the b = 1 formula is wrong for b = 2 in 43 of 43. The test can fail.

## What it says about triads versus dyads
- The laws do say something: with the in-context pair law, they predict the triad-versus-best-pair sign in all 43 fresh cells before running. The triad (three parties) is above its best pair in 41 cells, by up to a factor of 1.857, and below it in the 2 cells where the pair sits on an exact tie of its two cut families (the pair's phi doubles there).
- Hedges: this is one family of systems (all-on hubs, one noise level for all people, k = m). The "best pair" is the pair that contains the hub; two people have phi 0 here. The double of a tie is a property of PyPhi's tie rule as pinned, not a statement about organisations.

## Disclosure
- The law was derived before the grid ran, but after I had seen the 35 cells of `triad_vs_dyad` (which it matches to better than 1e-15, including its two ties); that grid counts as exploration. A first form of the law that I tried matched only 21 of those cells. The b = 2 case and the designed tie cells were never run before this grid.
- `run.py` had a bug in the cut-string code for subsystems whose node indices exceed 1 (it called `cut_matrix` with the subsystem size, not the network size); it failed before producing any number, and I fixed it in `run.py` before the run that is recorded. It is not part of the pre-registered files; `run.py` was committed after the run.
- The two quick-check cells were run once before the full grid (outputs match the laws).
