# Findings: when two cut families of a group of three or four tie, the score does not double

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit a93533d414ff66522bb0d77194cd940f8e28ff82. All numbers from `results/results.json`. Fresh grid: 75 group cells (five systems — stand-alone triad, triad in a four-party hub, triad in a five-party hub, stand-alone tetrad, tetrad in a five-party hub — at p in {0.07, 0.14, 0.21, 0.29, 0.37}, each at q*, q* − 0.001, and q* + 0.001) plus 7 pair-tie controls.

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 pair doubling still happens (phi and cut '0110') | 7/7 each, 1e-9 | 7/7 phi (largest difference 4.4e-16), 7/7 cut |
| C2 undoubled law holds a step off the tie (phi and named family cut; not both-families) | 50/50 each, 1e-9 | 50/50 phi (largest difference 1.8e-15), 50/50 cut, 50/50 not both |
| C3 the two sides of q* are opposite families (people->hub before, hub->people after) | 50/50 | 50/50 |
| H1 no doubling at the tie: phi equals the undoubled law, 25/25, 1e-9 | 25/25 | 25/25; largest difference 6.7e-16 |
| H1 (wording) "equivalently" \|phi − 2 × law\| > 0.05 in every cell | 25/25 | **refuted as written, 23/25.** The two misses are r=2,b=2,p=0.37 (phi 0.030925938) and r=3,b=1,p=0.37 (phi 0.040162565). In both, phi matches the undoubled law to float precision, so \|phi − 2 × law\| equals the undoubled phi itself, which I had already recorded as 0.0309 and 0.0402, both below 0.05. A true double would have missed the undoubled law by that same amount, which the first H1 bar already rules out (and did). The 0.05 figure was a wording error, not a doubling. |
| H2 reported cut at the tie is one family, not both | 25/25 | 25/25; never the both-families cut |

All three controls held. The first sentence of H1 and all of H2 held in all 25 tie cells. The "equivalently … > 0.05" clause of H1 is refuted as written on two cells, for the arithmetic reason above, not because any cell doubled.

## What the derivation says (confirmed)
- For a pair (r = 1), the both-links cut has the same normalised phi as each single link and a larger raw phi, so PyPhi's tie rule reports it and doubles the score. That still happens: all 7 fresh pair-tie controls doubled, cut '0110'.
- For r >= 2, each single family covers r^2 cut-matrix cells (including people-to-people cells) and the both-families cut covers r(r+1) cells. Those normalised values are equal only when r = 1. In every one of the 25 designed ties, PyPhi reported a single family and the undoubled law (largest difference 6.7e-16). A step of 0.001 off the tie, the law and the named family still match (50/50), and the family switches sides across q* exactly as predicted (people->hub just before, hub->people just after).

## Disclosure
- Exploratory PyPhi probes at p = 0.12 only, for (r, b) in {(2, 0), (2, 1), (3, 0)}, at q*, q* + 0.002, and q = 0.08, were run before pre-registration and are described in hypotheses.md. No cell of this grid had been run.
- `run.py` and `__init__.py` were written after the pre-registration commit and before the official grid; they are not part of the pre-registered files. `run.py` was not changed after the official run.
- The 0.05 margin in the second sentence of H1 was a wording error I failed to catch against the smallest predicted phi (0.0309), already printed when predictions.json was generated.

## Limits
- One family of systems: all-on hubs that need all their people, one noise level for all people. Mixed states, asymmetric noise, and k < m are not tested.
- The "both-families cut has raw phi 2Φ" step of the derivation is used only to explain why that cut should lose for r >= 2; this study does not separately measure the both-families cut's value, only that it is not the one PyPhi reports.
- The doubling itself is a property of PyPhi's tie rule as pinned, not a statement about organisations.
