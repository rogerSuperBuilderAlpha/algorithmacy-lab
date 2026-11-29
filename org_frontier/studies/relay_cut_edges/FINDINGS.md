# A third relay doubles φ because a two-edge cut finally gets a better ratio than a one-edge cut; the k = 4 value 2.0 was predicted and held

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), "or" chain S → B1..Bk → P1–P3 → S, mediator quota 1, r = 0, all-zero state. Hypotheses committed first (`477387626cb54503e30b7116411654d8b0829ae2`).
Control passed: stored `delay_quorum` whole Φ at d = 0, 1, 2 is 3.0, 1.0, 1.0 (to 1e-6), and the repo's C1 gate passed.
Disclosure: before committing I had compared PyPhi's φ against cut real edges at k = 1, 2 and 3 (H1, so not blind) and fitted the formula minimiser to the stored 3, 1, 1, 2 (H2, a fit). Only H3–H5 were fresh. `three_relays` (the earlier run that failed its control) and `relay_control_diagnosis` are the background.

**Scores: H1–H4 supported, H5 refuted.**

- **H1 SUPPORTED (known, not blind).** For all 1,061 (k = 1), 7,896 (k = 2) and 61,888 (k = 3) cuts, PyPhi's φ equals the number of cut real edges: 0 mismatches, worst difference 0.0.
- **H2 SUPPORTED (a fit).** The formula minimiser (smallest cut real edges per cut-matrix entry, then the largest edge count) gives Φ = 3, 1, 1, 2 at k = 0, 1, 2, 3.
- **H3 SUPPORTED (fresh).** PyPhi `sia` at k = 4 (eight nodes) gives full-group φ 2.0, as the formula predicted.
- **H4 SUPPORTED (fresh).** The cut PyPhi chose at k = 4 cuts 2 real edges and has 36 cut-matrix entries (normalised 1/18).
- **H5 REFUTED (fresh).** L_1 (largest cut-matrix size among cuts that cut exactly one real edge) is 3, 6, 9, 12 at k = 0..3 but **16** at k = 4, not 15. So L_1(k) = 3(k + 1) fails at k = 4. The second part held: L_2 is 6, 10, 16, 26, 36 and L_2 > 2·L_1 is false at k = 0, 1, 2 and true at k = 3 (26 > 24) and k = 4 (36 > 32).

## Why a third relay doubles φ (the reading)

At the all-zero state each cut's φ is the number of real edges it cuts. PyPhi picks the cut with the smallest ratio of real edges cut to cut-matrix entries. With k relays a one-edge cut can have at most L_1 entries (ratio 1/L_1) and a two-edge cut at most L_2 entries (ratio 2/L_2). The two-edge cut wins when L_2 > 2·L_1. That is false for k = 0, 1, 2 (the best ratios are 1/3, 1/6, 1/9 and φ = 3, 1, 1; at k = 0 the one-, two- and three-edge cuts tie at 1/3 and the largest edge count, 3, is taken) and first true at k = 3 (1/13 beats 1/12), giving φ = 2. At k = 4 it is still true (1/18 beats 1/16), so φ stays 2.

## Post-hoc (not scored)

- L_1 grows by 3 per relay up to k = 3 and by 4 at k = 4. I did not look into why.
- The formula for k = 5 was started and stopped before finishing; no k = 5 value is claimed.

## Limits

Only the all-zero state; whole Φ over all reachable states is not computed at k = 4. Only "or" with quota 1 and r = 0. "Why" is shown by matching the formula to PyPhi at k = 0..4; it is not a proof for all k.

## Reproduce

`python org_frontier/studies/relay_cut_edges/run.py --quick`, then `run.py --write` (about 35 minutes on a busy box).
