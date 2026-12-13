# cut_tie_structure — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion`** module),
`SYSTEM_PARTITION_TYPE = SET_UNI/BI`. Hypotheses committed first (`4311c0ef`); no amendments. Full run: `--jobs 2 --write`.
Output: `results/run_output.txt`, `results/results.json`. The CI output (`--quick`) contains no timings.

**Scores as pre-registered: H0, H1, H2, H3, H4, H5 supported; H6 and H7 refuted. (6 of 8.)** Control C1 passed (57 points).
The two predictions you asked for are the sizes of the tie set (H2, supported for all 13 rules) and which tied cut PyPhi
returns (H7, refuted as written; a restricted form H7b holds, see below).

## What was derived

State 0…0, n voters (N = n + 1 nodes). Below the onset PyPhi's specified cause and effect states are 0…0 (H0, all 57 points).
Let P0(x) = P(S' = 0 | actual voters x), p0 = P0(0…0), Z = (1 − f)·2ⁿ. For a cut that severs the voter → S inputs of the voters
in M and no S → voter connection, the cut probability of the specified state is g(M) = mean over x_M ∈ {0,1}^M of
P0(x_M, 0 elsewhere), and

- L(M) = log2(p0 / g(M)),  φ(M) = (p0 / Z)·L(M).
- Among cuts with that M the most connections severed is |M|·n: every voter in M is its own part and is cut off from all
  n other nodes. Of these, |M|·(n − 1) are voter → voter connections. Those connections do not exist in the network, but
  they are counted in the severed total, so this cut has the smallest normalized value φ(M) / (|M|·n) among cuts with that M.
- Below the onset φ > 0, so the weakest cuts are the M that minimize L(M) / |M|. `predict.py` computes this from the rule
  alone (no PyPhi, no cut list), with tolerance 1e-12.
- **Voters of equal weight enter L symmetrically, so tied cuts come in whole sets of relabelled equivalent voters** (H3).
- **For OR rules** g(M) = p0·(2(1 − η))^(−|M|), so L(M) is exactly proportional to |M| and every non-empty M ties:
  2ⁿ − 1 tied cuts (3, 7, 15, 31 for n = 2, 3, 4, 5).
- **The counted non-existent connections decide which cut ties.** A group M cut outward as one part severs |M|·(N − |M|)
  connections, not |M|·n, so its normalized value is the tied value times n / (N − |M|) > 1: it is not tied (H4b).
  If voter → voter connections were not counted, every cut with the same M would have the same count and these would tie too.
  (This sentence is a description of the formula, not a tested hypothesis.)

## Results

- **H0 SUPPORTED.** Specified states are 0…0 at all 57 test points.
- **H1 SUPPORTED.** At all 57 points the tie set predicted from the rule equals the tied minimizers of the full derived list
  (7896 cuts for n = 5), as sets of cut matrices. This includes six hold-out rules not seen in #1486 (new truth tables).
- **H2 SUPPORTED.** The 13 tie sizes at η* − 1e-6 are 3, 7, 15, 4, 2, 3, 2, 1, 31, 5, 4, 4, 3 (1of2, 1of3, 1of4, 2of4,
  (2,1,1) q2, (2,1,1,1) q2, (3,2,1,1) q2, (3,2,1,1) q3, 1of5, 2of5, (2,1,1,1,1) q2, (2,1,1,1,1) q3, (2,2,1,1,1) q2), exactly as
  pre-registered.
- **H3 SUPPORTED.** Tie sets are invariant under permuting equal-weight voters at every point.
- **H4 SUPPORTED.** Tied cuts have |M|·(n − 1) voter → voter connections and n·|M| in total; group cuts exceed the tied
  value by n/(N − |M|), within 1e-9.
- **H5 SUPPORTED.** The list generated here from PyPhi's partition-order rule equals PyPhi's `SET_UNI/BI` list as an ordered
  sequence for N = 3, 4, 5, 6 (22, 150, 1061, 7896 cuts).
- **H6 REFUTED (as expected).** `len(sia.ties)` equals the predicted size for 7 of 13 rules. It differs for six: the four OR
  rules (PyPhi reports 1 tie for each, predicted 3, 7, 15, 31), (3,2,1,1) q2 (PyPhi 1, predicted 2) and (2,1,1,1,1) q2
  (PyPhi 2, predicted 4). PyPhi's ties are exact float equality; the tied values here are equal analytically but differ by
  about 1e-16 numerically. The pre-registered expectation said the equal-weight rules would match; that was **also wrong** for
  those last two, so the refutation is wider than the OR rules.
- **H7 REFUTED.** At 44 of 57 points the cut `sia` returns is the first predicted-tied cut in list order. The 13 misses are
  all points with fewer PyPhi ties than predicted.
- **H7b SUPPORTED (restricted form, written in the code as a check).** At the 42 points where PyPhi's tie count equals the
  predicted size, `sia` returns the first predicted-tied cut in list order, 42 of 42. That is the pre-registered expectation
  stated in H7 applied only where H6 holds.
- **C1 PASS.** Derived Φ equals PyPhi's `sia` φ within 1e-12 at all 57 points.

## Post-hoc observation (not pre-registered)

Where PyPhi's returned cut is not first in list order, it is **the last predicted-tied cut in list order for all 12 OR-rule
points** (1of2 rank 2 of 3, 1of3 rank 6 of 7, 1of4 rank 14 of 15, 1of5 rank 30 of 31, each at η* − 1e-6, 0.15, 0.25) and rank 2
of 4 for (2,1,1,1,1) q2 at η* − 1e-6. That the OR-rule pick is the last in order is a pattern in these 12 points. I did not
derive why the float noise falls that way, so I do not call it a prediction. (3,2,1,1) q2 has PyPhi 1 tie of 2 predicted, and
its pick is the first in order.

## Answer

The cuts tie because below the onset the weakest cut for each set M of voters is "each voter in M cut off from everyone",
its score is proportional to L(M) and its severed total is |M|·n, and L(M)/|M| is the same for every M that is a relabelling
of an equivalent voter set (or for every M, for OR rules). The tie size is the number of minimizers of L(M)/|M| and is
predictable from the rule (13 of 13). Which tied cut PyPhi returns is predictable only when PyPhi sees the ties as exact
(42 of 42 points); with float noise it picks whichever is smallest numerically, which here was usually the last in list order.

## Caveats

Up to five voters and the 13 rules plus six hold-outs. The factor 1/(severed count) is a definition from #1486, not proved
here. PyPhi was built with a stub `graphillion`; the `SET_UNI/BI` partitions do not use it. The OR-rule closed form for g(M)
is checked through H1 and H2, not separately proved beyond the product argument above.
