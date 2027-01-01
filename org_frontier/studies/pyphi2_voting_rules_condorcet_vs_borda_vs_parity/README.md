# PyPhi 2.0 Study: Constitutional Voting Rules and Pivotal Voters

This study compares six binary voting rules and asks whether giving more voters the power to change the outcome produces greater system integration. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81), with independent output noise epsilon = 0.05. All votes are binary. Binary majority is the Condorcet rule for two alternatives. Ranked ballots and Borda counts are not modeled.

## Design

- Three-parent Mobius heterarchy: unit u reads (u, (u + 1) mod n, (u + n//2) mod n). Sizes n = 5 and 6 use EXACT; n = 16 and 20 use UPPER_BOUND.
- Five-parent comparison: n = 5, all-to-all, EXACT. Parents are ordered starting with u itself.
- States: d = 0 is all-1; d = 1 flips unit 0 to 0; d = 2 flips units 0 and 1 to 0. Only these three states are evaluated, giving 90 primary evaluations.
- All rules declare the same neighborhood, with one necessary exception. Under dictatorship every unit copies unit 0. If unit 0 is absent from the neighborhood, a connection from unit 0 is added. The JSON lists these extra edges. PyPhi removes declared connections on which the output does not depend, so effective graphs differ between rules.
- The primary weighted oligarchy uses (2, 1, 1) with threshold >= 3 at k = 3 and (3, 1, 1, 1, 1) with threshold >= 4 at k = 5. The first weight always belongs to the unit itself.
- The three-parent counterpart of supermajority_4_of_5 is OR (sum >= 1). The actual four-of-five supermajority is evaluated at n = 5, k = 5.

## Analytical Pivotal-Voter Fractions

For each input, the pivotal fraction is the proportion of all uniformly weighted parent assignments for which flipping that input changes the unit's deterministic output. The mean is the sum of these Boolean influences divided by k. Every closed-form value is checked against exhaustive enumeration.

| Rule | Definition (k = 3; k = 5) | k = 3 per parent | k = 3 mean | k = 5 per parent | k = 5 mean |
|---|---|---|---|---|---|
| dictatorship | every unit copies unit 0 | unit 0: 1; others: 0 | 1/3 | unit 0: 1; others: 0 | 1/5 |
| unanimity_veto | AND: sum >= 3; k = 5: AND: sum >= 5 | 1/4, 1/4, 1/4 | 1/4 | 1/16, 1/16, 1/16, 1/16, 1/16 | 1/16 |
| weighted_oligarchy | weights (2, 1, 1), threshold >= 3; k = 5: weights (3, 1, 1, 1, 1), threshold >= 4 | 3/4, 1/4, 1/4 | 5/12 | 7/8, 1/8, 1/8, 1/8, 1/8 | 11/40 |
| simple_majority_condorcet | sum >= 2; k = 5: sum >= 3 | 1/2, 1/2, 1/2 | 1/2 | 3/8, 3/8, 3/8, 3/8, 3/8 | 3/8 |
| supermajority_4_of_5 | OR: sum >= 1; k = 5: sum >= 4 | 1/4, 1/4, 1/4 | 1/4 | 1/4, 1/4, 1/4, 1/4, 1/4 | 1/4 |
| deliberative_parity_xor | odd parity (XOR) | 1, 1, 1 | 1 | 1, 1, 1, 1, 1 | 1 |

For dictatorship, dividing by the expanded number of declared inputs gives a slightly smaller average: 3/10, 7/24, 17/64, and 21/80 at k = 3 for n = 5, 6, 16, and 20. Both normalizations are stored.

At k = 5, the weighted rule is satisfied when self is 1 and at least one other voter is 1, or when all four other voters are 1. Thus self is pivotal in 14/16 assignments, and each other voter is pivotal in 2/16.

## Whole-System Integration under IIT_4_0_2026

Cells show whole-system phi_s (partition_score). PyPhi chooses the partition with the smallest partition_score, the normalized phi before the intrinsic-information cap. A null score means that PyPhi returned a null analysis. Survival means phi_s > 1e-9.

### n = 5, k = 3 (EXACT)

| Rule | Mean pivotal fraction | d = 0 | d = 1 | d = 2 | Positive states |
|---|---|---|---|---|---|
| dictatorship | 1/3 | 0.000000 (null) | 0.000000 (null) | 0.000000 (null) | none |
| unanimity_veto | 1/4 | 0.001119 (0.290361) | 0.000000 (0.000000) | 0.000000 (0.000000) | d = 0 |
| weighted_oligarchy | 5/12 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| simple_majority_condorcet | 1/2 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.301733 (0.050289) | d = 2 |
| supermajority_4_of_5 | 1/4 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| deliberative_parity_xor | 1 | 0.370003 (0.153540) | 0.370003 (0.153540) | 0.370003 (0.153540) | d = 0, d = 1, d = 2 |

### n = 6, k = 3 (EXACT)

| Rule | Mean pivotal fraction | d = 0 | d = 1 | d = 2 | Positive states |
|---|---|---|---|---|---|
| dictatorship | 1/3 | 0.000000 (null) | 0.000000 (null) | 0.000000 (null) | none |
| unanimity_veto | 1/4 | 0.001306 (0.136139) | 0.000000 (0.000000) | 0.000000 (0.000000) | d = 0 |
| weighted_oligarchy | 5/12 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| simple_majority_condorcet | 1/2 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| supermajority_4_of_5 | 1/4 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| deliberative_parity_xor | 1 | 0.444003 (0.097242) | 0.444003 (0.097242) | 0.444003 (0.097242) | d = 0, d = 1, d = 2 |

### n = 16, k = 3 (UPPER_BOUND)

| Rule | Mean pivotal fraction | d = 0 | d = 1 | d = 2 | Positive states |
|---|---|---|---|---|---|
| dictatorship | 1/3 | 0.000000 (null) | 0.000000 (null) | 0.000000 (null) | none |
| unanimity_veto | 1/4 | 0.003481 (0.011321) | 0.000000 (0.000000) | 0.000000 (0.000000) | d = 0 |
| weighted_oligarchy | 5/12 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| simple_majority_condorcet | 1/2 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| supermajority_4_of_5 | 1/4 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| deliberative_parity_xor | 1 | 1.184009 (0.011321) | 1.184009 (0.011321) | 1.184009 (0.011321) | d = 0, d = 1, d = 2 |

### n = 20, k = 3 (UPPER_BOUND)

| Rule | Mean pivotal fraction | d = 0 | d = 1 | d = 2 | Positive states |
|---|---|---|---|---|---|
| dictatorship | 1/3 | 0.000000 (null) | 0.000000 (null) | 0.000000 (null) | none |
| unanimity_veto | 1/4 | 0.004352 (0.005928) | 0.000000 (0.000000) | 0.000000 (0.000000) | d = 0 |
| weighted_oligarchy | 5/12 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| simple_majority_condorcet | 1/2 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| supermajority_4_of_5 | 1/4 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| deliberative_parity_xor | 1 | 1.327831 (0.005824) | 1.327831 (0.005824) | 1.327831 (0.005824) | d = 0, d = 1, d = 2 |

### n = 5, k = 5 (EXACT)

| Rule | Mean pivotal fraction | d = 0 | d = 1 | d = 2 | Positive states |
|---|---|---|---|---|---|
| dictatorship | 1/5 | 0.000000 (null) | 0.000000 (null) | 0.000000 (null) | none |
| unanimity_veto | 1/16 | 0.000018 (0.611377) | 0.000000 (0.000000) | 0.000000 (0.000000) | d = 0 |
| weighted_oligarchy | 11/40 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| simple_majority_condorcet | 3/8 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| supermajority_4_of_5 | 1/4 | 0.000000 (0.000000) | 0.000000 (0.000000) | 0.000000 (0.000000) | none |
| deliberative_parity_xor | 1 | 0.062500 (0.014469) | 0.000000 (0.000000) | 0.000000 (0.000000) | d = 0 |

## Interpretation

1. Three-parent parity is positive in all 12/12 three-parent conditions. It has the highest phi_s in every configuration at consensus d = 0, reaching 1.184009 at n = 16 and 1.327831 at n = 20.
2. Unanimity is positive only at d = 0, in all five configurations, and its 2026 phi_s is very small. Unanimity has the highest partition_score at d = 0 in four of five configurations. At n = 16, k = 3, d = 0, unanimity and parity have the same partition_score, 0.011321.
3. Simple majority is positive only at n = 5, k = 3, d = 2, where phi_s = 0.301733. Dictatorship, weighted oligarchy, OR at k = 3, and the four-of-five supermajority at k = 5 are zero in every tested state.
4. Five-parent all-to-all parity is positive at consensus (0.062500) and zero at d = 1 and d = 2. Every unit in that system computes the same parity, so the deterministic next state is always all-0 or all-1.
5. The average pivotal fraction alone does not determine integration. AND and OR have the same pivotal fraction, 1/4, at k = 3, yet unanimity is positive at d = 0 and OR is zero. Majority at k = 3 has a higher pivotal fraction than AND and is positive in only one of 12 three-parent conditions. Each row also stores the pivotal fraction at the evaluated current state.

## Big Phi at n = 5, d = 0

All 12 values were computed with pyphi.analyze(). Relation counts are analytical combinatorial counts. Raw whole-system values are retained for all rules. The gated value is set to zero when whole-system phi_s = 0, following the lab methodology.

| k | Rule | phi_s | Raw big_phi | Distinctions | Relations | Gated big_phi |
|---|---|---|---|---|---|---|
| 3 | dictatorship | 0.000000 | 1.06 | 1 | 1 | 0.00 |
| 3 | unanimity_veto | 0.001119 | 2,197,763.56 | 31 | 45,934,571 | 2,197,763.56 |
| 3 | weighted_oligarchy | 0.000000 | 24,028.80 | 31 | 324,611 | 0.00 |
| 3 | simple_majority_condorcet | 0.000000 | 1,048,997.32 | 30 | 12,199,915 | 0.00 |
| 3 | supermajority_4_of_5 | 0.000000 | 2.35 | 5 | 26 | 0.00 |
| 3 | deliberative_parity_xor | 0.370003 | 446.56 | 11 | 2,047 | 446.56 |
| 5 | dictatorship | 0.000000 | 1.06 | 1 | 1 | 0.00 |
| 5 | unanimity_veto | 0.000018 | 109,598,531.15 | 31 | 2,147,483,647 | 109,598,531.15 |
| 5 | weighted_oligarchy | 0.000000 | 173,899.87 | 30 | 4,784,127 | 0.00 |
| 5 | simple_majority_condorcet | 0.000000 | 10,830,679.85 | 25 | 33,554,431 | 0.00 |
| 5 | supermajority_4_of_5 | 0.000000 | 216,243,940.58 | 30 | 1,073,741,823 | 0.00 |
| 5 | deliberative_parity_xor | 0.062500 | 0.58 | 1 | 1 | 0.58 |

The largest relation count, 2,147,483,647 for five-parent unanimity, equals 2^31 - 1: every nonempty subset of its 31 distinctions forms a relation.

## Maximal Complexes

Maximal complexes were computed for every primary state at n = 5 and n = 6, and skipped at n = 16 and n = 20.

| n | k | Rule | d = 0 | d = 1 | d = 2 |
|---|---|---|---|---|---|
| 5 | 3 | dictatorship | [0]: 0.074001 | [0]: 0.074001 | [0]: 0.074001 |
| 5 | 3 | unanimity_veto | [4]: 0.074001 | [2]: 0.074001 | [2]: 0.074001 |
| 5 | 3 | weighted_oligarchy | [4]: 0.074001 | [4]: 0.074001 | [3]: 0.074001 |
| 5 | 3 | simple_majority_condorcet | none | [4]: 0.074001 | [0, 1, 2, 3, 4]: 0.301733 |
| 5 | 3 | supermajority_4_of_5 | none | none | [4]: 0.074001 |
| 5 | 3 | deliberative_parity_xor | [0, 1, 2, 3, 4]: 0.370003 | [0, 1, 2, 3, 4]: 0.370003 | [0, 1, 2, 3, 4]: 0.370003 |
| 6 | 3 | dictatorship | [0]: 0.074001 | [0]: 0.074001 | [0]: 0.074001 |
| 6 | 3 | unanimity_veto | [5]: 0.074001 | [4]: 0.074001 | [2]: 0.074001 |
| 6 | 3 | weighted_oligarchy | [5]: 0.074001 | [5]: 0.074001 | [5]: 0.074001 |
| 6 | 3 | simple_majority_condorcet | none | [5]: 0.074001 | [5]: 0.074001 |
| 6 | 3 | supermajority_4_of_5 | none | none | none |
| 6 | 3 | deliberative_parity_xor | [0, 1, 2, 3, 4, 5]: 0.444003 | [0, 1, 2, 3, 4, 5]: 0.444003 | [0, 1, 2, 3, 4, 5]: 0.444003 |
| 5 | 5 | dictatorship | [0]: 0.074001 | [0]: 0.074001 | [0]: 0.074001 |
| 5 | 5 | unanimity_veto | [4]: 0.074001 | [0]: 0.074001 | none |
| 5 | 5 | weighted_oligarchy | none | [4]: 0.074001 | [4]: 0.074001 |
| 5 | 5 | simple_majority_condorcet | none | none | [4]: 0.074001 |
| 5 | 5 | supermajority_4_of_5 | none | [1, 2, 3, 4]: 0.118471 | [0, 1]: 0.148001 |
| 5 | 5 | deliberative_parity_xor | [0, 1, 2, 3, 4]: 0.062500 | none | none |

## IIT_4_0_2023 Controls

All 90 primary conditions were repeated under IIT_4_0_2023. The two formalisms agree on whether phi_s is positive in all 90/90 conditions, and their partition_score values are identical. The table lists every positive 2023 value; all other conditions are zero.

| n | k | Rule | State | phi_s 2026 | phi_s 2023 |
|---|---|---|---|---|---|
| 5 | 3 | unanimity_veto | d0 | 0.001119 | 3.484329 |
| 5 | 3 | simple_majority_condorcet | d2 | 0.301733 | 0.301733 |
| 5 | 3 | deliberative_parity_xor | d0 | 0.370003 | 2.149562 |
| 5 | 3 | deliberative_parity_xor | d1 | 0.370003 | 2.149562 |
| 5 | 3 | deliberative_parity_xor | d2 | 0.370003 | 2.149562 |
| 6 | 3 | unanimity_veto | d0 | 0.001306 | 2.722779 |
| 6 | 3 | deliberative_parity_xor | d0 | 0.444003 | 2.042084 |
| 6 | 3 | deliberative_parity_xor | d1 | 0.444003 | 2.042084 |
| 6 | 3 | deliberative_parity_xor | d2 | 0.444003 | 2.042084 |
| 16 | 3 | unanimity_veto | d0 | 0.003481 | 1.630228 |
| 16 | 3 | deliberative_parity_xor | d0 | 1.184009 | 1.630228 |
| 16 | 3 | deliberative_parity_xor | d1 | 1.184009 | 1.630228 |
| 16 | 3 | deliberative_parity_xor | d2 | 1.184009 | 1.630228 |
| 20 | 3 | unanimity_veto | d0 | 0.004352 | 1.327831 |
| 20 | 3 | deliberative_parity_xor | d0 | 1.327831 | 1.327831 |
| 20 | 3 | deliberative_parity_xor | d1 | 1.327831 | 1.327831 |
| 20 | 3 | deliberative_parity_xor | d2 | 1.327831 | 1.327831 |
| 5 | 5 | unanimity_veto | d0 | 0.000018 | 12.227537 |
| 5 | 5 | deliberative_parity_xor | d0 | 0.062500 | 0.289375 |

The alternative oligarchy control uses weights (2, 1, 0) and threshold >= 2 at k = 3. Each unit then copies only itself, so its pivotal fractions are (1, 0, 0), averaging 1/3. At n = 5 and 6, all three states under both formalisms give phi_s = 0 with NO_STRONG_CONNECTIVITY (12/12).

## Large OR Cases and Verification

The ordinary UPPER_BOUND search for three-parent OR at n = 16 and 20 is slow because many specified cause states tie. In a preliminary run, n = 16, d = 0 took 6.26 seconds, and the n = 20, d = 0 and d = 1 runs did not finish within 25 seconds each. For these six conditions under each formalism, the study checks a specific valid partition. For every specified effect, PyPhi evaluates the effect integration over that partition and returns zero. System integration is the minimum of cause integration, effect integration, and the applicable intrinsic-information term, so a zero effect value proves that both phi_s and the minimum partition_score are zero. If this check fails, the study falls back to the ordinary search.

The certificate temporarily hooks an internal PyPhi function at the pinned commit and restores it afterward. These rows are marked evaluation_method = witness_partition_certificate, and their recorded cut is the witness cut. The same procedure matches ordinary exact searches in all 12/12 OR checks at n = 5 and 6 under both formalisms.

All 192 whole-system evaluations (90 primary, 90 formalism controls, and 12 alternative oligarchy controls) returned specified_state_certified = null, including 72/72 UPPER_BOUND evaluations. This means PyPhi compared all candidate states. The analytical and concrete relation calculations agree for all six rules on a supplementary n = 4, k = 3 system at d = 0. No warnings were recorded. The script runs in a single process with PyPhi parallelism disabled.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_voting_rules_condorcet_vs_borda_vs_parity/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_voting_rules_condorcet_vs_borda_vs_parity
```

CI verification: PASS, max_diff = 0.00e+00, 21.10 s.
