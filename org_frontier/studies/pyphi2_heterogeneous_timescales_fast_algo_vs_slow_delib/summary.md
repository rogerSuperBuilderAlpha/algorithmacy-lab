# Fast algorithmic feedback and slow human deliberation

An online committee may receive a new algorithmic recommendation every few seconds, while its members need hours to reconsider their positions. This study asks whether such a difference in speed can split a deliberating group. It changes the update rates of units that otherwise follow the same deliberative rules and measures whether the units remain integrated.

## How the model represents time

Each binary unit holds 0 or 1. In the deliberative network, unit u reads itself, unit (u + 1) mod n, and unit (u + n/2) mod n. Its rule returns the parity of these three bits: 1 when an odd number of them are 1, and 0 otherwise. Every unit can influence every other unit through some chain of these connections. The campaign calls this directed network a Möbius ring.

The update rate r is the probability that a unit applies its rule during one time step. When it applies the rule, the output flips with noise probability eps = 0.05. With probability 1 - r, the unit keeps its previous state, so noise applies only when the unit updates. Given the current state, the units make their transitions independently. A unit with r = 0.10 updates once every ten steps on average.

The fast baseline sets every rate to 1. The slow baselines set every rate to 0.25 or 0.50. In the main mixed regime, two algorithmic units, 0 and n/2, update at rate 1, and the remaining units update at 0.10, 0.25, 0.50, or 0.75. These two algorithmic units read each other directly. The half-and-half regime makes half of the units fast, either the even-numbered units (alternating) or the first half (block), with slow rates 0.10, 0.25, or 0.50. The recorded name of this regime contains the word bipartite, although the Möbius graph also has connections within each speed group.

The coercive control has one fast controller, unit 0, which retains its own state unless noise flips it. Every other unit copies the controller at rate 0.25, retaining its previous state on steps when it skips an update. None of these units sends information back to the controller. This control changes both wiring and logic, so comparing it with the deliberative networks does not isolate the effect of speed.

## What is measured

Integrated information theory (IIT 4.0) measures how much a system's current state constrains its own past and future, comparing the intact system with versions in which connections are cut. Each table cell first gives phi_s, the integrated information of the whole system. The second value is partition_score, the normalized score of the selected partition; null means PyPhi returned no partition. The third value lists the units in the strongest complex, a complex being a set of units that IIT identifies as an integrated entity. The time ratio divides the fast rate by the slow rate.

Six units are evaluated with exact partition search (EXACT), and the complex search considers every subset. Sixteen units use the upper-bound partition search (UPPER_BOUND). At sixteen units, the complex search considers only the whole system, the fast group, the slow group, and each single unit; uniform regimes use the two contiguous halves as groups. An untested subset could contain a stronger complex at sixteen units.

