# Findings: the cause half

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (d13b037d, branch `study/nov28-topo-batch13`) before any cause-side repertoire was read.
PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed (k = 3 AND/AND all-ones, 150 of 150, reported φ 12.0). The main run (`run.py`, output in `results/run_output.txt`) was done once.

## Hypotheses

- H1 (matched systems: specified cause and effect states are the current state; cause-side probability 1.0 unpartitioned, 2^-count partitioned, every partition): **SUPPORTED** (22, 150, 1061, 7896 of each, AND/AND all-ones and OR/OR all-zeros, k = 2..5).
- H2 (AND/AND all-zeros, k = 2..4: cause value = effect value in every partition): **REFUTED**. Cause = effect in only 3 of 22, 19 of 150, 130 of 1061 partitions. The specified states were both all zeros, as predicted.
- H3 (OR/OR all-ones, k = 2..4: both specified states all ones, cause = effect everywhere, raw φ differs from the count somewhere): **REFUTED**. The specified cause state is not the current state: (1, 1, 0), (1, 1, 0, 0), (1, 1, 0, 0, 0). Cause = effect in 1 of 22, 4 of 150, 14 of 1061 partitions. (Raw φ differs from the count in every partition, as predicted.)
- H4 (OR/OR all-ones: effect value follows the mirrored formula): **SUPPORTED**, every partition.

What went wrong in H2/H3: my reading was right about the probabilities but I took the cause value to be just the log-ratio of those probabilities. It is that log-ratio times a selectivity factor (below).

## Post hoc (not pre-registered; `post_hoc.py`, output in `results/post_hoc_output.txt`)

Written after seeing H2 and H3 fail, and edited once (the selectivity check was added after the first post hoc run) before its final run.
- First guess, **refuted**: that the cause side cuts rows (outputs) instead of columns (inputs). The rows formula matches only some partitions (for example 10 of 22) outside the matched systems.
- The columns formula (same as the effect side) matches the partitioned cause probability for the *specified cause state* in all partitions of all twelve systems.
- Cause value = (cause selectivity) × log2(unpartitioned / partitioned probability) in every partition of every system; the effect value likewise with effect selectivity. The effect selectivity is 1.0 everywhere.
  The cause selectivity is 1.0 in AND/AND all-ones and OR/OR all-zeros, and constant within each of the other systems: 0.25, 0.090909, 0.038462 for k = 2, 3, 4 (that is 1/4, 1/11, 1/26).
  Those three values fit 1/(2^n − n − 1) with n = 3, 4, 5 nodes. That is three points; I have not explained why.
- So raw φ = min(cause, effect) = count exactly when the cause selectivity is 1, which holds in the matched systems.

## What is and is not explained

- Explained and checked: why the cause half is the count in the matched systems (same forward probability, selectivity 1).
- Not explained: why the cause selectivity is 1 there and 1/(2^n − n − 1) in the other states; why the specified cause state in OR/OR all-ones is (1, 1, 0, ...).
- Not tested: mismatched rules, rings, k = 6.
