# A cause-side formula for spare voters, found after the fact, tested on new rules and noise levels

Fixed before any computation for this study. `predictions.json` (from `laws.py`) holds every predicted cause value. Nothing here has been run or probed.

## Gap

`spare_voter_rule` found that the minimum cause cut of a k-of-m threshold hub (2 ≤ k < m, all-ones present state, commit noise p, people noise q) is one person's outgoing links, and that the observed cause φ differs from the "all yes" formula by a factor that does not depend on q. `spare_voter_rule/BACKLOG.md` item 1 asks for that factor.

## The formula, and how it was obtained (disclosed)

After seeing that the minimum cut is person 1's outgoing links, I did a one-cut Bayes calculation of its cause value (the same style as the one behind `conjunctive_cause_law`): with the specified past state (hub on, k people on), person 1's link to the hub replaced by chance gives a probability ratio 2(1 − p), so the cut's value is

cause φ = g(p) · a / D, with g(p) = (1 − p)(1 + log2(1 − p)), a = (1 − q)^m, D = 2^m · h · (a + q^m), h = r(1 − 2p) + p, r = fraction of the 2^m people-states with at least k people on.

I then compared it with the 84 cells with 2 ≤ k < m in `threshold_hub_laws` (68) and `spare_voter_rule` (16): it matched all 84 to 1e-6. That match is on data I had seen, so it is not evidence. Two things I cannot explain, stated now: (1) the same calculation for the "all yes" hub (k = m) would give a value below the stored cause φ there, so the calculation is not the whole story; (2) for rules with r above one half, the all-yes formula's Cut P value is lower than this one, yet PyPhi's value equals this one. The formula is therefore a description that fits 84 cells, with a derivation I do not trust, and this study is its test on cells it has not seen.

## Setup

k-of-m threshold hub as in `threshold_hub_laws`, all-ones present state, PyPhi pin `b78d0e342`, `new_big_phi.sia`. Tolerance 1e-6 (1e-9 for zero).

- A (72 cells): (m, k) in (3,2), (4,2), (4,3), (5,2), (5,3), (5,4), (6,3), (6,5); p in {0.03, 0.10, 0.25}; q in {0.05, 0.15, 0.35}. These rules were run before but at other p and q (none of these p, q values was used).
- B (6 cells, eight nodes): (7,2), (7,4), (7,6) at p = 0.10, q in {0.15, 0.35}; no seven-person rule has been run.
- C (8 cells): "any yes" (k = 1) with m = 3 and 5, p in {0.03, 0.25}, q in {0.05, 0.35}.

Example predictions: (3,2), p = 0.03, q = 0.05: 0.231810; (4,3), p = 0.10, q = 0.15: 0.136153; (5,4), p = 0.25, q = 0.35: 0.038157; (6,5), p = 0.03, q = 0.35: 0.106507; (7,2), p = 0.10, q = 0.15: 0.007015; (7,6), p = 0.10, q = 0.35: 0.039235.

## Predictions

- **H1 (the formula).** In the 78 cells of A and B, cause φ equals g(p) · a / D. 78 of 78.
- **H2 (the cut).** In the same 78 cells the minimum cause cut is exactly person 1's outgoing links. 78 of 78.
- **H3 (the state).** In all 86 cells the cause state is the hub on plus the first k people on and the rest off. 86 of 86.
- **H4 (effect and system).** Effect φ and system φ are zero (at most 1e-9) in all 86 cells. 86 of 86.
- **H5 ("any yes").** Cause φ is zero (at most 1e-9) in the 8 cells of C. 8 of 8.
- **H6 (effect cut).** In the 78 cells of A and B the minimum effect cut is exactly person 1's outgoing links. 78 of 78.

## What would count as refutation

Any miss refutes a hypothesis; I report how many held per rule and the misses. A failure of H1 in only some rules or some noise levels would be the finding. Anything worked out afterwards is post-hoc and labelled so.

## Exploration disclosed

Before this file: the formula check on the 84 stored cells described above. No cell of A, B or C has been run.
