# Findings: spare_cause_law

Hypotheses were committed first (commit `1f4ceb2e`, `hypotheses.md`). All 86 cells were then run with PyPhi pin `b78d0e342`, `new_big_phi.sia`, all-ones present state. Numbers are in `results/results.json`.

**Result: six of six hypotheses supported, no misses.**

| | Hypothesis | Held |
|---|---|---|
| H1 | cause φ = g(p)·a/D in cells of A and B | 78/78 (largest difference 8.3e-17) |
| H2 | cause cut = person 1's outgoing links | 78/78 |
| H3 | cause state = hub on + first k people on | 86/86 |
| H4 | effect φ and system φ ≤ 1e-9 | 86/86 (all exactly 0) |
| H5 | "any yes" (k = 1) cause φ = 0 | 8/8 |
| H6 | effect cut = person 1's outgoing links | 78/78 |

Here g(p) = (1−p)(1+log2(1−p)), a = (1−q)^m, D = 2^m·h·(a+q^m), h = r(1−2p)+p, r = P(Bin(m,½) ≥ k).

Per-rule counts are all full (see `run.py` output): 3-of-2, 4-of-2, 4-of-3, 5-of-2, 5-of-3, 5-of-4, 6-of-3, 6-of-5 at 9/9; 7-of-2, 7-of-4, 7-of-6 at 2/2; 3-of-1 and 5-of-1 at 4/4.

Example values (cause φ, equal to the prediction): (3,2) p=.03 q=.05: 0.231810; (4,3) .10/.15: 0.136153; (5,4) .25/.35: 0.038157; (6,5) .03/.35: 0.106507; (7,2) .10/.15: 0.007015; (7,6) .10/.35: 0.039235. Positive cause values range from 0.006924 to 0.231810.

## What this does and does not show

- The formula was found after seeing 84 stored cells (disclosed in hypotheses.md); this study tests it on rules (7 people), and p and q values it never saw. It held everywhere.
- The cut being person 1 is again the cut the code returns. This study does not check whether other cuts tie (see BACKLOG).
- No derivation of g(p) from first principles; the formula is a fit that now has prospective support.
- Still unexplained (carried from hypotheses.md): the same one-cut calculation applied at k = m would give a value below the stored value there, and for r > ½ the all-yes Cut P value is lower than this formula but PyPhi returns the formula's value.
- Single present state (all ones), commit noise p and people noise q only.
- No run defects; no cell was rerun or dropped.
