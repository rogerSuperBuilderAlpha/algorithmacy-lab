# PyPhi 2.0 Study: Information Cascades and Algorithmic Herding Collapse

This study asks how feedback and an algorithmic popularity feed affect whole-system integration during an information cascade. It compares four network architectures and then gradually shifts a peer network toward copying a single influencer. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81). Every transition adds independent noise epsilon = 0.05.

## Part 1: Cascade Architectures

- `open_loop_sequential_cascade`: unit 0 reads (0,), unit 1 reads (0, 1), and unit u >= 2 reads (u - 2, u - 1, u). No unit receives information from a later adopter.
- `closed_loop_cascade_ring`: the same chain with wrap-around. Every unit reads ((u - 2) mod n, (u - 1) mod n, u), so unit 0 reads (n - 2, n - 1, 0) and unit 1 reads (n - 1, 0, 1).
- `popularity_feed_influencers`: influencers 0 and 1 each read (0, 1). Every follower u >= 2 reads (0, 1, u). Followers send no information back to the influencers.
- `peer_critique_mobius`: every unit reads (u, (u + 1) mod n, (u + n//2) mod n).

The `deliberative_parity` mechanism returns the XOR of its parents. The `conformist_majority` mechanism returns the majority. When a two-parent unit receives a split vote, its next state is an independent fair coin, with probability 1/2. This treats the two parents symmetrically. A single parent is copied under both mechanisms.

Size n = 6 uses EXACT and record maximal complexes. Sizes n = 16 and 20 use UPPER_BOUND. Consensus (d = 0) is the all-1 state. The two dissent states (d = 1) flip either influencer 0 or late adopter n - 1 to 0. Only these three selected states are evaluated.

Cells below show whole-system phi_s (partition_score). PyPhi selects the partition with the smallest partition_score, which is phi normalized by the amount of connectivity cut. A null score means PyPhi returned a null analysis.

### Deliberative Parity under IIT_4_0_2026

| Architecture | n | Consensus | Influencer 0 flipped | Late adopter n - 1 flipped |
|---|---:|---|---|---|
| open_loop_sequential_cascade | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| closed_loop_cascade_ring | 6 | 0.4440 (0.038220) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| closed_loop_cascade_ring | 16 | 1.1840 (0.011166) | 1.1840 (0.011166) | 1.1840 (0.011166) |
| closed_loop_cascade_ring | 20 | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |
| popularity_feed_influencers | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| peer_critique_mobius | 6 | 0.4440 (0.097242) | 0.4440 (0.097242) | 0.4440 (0.097242) |
| peer_critique_mobius | 16 | 1.1840 (0.011321) | 1.1840 (0.011321) | 1.1840 (0.011321) |
| peer_critique_mobius | 20 | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |

The open-loop cascade and the popularity feed have whole-system phi_s = 0 in every tested state and size. Their graphs are not strongly connected. Closing the cascade restores integration: the deliberative closed-loop ring is positive in 7 of 9 evaluations, and the peer Mobius ring is positive in 9 of 9.

At n = 6, the closed-loop ring and the Mobius ring have the same consensus phi_s, 0.4440. Either single dissent reduces the closed-loop ring to zero, while the Mobius ring remains at 0.4440. The closed-loop transition matrix over GF(2) at n = 6 has nullity 2, and neither dissenting state is in its image. The Mobius matrix is invertible. At n = 16 and 20, both reciprocal parity rings are invertible, and both give the same phi_s in all three states: 1.1840 at n = 16 and 1.3278 at n = 20. The Mobius ring has the higher partition_score at those sizes.

| Architecture | n=6 rank / nullity | n=16 rank / nullity | n=20 rank / nullity |
|---|---|---|---|
| open_loop_sequential_cascade | 6 / 0 | 16 / 0 | 20 / 0 |
| closed_loop_cascade_ring | 4 / 2 | 16 / 0 | 20 / 0 |
| popularity_feed_influencers | 5 / 1 | 15 / 1 | 19 / 1 |
| peer_critique_mobius | 6 / 0 | 16 / 0 | 20 / 0 |

Image membership alone does not imply whole-system integration. The open-loop parity cascade is invertible, yet its whole-system phi_s is zero because information flows in only one direction.

### Conformist Majority under IIT_4_0_2026

| Architecture | n | Consensus | Influencer 0 flipped | Late adopter n - 1 flipped |
|---|---:|---|---|---|
| open_loop_sequential_cascade | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| closed_loop_cascade_ring | 6 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| closed_loop_cascade_ring | 16 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| closed_loop_cascade_ring | 20 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| popularity_feed_influencers | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| peer_critique_mobius | 6 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| peer_critique_mobius | 16 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| peer_critique_mobius | 20 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

Conformist majority gives whole-system phi_s = 0 in all 36/36 evaluations.

### Maximal Complexes at n = 6

Each cell lists the maximal complex and its phi. The study takes the first result of `complexes()`, which is the value returned by `maximal_complex()`. The JSON also lists all complexes.

Deliberative parity:

| Architecture | Consensus | Influencer 0 flipped | Late adopter 5 flipped |
|---|---|---|---|
| open_loop_sequential_cascade | [5], 0.0740 | [5], 0.0740 | [5], 0.0740 |
| closed_loop_cascade_ring | [0, 1, 2, 3, 4, 5], 0.4440 | [], 0.0000 | [], 0.0000 |
| popularity_feed_influencers | [0, 1], 0.1480 | [], 0.0000 | [0, 1], 0.1480 |
| peer_critique_mobius | [0, 1, 2, 3, 4, 5], 0.4440 | [0, 1, 2, 3, 4, 5], 0.4440 | [0, 1, 2, 3, 4, 5], 0.4440 |

Conformist majority:

| Architecture | Consensus | Influencer 0 flipped | Late adopter 5 flipped |
|---|---|---|---|
| open_loop_sequential_cascade | [1], 0.0740 | [1], 0.2757 | [1], 0.0740 |
| closed_loop_cascade_ring | [], 0.0000 | [2], 0.0740 | [1], 0.0740 |
| popularity_feed_influencers | [0, 1], 0.1480 | [0], 0.3227 | [0, 1], 0.1480 |
| peer_critique_mobius | [], 0.0000 | [5], 0.0740 | [4], 0.0740 |

Under deliberative parity, the open-loop cascade consists only of six singleton complexes. In the popularity feed, influencers [0, 1] form a dyad (0.1480) at consensus and when the late adopter dissents; the followers remain isolated singletons. When influencer 0 dissents, the popularity feed has no complex at all. The peer Mobius ring unifies all six units in every state.

## Part 2: Continuous Transition to Influencer-Feed Herding

For every follower u >= 1,

`P_alpha(next_u = 1) = (1 - alpha) * P_deliberative_parity(u) + alpha * P_copy_unit_0(u)`.

Both component probabilities include epsilon = 0.05 noise. In the primary sweep, unit 0 always retains deliberative parity. Alpha runs from 0 to 1 in steps of 0.1. Each follower declares the fixed parent set (u, (u + 1) mod n, (u + n//2) mod n, 0), with duplicates removed, so fan-in is at most 4. Probabilities are computed with exact fractions before conversion to floating point.

PyPhi removes effective connections when the output does not depend on them. Thus the primary n = 6 graph has 18 effective edges at alpha = 0, 21 for 0 < alpha < 1, and 8 at alpha = 1. At n = 16 the corresponding counts are 48, 61, and 18, including self-loops.

### Whole-System phi_s under IIT_4_0_2026

| alpha | n=6 consensus | n=6 influencer | n=6 late adopter | n=16 consensus | n=16 influencer | n=16 late adopter |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.4440 | 0.4440 | 0.4440 | 1.1840 | 1.1840 | 1.1840 |
| 0.1 | 0.4440 | 0.6791 | 0.8748 | 0.2710 | 0.1178 | 0.1062 |
| 0.2 | 0.4440 | 0.8439 | 0.6339 | 0.0822 | 0.0000 | 0.0000 |
| 0.3 | 0.4440 | 0.1687 | 0.2504 | 0.0253 | 0.0000 | 0.0000 |
| 0.4 | 0.2844 | 0.0165 | 0.0000 | 0.0079 | 0.0000 | 0.0000 |
| 0.5 | 0.1731 | 0.0000 | 0.0000 | 0.0025 | 0.0000 | 0.0000 |
| 0.6 | 0.1015 | 0.0000 | 0.0000 | 0.0008 | 0.0000 | 0.0000 |
| 0.7 | 0.0562 | 0.0000 | 0.0000 | 0.0003 | 0.0000 | 0.0000 |
| 0.8 | 0.0280 | 0.0000 | 0.0000 | 0.0001 | 0.0000 | 0.0000 |
| 0.9 | 0.0106 | 0.0000 | 0.0000 | 1.68e-05 | 0.0000 | 0.0000 |
| 1.0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

### Partition Scores under IIT_4_0_2026

| alpha | n=6 consensus | n=6 influencer | n=6 late adopter | n=16 consensus | n=16 influencer | n=16 late adopter |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.097242 | 0.097242 | 0.097242 | 0.011321 | 0.011321 | 0.011321 |
| 0.1 | 0.082619 | 0.064590 | 0.059864 | 0.004234 | 0.001963 | 0.001770 |
| 0.2 | 0.066440 | 0.040185 | 0.030188 | 0.001285 | 0.000000 | 0.000000 |
| 0.3 | 0.049426 | 0.018750 | 0.011922 | 0.000395 | 0.000000 | 0.000000 |
| 0.4 | 0.031604 | 0.001828 | 0.000000 | 0.000124 | 0.000000 | 0.000000 |
| 0.5 | 0.019233 | 0.000000 | 0.000000 | 3.96e-05 | 0.000000 | 0.000000 |
| 0.6 | 0.011273 | 0.000000 | 0.000000 | 1.27e-05 | 0.000000 | 0.000000 |
| 0.7 | 0.006248 | 0.000000 | 0.000000 | 3.97e-06 | 0.000000 | 0.000000 |
| 0.8 | 0.003113 | 0.000000 | 0.000000 | 1.16e-06 | 0.000000 | 0.000000 |
| 0.9 | 0.001177 | 0.000000 | 0.000000 | 2.63e-07 | 0.000000 | 0.000000 |
| 1.0 | null | null | null | null | null | null |

### Collapse Thresholds

The half-loss threshold is the first alpha at which phi_s falls below half of its own alpha = 0 value. The zero threshold uses phi_s <= 1e-9. Each bracket starts with the first crossing on the 0.1 grid and is refined by seven bisection steps, to a width of 0.00078125. Bisection assumes one crossing inside that grid interval. These are numerical brackets, not closed-form critical values.

| n | State | More than 50% loss: bracket | First grid alpha above 50% loss | Zero: bracket |
|---:|---|---|---:|---|
| 6 | consensus | (0.45000, 0.45078] | 0.5 | (0.99922, 1.00000] |
| 6 | influencer dissent | (0.27500, 0.27578] | 0.3 | (0.41563, 0.41641] |
| 6 | late-adopter dissent | (0.31016, 0.31094] | 0.4 | (0.31250, 0.31328] |
| 16 | consensus | (0.05469, 0.05547] | 0.1 | (0.99922, 1.00000] |
| 16 | influencer dissent | (0.06250, 0.06328] | 0.1 | (0.16094, 0.16172] |
| 16 | late-adopter dissent | (0.06875, 0.06953] | 0.1 | (0.13125, 0.13203] |

At n = 6 and consensus, phi_s stays at 0.4440 through alpha = 0.3, while the partition_score declines throughout this plateau and the corresponding 2023 phi_s decreases. Consensus phi_s loses more than half its value near alpha = 0.4507. Under dissent, small amounts of herding initially increase phi_s: influencer dissent peaks on the grid at 0.8439 (alpha = 0.2), and late-adopter dissent peaks at 0.8748 (alpha = 0.1). Both then collapse, losing half their baseline values near alpha = 0.2750 and 0.3109 and reaching zero near 0.4160 and 0.3125.

At n = 16, the consensus half-loss threshold is already near alpha = 0.0548. With alpha = 0.1, phi_s falls from 1.1840 to 0.2710 at consensus, 0.1178 under influencer dissent, and 0.1062 under late-adopter dissent. Dissent reaches zero near alpha = 0.1616 for the influencer and 0.1315 for the late adopter. Consensus integration decays gradually and is still positive at alpha = 0.9, reaching zero at alpha = 1 in the recorded data.

### Maximal Complexes during the Transition at n = 6

| alpha | Consensus | Influencer 0 flipped | Late adopter 5 flipped |
|---:|---|---|---|
| 0.0 | [0, 1, 2, 3, 4, 5], 0.4440 | [0, 1, 2, 3, 4, 5], 0.4440 | [0, 1, 2, 3, 4, 5], 0.4440 |
| 0.1 | [0, 1, 2, 3, 4, 5], 0.4440 | [0, 1, 2, 3, 4, 5], 0.6791 | [0, 1, 2, 3, 4, 5], 0.8748 |
| 0.2 | [0, 1, 2, 3, 4, 5], 0.4440 | [0, 1, 2, 3, 4, 5], 0.8439 | [0, 1, 2, 3, 4, 5], 0.6339 |
| 0.3 | [0, 1, 2, 3, 4, 5], 0.4440 | [1, 2, 3, 4, 5], 0.2417 | [0, 1, 2, 3, 4, 5], 0.2504 |
| 0.5 | [0, 1, 3, 4], 0.2960 | [1, 2, 3, 4, 5], 0.0915 | [0, 1, 3], 0.2220 |
| 1.0 | [0, 1, 3], 0.2220 | [0, 1, 3], 0.2220 | [0, 1, 3], 0.2220 |

### Control: Influencer Moves toward Copying Itself

In this supplementary control, unit 0 uses the same alpha to interpolate from deliberative parity to copying itself. It runs under IIT_4_0_2026 on the full grid at n = 6 and at four values of alpha at n = 16. Both variants start from the same peer system at alpha = 0.

| alpha | n=6 consensus | n=6 influencer | n=6 late adopter | n=16 consensus | n=16 influencer | n=16 late adopter |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 0.4440 | 0.4440 | 0.4440 | 1.1840 | 1.1840 | 1.1840 |
| 0.1 | 0.4440 | 0.7088 | 0.8748 | 0.2491 | 0.1178 | 0.0917 |
| 0.2 | 0.4440 | 0.7566 | 0.5000 | not run | not run | not run |
| 0.3 | 0.4440 | 0.1687 | 0.0000 | not run | not run | not run |
| 0.4 | 0.4202 | 0.0165 | 0.0000 | not run | not run | not run |
| 0.5 | 0.2393 | 0.0000 | 0.0000 | 0.0017 | 0.0000 | 0.0000 |
| 0.6 | 0.1319 | 0.0000 | 0.0000 | not run | not run | not run |
| 0.7 | 0.0690 | 0.0000 | 0.0000 | not run | not run | not run |
| 0.8 | 0.0326 | 0.0000 | 0.0000 | not run | not run | not run |
| 0.9 | 0.0117 | 0.0000 | 0.0000 | not run | not run | not run |
| 1.0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

At n = 6 consensus, making the influencer progressively independent delays the half-loss point to between alpha = 0.5 and 0.6. Under late-adopter dissent at the same size, the system is already zero at alpha = 0.3.

## Comparison with IIT_4_0_2023

Because epsilon = 0.05 < 0.1, every Part 1 condition and every primary Part 2 grid point was also evaluated under IIT_4_0_2023. The two formalisms agree on whether whole-system phi_s is positive in all 138 matched pairs. Their numerical values differ in several conditions. Under 2023 at n = 6 consensus, the peer Mobius ring (2.0421) exceeds the closed-loop ring (0.9173), whereas 2026 gives both 0.4440.

### Deliberative Parity under IIT_4_0_2023

| Architecture | n | Consensus | Influencer 0 flipped | Late adopter n - 1 flipped |
|---|---:|---|---|---|
| open_loop_sequential_cascade | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| closed_loop_cascade_ring | 6 | 0.9173 (0.038220) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| closed_loop_cascade_ring | 16 | 1.6302 (0.011166) | 1.6302 (0.011166) | 1.6302 (0.011166) |
| closed_loop_cascade_ring | 20 | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |
| popularity_feed_influencers | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| peer_critique_mobius | 6 | 2.0421 (0.097242) | 2.0421 (0.097242) | 2.0421 (0.097242) |
| peer_critique_mobius | 16 | 1.6302 (0.011321) | 1.6302 (0.011321) | 1.6302 (0.011321) |
| peer_critique_mobius | 20 | 1.3278 (0.005824) | 1.3278 (0.005824) | 1.3278 (0.005824) |

### Conformist Majority under IIT_4_0_2023

| Architecture | n | Consensus | Influencer 0 flipped | Late adopter n - 1 flipped |
|---|---:|---|---|---|
| open_loop_sequential_cascade | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| open_loop_sequential_cascade | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| closed_loop_cascade_ring | 6 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| closed_loop_cascade_ring | 16 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| closed_loop_cascade_ring | 20 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| popularity_feed_influencers | 6 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 16 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| popularity_feed_influencers | 20 | 0.0000 (null) | 0.0000 (null) | 0.0000 (null) |
| peer_critique_mobius | 6 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| peer_critique_mobius | 16 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |
| peer_critique_mobius | 20 | 0.0000 (0.000000) | 0.0000 (0.000000) | 0.0000 (0.000000) |

### Primary Mixture under IIT_4_0_2023

| alpha | n=6 consensus | n=6 influencer | n=6 late adopter | n=16 consensus | n=16 influencer | n=16 late adopter |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0 | 2.0421 | 2.0421 | 2.0421 | 1.6302 | 1.6302 | 1.6302 |
| 0.1 | 1.7350 | 1.3564 | 1.2571 | 0.2710 | 0.1178 | 0.1062 |
| 0.2 | 1.3952 | 0.8439 | 0.6339 | 0.0822 | 0.0000 | 0.0000 |
| 0.3 | 1.0379 | 0.1687 | 0.2504 | 0.0253 | 0.0000 | 0.0000 |
| 0.4 | 0.2844 | 0.0165 | 0.0000 | 0.0079 | 0.0000 | 0.0000 |
| 0.5 | 0.1731 | 0.0000 | 0.0000 | 0.0025 | 0.0000 | 0.0000 |
| 0.6 | 0.1015 | 0.0000 | 0.0000 | 0.0008 | 0.0000 | 0.0000 |
| 0.7 | 0.0562 | 0.0000 | 0.0000 | 0.0003 | 0.0000 | 0.0000 |
| 0.8 | 0.0280 | 0.0000 | 0.0000 | 0.0001 | 0.0000 | 0.0000 |
| 0.9 | 0.0106 | 0.0000 | 0.0000 | 1.68e-05 | 0.0000 | 0.0000 |
| 1.0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

## Verification and Limitations

- 321 grid evaluations were recorded: 72 Part 1 evaluations under each formalism, 66 primary mixture evaluations under each formalism, and 45 control evaluations. All completed without unresolved ties. Of these, 174/174 UPPER_BOUND evaluations were certified or exhaustive. PyPhi returned `specified_state_certified = null`, meaning that it compared all candidate specified states.
- At alpha = 0, the mixture matches the peer Mobius architecture in 18/18 comparisons.
- Perturbing alpha by +/- 1e-12 at 18 primary points (36 perturbed evaluations) left every recorded phi_s unchanged.
- At n = 6, EXACT and UPPER_BOUND give identical phi_s and partition_score for all 33 primary mixture conditions.
- ANALYTICAL and CONCRETE relation calculations agree on five supplementary n = 4 systems at consensus. No large-system big_phi or relation counts are reported.
- No warnings were recorded. The script runs in a single process with PyPhi parallelism disabled.
- The experiment evaluates one synchronous transition from selected states. It does not simulate a sequence of private signals arriving over time, so it represents the network structure of cascades and herding.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_information_cascade_and_herding_collapse/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_information_cascade_and_herding_collapse
```

CI verification: PASS, max_diff = 0.00e+00, 43.20 s.
