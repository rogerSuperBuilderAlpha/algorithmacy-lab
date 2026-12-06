# Hypotheses: why the platform-and-not-A score doubles in the smallest group

Fixed before any two-platform or three-platform platform-and-not-A listeners-off system is built or scored. Written 2026-11-30.

## Gap

`leftover_unit_platform_and_not_a` found that the leftover unit holds at four platforms, but fails at one platform: the cheapest cut isolates all three people and the raw score is 2 × log2(4/3), not log2(4/3). That study did not say why, and it did not test two or three platforms.

## Peek (disclosed)

This peek looks only at the already-run one-platform system. No two-platform or three-platform platform-and-not-A system has been scored.

In the already-run one-platform system, current state (1, 1, 0), the specified next state is (0, 1, 0): P1 turns off, A stays on, and E1 stays off. The cheapest cut (1 of 22 partitions, minimum normalized score) isolates all three people and cuts five links: P1→E1, A→P1, A→E1, E1→P1, and E1→A. It leaves P1→A intact. The effect Forward Pr is 1 and the partitioned forward Pr is 9/16, so the effect score is log2(16/9) = 2 × log2(4/3). The cause score is larger (partitioned forward Pr 3/16), so the raw whole score is the effect score. The leftover-unit cut, which only blocks the two incoming links to P1, has raw score log2(4/3) and a higher normalized score (log2(4/3) / 2) than this five-link cut (2 × log2(4/3) / 5).

## Derivation (written before any two-platform or three-platform system is scored)

P1 is the AND of its inputs. After the five-link cut, both of P1's inputs are blocked, so P1 is off next with probability 3/4. E1 is on only when P1 is on and A is off; both of E1's inputs are blocked, so E1 is off next with probability 3/4. A still reads P1, and P1 is currently on, so A stays on with probability 1. The partitioned forward Pr of (0, 1, 0) is therefore (3/4) × 1 × (3/4) = 9/16, and the raw score is log2(16/9).

PyPhi chooses the cut with the smallest normalized score, and here that normalization is the raw score divided by the number of cut links. A competing cut can beat the leftover unit only when it can cut enough links while still leaving A certain. In the three-person group there are six possible links and only P1→A must stay; five links can be cut, and 2 × log2(4/3) / 5 is smaller than log2(4/3) / 2, so the leftover unit loses.

At two platforms there are four people (P1, P2, A, E1) and twelve possible links. The leftover unit isolates only P1, blocks its three incoming links, and has raw score log2(8/7). A cut that also fully blocks E1, while leaving P2 and A certain, would have raw score log2(8/7) + log2(4/3) = log2(32/21). Keeping P2 and A certain means leaving P1→A, P1→P2, P2→A, and A→P2 intact, so at most eight links can be cut. Then log2(32/21) / 8 is still larger than log2(8/7) / 3, so the leftover unit should win. At three platforms the leftover unit's own raw score is even smaller per cut link, so it should win there too.

## Systems

(1) k = 2 platforms, m = 1 platform-and-not-A listener on P1 (no listener on P2). Nodes (P1, P2, A, E1). Each platform is the AND of A, the other platform, and its own listener if it has one. A is the AND of the two platforms. E1 is platform-and-not-A. State (1, 1, 1, 0). r = 3. Full partition scan; reported value = PyPhi's choice.

(2) k = 3 platforms, m = 1 platform-and-not-A listener on P1 (no listeners on P2 or P3). Nodes (P1, P2, P3, A, E1). Same construction. State (1, 1, 1, 1, 0). r = 4. Full partition scan; reported value = PyPhi's choice.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run one-platform system, whole φ = 2 × log2(4/3) (to 1e-9), with all three people as singleton parts, effect partitioned forward Pr = 9/16, and the five cut links named above. Stop as written if either fails. The one-platform control is a reproduction of the already-run system, not a new test.

## Predictions

- H1: system (1) has whole φ = log2(8/7) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2, A, or E1 as a singleton part.
- H2: system (2) has whole φ = log2(16/15) (to 1e-9), and the chosen cut has P1 as a singleton part and does not have P2 or P3 as a singleton part.
