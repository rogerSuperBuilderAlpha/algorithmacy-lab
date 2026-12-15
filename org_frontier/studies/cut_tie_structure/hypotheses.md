# cut_tie_structure — hypotheses (fixed before any code of this study)

Date: 13 Dec 2026. Follows #1486 (cut_normalization_derivation), whose H4 was refuted: just below the input-noise onset
many cuts tie in normalized φ and PyPhi returns a different one of them than the derived list did. Tie counts seen there
at η* − 1e-6, in the order 1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2, (3,2,1,1) q2, (3,2,1,1) q3, 1of5, 2of5,
(2,1,1,1,1) q2, (2,1,1,1,1) q3, (2,2,1,1,1) q2: **3, 7, 15, 4, 2, 3, 2, 1, 31, 5, 4, 4, 3**. This study derives them from the
rule and the cut definition, and tests the derivation on points and rules not seen in #1486.

**What was looked at before writing this file.** The #1486 tie counts above; one scouting run of five rules (1of2, 1of3,
(2,1,1) q2, 2of4, (2,1,1,1) q2) at η* − 1e-6 and η = 0.25 that printed each tied cut's severed set (which voters' inputs to S
are severed, and the severed-connection count); and the fact that `sia` keeps the first strictly smaller key (ties are
exact float equality). No new PyPhi scores were seen for the hold-out rules below.

## Derivation (what the code will implement, from the rule alone)

State 0…0, n voters, N = n + 1. Below the onset the specified cause and effect states are 0…0 (tested below, H0). Let
P0(x) = P(S' = 0 | actual voters x) and p0 = P0(0…0) = 1 − p1. For a cut whose severed S-inputs are the voters in M and which
severs no S → voter connection, the cut probability of the specified state is g(M) = mean over x_M ∈ {0,1}^M of P0(x_M, 0…0),
so (cause and effect sides use the same p0 and g(M); the cause side is the smaller by the factor Z)
φ(M) = (p0 / Z)·L(M), L(M) = log2(p0 / g(M)), Z = (1 − f)·2ⁿ ≥ 1 (the count of observed patterns that commit 0).
Among cuts with that M the largest number of severed connections is |M|·n (every voter in M cut off from all n other
nodes, i.e. each voter in M its own part, cut outward); of these |M|·(n − 1) are voter → voter connections, which do not
exist in the network but are counted. Since φ > 0 below the onset, the normalized value φ / (severed count) is smallest for
the largest count, so the weakest cuts are the cuts of that form with the smallest L(M) / |M|. Voters that are equivalent
(same weight) enter L symmetrically, so tied cuts come in whole orbits of equivalent voters. For a product rule (OR),
g(M) = p0·(2(1−η))^(−|M|), so L(M) is exactly proportional to |M| and every non-empty M ties.

## Predictions

- **H0 (specified states).** At every test point below (η* − 1e-6, 0.15, 0.25), PyPhi's specified cause and effect states are
  0…0.
- **H1 (tie set from the rule).** At every test point, the set of tied cut matrices predicted by the formula (all M with
  L(M)/|M| within 1e-12 of the minimum; matrix = rows of the voters in M all ones) equals the set of tied minimizers of the
  full derived list from #1486 (`cuts.py`, all cuts, tolerance 1e-12), as sets of cut matrices. Test points: the 13 rules of
  #1486 at η* − 1e-6, 0.15 and 0.25, and six hold-out rules not seen in #1486 (new truth tables, f > 0.5): (3,1,1,1) q3,
  (2,2,1,1) q3, (2,2,1,1,1) q3, (3,2,1,1,1) q3, (3,2,1,1,1) q4, (4,2,1,1) q4, at 0.15, 0.25 and, where the onset equation
  has a root, η* − 1e-6.
- **H2 (sizes).** At η* − 1e-6 the 13 tie sizes are 3, 7, 15, 4, 2, 3, 2, 1, 31, 5, 4, 4, 3, in the order above (equivalently
  2ⁿ − 1 for the four OR rules and, for the others, the size of the orbit of equivalent voters or voter groups that attains
  the minimum of L(M)/|M|).
- **H3 (orbits).** For every test point, the tied set is invariant under every permutation of voters with equal weight.
- **H4 (the counted non-existent connections).** (a) Every tied cut has exactly |M|·(n − 1) voter → voter severed
  connections and n·|M| in total. (b) For each tied M with |M| ≥ 2, the cut that cuts the group M outward as one part
  (|M|·(N − |M|) severed) has normalized value equal to the tied value times n/(N − |M|) (> 1 for φ > 0), so it is not
  tied, within 1e-9, at every test point where such M exist.
- **H5 (list order).** A generator written here from the ordering rule in PyPhi's `combinatorics._set_partitions`,
  directions in the order in, out, both, first occurrence of each matrix kept, reproduces PyPhi's `SET_UNI/BI` list as an
  ordered sequence of cut matrices for N = 3, 4, 5, 6.
- **H6 (PyPhi's tie count).** At η* − 1e-6 for the 13 rules, `len(sia.ties)` equals the predicted tie size. **Stated
  expectation: partly refuted.** `sia` ties are exact float equality; for the OR rules the tied values are equal only to
  about 1e-16 (they are 2ⁿ − 1 different arithmetic paths), so I expect fewer exact ties than predicted there and equality
  for the rules whose tied cuts are permutations of equivalent voters.
- **H7 (which cut PyPhi returns).** At η* − 1e-6 for the 13 rules, and at the other test points, the cut matrix returned by
  `sia` equals the first predicted-tied cut in PyPhi's list order. **Stated expectation:** this holds wherever H6 holds
  for that point; where PyPhi's exact ties are fewer than predicted, the returned cut is whichever tied cut has the smallest
  float value, which this study does not try to predict.

## Controls

- **C1.** At every test point the float derived Φ (`cuts.py`) equals PyPhi's `sia` φ within 1e-12.

## Call rules

Each hypothesis is SUPPORTED or REFUTED by its exact criterion. A failed control stops the run. Failures are reported with
the numbers. H6 and H7 are scored on the criteria above, not on the stated expectations.
