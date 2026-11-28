# Findings: why raw φ is the cut count

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (448270ac, branch `study/nov28-topo-batch10`) before any run. PyPhi IIT 4.0
(pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: k = 3 AND/AND all-ones, 150 of 150 partitions raw φ = count, reported φ 12.0.

## Disclosures

- The full run was done **twice**. First run (kept in `results/first_run_output.txt`): H1, H2, H4 supported, **H3 printed REFUTED**:
  the repertoire check counted 0 of every partition set. Cause: my readout assumed PyPhi returns a table of 2^n values, but it returns the
  single probability at the specified state (a 0-d array), so my code returned nothing. That is a mistake in my script, not evidence against the derivation.
- While diagnosing, I printed the repertoire values of three k = 3 partitions by hand (1.0 unpartitioned; partitioned 0.125 and 0.000488,
  which are 2^-3 and 2^-11, the counts of those partitions) before the corrected run. So H3 was seen holding on three partitions before the rerun.
- I fixed the readout and reran everything (`results/results.json` is from the second run). H1, H2, H4 are identical in both runs.

## Hypotheses

- H1 (effect value = cut count, every partition, 8 matched systems): **SUPPORTED**.
- H2 (cause value = cut count, every partition, 8 matched systems): **SUPPORTED**.
- H3 (unpartitioned probability 1.0 and partitioned 2^-count, every partition): **SUPPORTED after the readout fix** (REFUTED in the first run because of the bug above).
- H4 (AND/AND all zeros, k = 2..4: effect value follows the derivation's formula, and raw φ differs from the count somewhere): **SUPPORTED**.
  Stronger than predicted: raw φ differs from the count for every one of the 22, 150 and 1061 partitions, and so do the cause value and the effect value.

| system, state | k | partitions | effect = count | cause = count | raw φ = count |
|---|---:|---:|---:|---:|---:|
| AND/AND, all ones | 2, 3, 4, 5 | 22, 150, 1061, 7896 | all | all | all |
| OR/OR, all zeros | 2, 3, 4, 5 | 22, 150, 1061, 7896 | all | all | all |
| AND/AND, all zeros | 2, 3, 4 | 22, 150, 1061 | none | none | none |

## What is and is not explained

- **Effect side: derived and checked.** Unpartitioned, the all-ones state follows all-ones with probability 1. A cut input is replaced by a fair coin;
  an AND node with c cut inputs, the rest 1, is 1 with probability 2^-c. The partitioned probability is 2^-(total cut connections), and the value is
  the base-2 logarithm of its inverse, the count. OR/OR all-zeros is the mirror image. H3 checks the two probabilities directly.
- **Cause side: checked, not derived.** Every partition's cause value equals the count (H2), but I do not have an argument for why.
- **Different state: the derivation's formula is checked for the effect side only.** For AND/AND all zeros the effect value is
  -log2(1 - 2^-(n-1)) for each node that has all of its inputs cut, nothing for the others. The cause value there is not predicted.
- Not tested: mismatched rules, rings, k = 6 (the identity there is `pairs_cut`), states other than all-ones and all-zeros.