Both IIT_4_0_2026 and IIT_4_0_2023 evaluate every condition. The 2026 version adds an intrinsic-information limit to system integration. The installed PyPhi commit 404a74b810f2932712740ac0c82c6d6b4fb93b7a (PR #187) has no separate IIT_4_0_2022 formalism. Its available versions are IIT 3.0, IIT 4.0 (2023), and IIT 4.0 (2026), so this study reports the two available IIT 4.0 versions.

Consensus (d = 0) means every unit is 0. One dissent state sets only unit 0 to 1, and the other sets only unit n - 1 to 1. Unit 0 is fast and unit n - 1 is slow in every mixed regime; uniform regimes use the same positions. The results cover these three states, out of 64 possible states with six units and 65,536 with sixteen.

## Results

### n = 6, IIT 4.0 (2026), exact partitions, all subsets

Each entry is phi_s / partition_score / [complex units].

| Regime | Slow rate | Time ratio | Consensus | Fast-unit dissent | Slow-unit dissent |
| --- | --- | --- | --- | --- | --- |
| Uniform fast | 1.00 | 1 | 0.4440 / 0.09724 / [all 6] | 0.4440 / 0.09724 / [all 6] | 0.4440 / 0.09724 / [all 6] |
| Uniform slow | 0.25 | 1 | 0.1089 / 0.02034 / [all 6] | 0.0000 / 0.00000 / [5] | 0.0000 / 0.00000 / [4] |
| Uniform slow | 0.50 | 1 | 0.2192 / 0.03259 / [all 6] | 0.0000 / 0.00000 / [1,4] | 0.0000 / 0.00000 / [0,3] |
| Two fast algorithms | 0.10 | 10 | 0.1307 / 0.00545 / [0,3] | 0.0000 / 0.00000 / [5] | 0.0000 / 0.00000 / [0,3] |
| Two fast algorithms | 0.25 | 4 | 0.2206 / 0.01367 / [all 6] | 0.0000 / 0.00000 / [5] | 0.0000 / 0.00000 / [4] |
| Two fast algorithms | 0.50 | 2 | 0.2941 / 0.02859 / [all 6] | 0.0000 / 0.00000 / [0] | 0.0000 / 0.00000 / [0,3] |
| Two fast algorithms | 0.75 | 1.33 | 0.3686 / 0.05143 / [all 6] | 0.8025 / 0.05256 / [all 6] | 0.9218 / 0.04390 / [all 6] |
| Half fast, alternating | 0.10 | 10 | 0.1414 / 0.00673 / [all 6] | 0.0000 / 0.00000 / [3] | 0.0000 / 0.00000 / [4] |
| Half fast, alternating | 0.25 | 4 | 0.2764 / 0.01460 / [all 6] | 0.0000 / 0.00000 / [3] | 0.0000 / 0.00000 / [1,4] |
| Half fast, alternating | 0.50 | 2 | 0.3316 / 0.02778 / [all 6] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [4] |
| Half fast, block | 0.10 | 10 | 0.1568 / 0.01046 / [all 6] | 0.0000 / 0.00000 / [3] | 0.0000 / 0.00000 / [2] |
| Half fast, block | 0.25 | 4 | 0.2764 / 0.02391 / [all 6] | 0.0000 / 0.00000 / [3] | 0.0000 / 0.00000 / [4] |
| Half fast, block | 0.50 | 2 | 0.3316 / 0.04409 / [all 6] | 0.0000 / 0.00000 / [1] | 0.0000 / 0.00000 / [0,1,2,5] |
| One-way coercion | 0.25 | 4 | 0.0000 / null / [0] | 0.0000 / null / [5] | 0.0000 / null / [0] |

### n = 6, IIT 4.0 (2023), exact partitions, all subsets

Each entry is phi_s / partition_score / [complex units].

| Regime | Slow rate | Time ratio | Consensus | Fast-unit dissent | Slow-unit dissent |
| --- | --- | --- | --- | --- | --- |
| Uniform fast | 1.00 | 1 | 2.0421 / 0.09724 / [all 6] | 2.0421 / 0.09724 / [all 6] | 2.0421 / 0.09724 / [all 6] |
| Uniform slow | 0.25 | 1 | 0.4271 / 0.02034 / [5] | 0.0000 / 0.00000 / [1] | 0.0000 / 0.00000 / [0] |
| Uniform slow | 0.50 | 1 | 0.6844 / 0.03259 / [all 6] | 0.0000 / 0.00000 / [1] | 0.0000 / 0.00000 / [0] |
| Two fast algorithms | 0.10 | 10 | 0.1307 / 0.00545 / [4] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [1] |
| Two fast algorithms | 0.25 | 4 | 0.3281 / 0.01367 / [4] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [1] |
| Two fast algorithms | 0.50 | 2 | 0.6861 / 0.02859 / [0,3] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [1] |
| Two fast algorithms | 0.75 | 1.33 | 1.0801 / 0.05143 / [all 6] | 1.1038 / 0.05256 / [all 6] | 0.9218 / 0.04390 / [all 6] |
| Half fast, alternating | 0.10 | 10 | 0.1414 / 0.00673 / [5] | 0.0000 / 0.00000 / [1] | 0.0000 / 0.00000 / [1] |
| Half fast, alternating | 0.25 | 4 | 0.3065 / 0.01460 / [5] | 0.0000 / 0.00000 / [1] | 0.0000 / 0.00000 / [1] |
| Half fast, alternating | 0.50 | 2 | 0.5834 / 0.02778 / [5] | 0.0000 / 0.00000 / [1] | 0.0000 / 0.00000 / [1] |
| Half fast, block | 0.10 | 10 | 0.1568 / 0.01046 / [3] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [5] |
| Half fast, block | 0.25 | 4 | 0.3587 / 0.02391 / [3] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [5] |
| Half fast, block | 0.50 | 2 | 0.6613 / 0.04409 / [3] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [5] |
| One-way coercion | 0.25 | 4 | 0.0000 / null / [0] | 0.0000 / null / [0] | 0.0000 / null / [0] |

### n = 16, IIT 4.0 (2026), upper-bound partitions, restricted complex candidates

Each entry is phi_s / partition_score / [complex units].

| Regime | Slow rate | Time ratio | Consensus | Fast-unit dissent | Slow-unit dissent |
| --- | --- | --- | --- | --- | --- |
| Uniform fast | 1.00 | 1 | 1.1840 / 0.01132 / [all 16] | 1.1840 / 0.01132 / [all 16] | 1.1840 / 0.01132 / [all 16] |
| Uniform slow | 0.25 | 1 | 0.2904 / 0.00277 / [all 16] | 0.0000 / 0.00000 / [15] | 0.0000 / 0.00000 / [14] |
| Uniform slow | 0.50 | 1 | 0.3713 / 0.00258 / [all 16] | 0.0000 / 0.00000 / [8] | 0.0000 / 0.00000 / [7] |
| Two fast algorithms | 0.10 | 10 | 0.1189 / 0.00084 / [0,8] | 0.0000 / 0.00000 / [15] | 0.0000 / 0.00000 / [0,8] |
| Two fast algorithms | 0.25 | 4 | 0.2273 / 0.00158 / [all 16] | 0.0000 / 0.00000 / [15] | 0.0000 / 0.00000 / [14] |
| Two fast algorithms | 0.50 | 2 | 0.2838 / 0.00206 / [all 16] | 0.0000 / 0.00000 / [8] | 0.0000 / 0.00000 / [0,8] |
| Two fast algorithms | 0.75 | 1.33 | 0.4091 / 0.00284 / [all 16] | 0.3379 / 0.00235 / [all 16] | 0.2693 / 0.00187 / [all 16] |
| Half fast, alternating | 0.10 | 10 | 0.0222 / 0.00017 / [0] | 0.0000 / 0.00000 / [2] | 0.0000 / 0.00000 / [7] |
| Half fast, alternating | 0.25 | 4 | 0.0825 / 0.00057 / [all 16] | 0.0000 / 0.00000 / [15] | 0.0000 / 0.00000 / [7] |
| Half fast, alternating | 0.50 | 2 | 0.2554 / 0.00180 / [all 16] | 0.0000 / 0.00000 / [0] | 0.0000 / 0.00000 / [0] |
| Half fast, block | 0.10 | 10 | 0.0657 / 0.00104 / [0] | 0.0000 / 0.00000 / [8] | 0.0000 / 0.00000 / [0] |
| Half fast, block | 0.25 | 4 | 0.1267 / 0.00201 / [all 16] | 0.0000 / 0.00000 / [8] | 0.0000 / 0.00000 / [14] |
| Half fast, block | 0.50 | 2 | 0.1944 / 0.00309 / [all 16] | 0.0000 / 0.00000 / [0] | 0.0000 / 0.00000 / [0] |
| One-way coercion | 0.25 | 4 | 0.0000 / null / [0] | 0.0000 / null / [1] | 0.0000 / null / [0] |

### n = 16, IIT 4.0 (2023), upper-bound partitions, restricted complex candidates

Each entry is phi_s / partition_score / [complex units].

| Regime | Slow rate | Time ratio | Consensus | Fast-unit dissent | Slow-unit dissent |
| --- | --- | --- | --- | --- | --- |
| Uniform fast | 1.00 | 1 | 1.6302 / 0.01132 / [all 16] | 1.6302 / 0.01132 / [all 16] | 1.6302 / 0.01132 / [all 16] |
| Uniform slow | 0.25 | 1 | 0.3987 / 0.00277 / [0] | 0.0000 / 0.00000 / [5] | 0.0000 / 0.00000 / [4] |
| Uniform slow | 0.50 | 1 | 0.3713 / 0.00258 / [0] | 0.0000 / 0.00000 / [5] | 0.0000 / 0.00000 / [4] |
| Two fast algorithms | 0.10 | 10 | 0.1189 / 0.00084 / [1] | 0.0000 / 0.00000 / [4] | 0.0000 / 0.00000 / [1] |
| Two fast algorithms | 0.25 | 4 | 0.2273 / 0.00158 / [1] | 0.0000 / 0.00000 / [12] | 0.0000 / 0.00000 / [2] |
| Two fast algorithms | 0.50 | 2 | 0.2838 / 0.00206 / [2] | 0.0000 / 0.00000 / [12] | 0.0000 / 0.00000 / [2] |
| Two fast algorithms | 0.75 | 1.33 | 0.4091 / 0.00284 / [0,8] | 0.3379 / 0.00235 / [12] | 0.2693 / 0.00187 / [2] |
| Half fast, alternating | 0.10 | 10 | 0.0222 / 0.00017 / [1] | 0.0000 / 0.00000 / [5] | 0.0000 / 0.00000 / [3] |
| Half fast, alternating | 0.25 | 4 | 0.0825 / 0.00057 / [1] | 0.0000 / 0.00000 / [3] | 0.0000 / 0.00000 / [3] |
| Half fast, alternating | 0.50 | 2 | 0.2554 / 0.00180 / [1] | 0.0000 / 0.00000 / [3] | 0.0000 / 0.00000 / [3] |
| Half fast, block | 0.10 | 10 | 0.0657 / 0.00104 / [14] | 0.0000 / 0.00000 / [14] | 0.0000 / 0.00000 / [15] |
| Half fast, block | 0.25 | 4 | 0.1267 / 0.00201 / [14] | 0.0000 / 0.00000 / [14] | 0.0000 / 0.00000 / [12] |
| Half fast, block | 0.50 | 2 | 0.1944 / 0.00309 / [14] | 0.0000 / 0.00000 / [14] | 0.0000 / 0.00000 / [12] |
| One-way coercion | 0.25 | 4 | 0.0000 / null / [0] | 0.0000 / null / [0] | 0.0000 / null / [0] |

## Where the fast algorithms separate from slow units

With six units in consensus under the 2026 version, the uniform fast network has phi_s = 0.4440. Slowing every unit to 0.25 reduces this to 0.1089 while retaining all six units in one complex. Keeping two units fast and setting the other four to 0.25 gives phi_s = 0.2206, again with all six units. Slowing those four units further to 0.10, a tenfold difference in speed, gives whole-system phi_s = 0.1307. The strongest complex then consists only of the two fast units [0, 3], with phi_s = 0.1480, and the four slower units remain in smaller separate complexes.

The same tenfold mismatch separates the fast pair at sixteen units. Under the 2026 version at consensus, units [0, 8] form the strongest candidate complex (0.1480), while the whole system has phi_s = 0.1189. At slow rate 0.25, all sixteen units form the strongest candidate complex, with phi_s = 0.2273. For comparison, sixteen-unit consensus gives 1.1840 when every unit is fast and 0.2904 when every unit has rate 0.25.

At sixteen-unit consensus, both half-and-half layouts also lose unity under the 2026 version when the slow rate is 0.10. In those two cases the strongest candidate is a single fast unit. At six-unit consensus, both half-and-half layouts retain all six units even at slow rate 0.10.

## Dissent breaks integration at lower speed differences

Under the 2026 version, 9 of 10 mixed deliberative conditions at six units and 7 of 10 at sixteen units include everyone at consensus. With one dissenting unit, the counts fall to 2 of 20 and 2 of 20. The only mixed condition that preserves unity during dissent has two fast units and slow rate 0.75, and it preserves unity for both dissent locations. Its six-unit values are 0.8025 for fast-unit dissent and 0.9218 for slow-unit dissent. Its sixteen-unit values are 0.3379 and 0.2693, respectively.

The two six-unit dissent values at slow rate 0.75 exceed the fast baseline value of 0.4440. The 2023 version gives 1.1038 and 0.9218 for those same cases, below its fast baseline of 2.0421. The increase therefore occurs only under the 2026 measure. This study did not compute causal-structure measures.

Uniform slow networks also lose whole-system integration under dissent, at both sizes and under both versions. Fragmentation during dissent is consequently not unique to unequal speeds. When a mixed network fragments, the strongest fragment is sometimes a slow unit. At six units under the 2026 version, with two fast units, slow rate 0.10, and dissent by unit 0, slow unit 5 is the strongest complex.

## Dependence on the IIT version

The 2023 and 2026 versions agree on whether whole-system phi_s is positive in 84 of 84 paired evaluations, but they often select different complexes. Under the 2023 version, the mixed deliberative networks include everyone in 3 of 30 evaluations at six units and 0 of 30 at sixteen units. All three unified six-unit cases under 2023 have two fast units and slow rate 0.75.

Most fragmented 2023 cases have a slow unit as their strongest complex. For example, six-unit consensus with two fast units and slow rate 0.10 selects units [4] under 2023 and units [0, 3] under 2026. A slow unit retains its previous state often, which may explain why individual slow units compete successfully under 2023; the study does not isolate that mechanism. Units outside the strongest complex can still belong to smaller complexes, and the JSON records all coexisting complexes found within each search.

## Coercive control

The one-way controller gives whole-system phi_s = 0 in 12 of 12 evaluations across both sizes, all three states, and both versions. In 12 of 12 evaluations the strongest complex is a single unit.

## Limits and verification

These results concern a single transition of a binary parity network with one noise level. In the deliberative networks, the units designated as algorithms and humans differ only in their update rates. The model therefore tests unequal update rates and provides no direct evidence about actual people or software. Because several fragments can have similar or equal values, the distinction between a unified system and a fragmented one is more informative than the identity of an individual singleton.

Every local transition distribution was constructed with exact fractions. The script checked 2372 local distributions and 57344 joint transitions covering all six-unit states. The largest floating-point normalization errors were 0.00e+00 for local distributions and 4.44e-16 for joint distributions. Of 168 evaluations, 0 had an unresolved whole-system or complex calculation.

Run from the repository root:

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_heterogeneous_timescales_fast_algo_vs_slow_delib/run.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_heterogeneous_timescales_fast_algo_vs_slow_delib
```

The default run writes results/summary.json and an identical results.json, together with this report in summary.md and README.md. CI invokes study.py with a separate output path and leaves the stored results unchanged.
