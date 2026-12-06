# Findings: the doubled platform-and-not-A score is only in the smallest group

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`4062228b`, branch `study/nov30-topo-batch34`) before any two-platform or three-platform platform-and-not-A listeners-off system was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run one-platform system, whole φ = 2 × log2(4/3) = 0.8300749985576875 to 1e-9, all three people singleton parts, effect partitioned forward Pr = 9/16, and the five cut links P1→E1, A→P1, A→E1, E1→P1, E1→A). The run was done once. The one-platform control is a reproduction of the already-run system and was not counted as a new test.

A disclosed peek of that already-run system, written into the hypotheses before the new runs, found that the specified next state is (0, 1, 0), the cheapest cut leaves P1→A intact, and the partitioned forward Pr 9/16 is (3/4) × 1 × (3/4). The chosen cut's normalized score is the raw score divided by the five cut links.

## Hypotheses

- H1 (k = 2, m = 1 platform-and-not-A on P1, r = 3: whole φ = log2(8/7) to 1e-9, and the chosen cut has P1 as a singleton part and does not have P2, A, or E1 as a singleton part): **SUPPORTED**. Whole φ = 0.19264507794239583. Chosen parts: {P1}, {A, E1, P2}. The cut blocks only the three incoming links to P1. Effect partitioned forward Pr = 7/8. One partition at the minimum. 150 partitions, 0.308s.
- H2 (k = 3, m = 1 platform-and-not-A on P1, r = 4: whole φ = log2(16/15) to 1e-9, and the chosen cut has P1 as a singleton part and does not have P2 or P3 as a singleton part): **SUPPORTED**. Whole φ = 0.09310940439148145. Chosen parts: {P1}, {A, E1, P2, P3}. The cut blocks only the four incoming links to P1. Effect partitioned forward Pr = 15/16. One partition at the minimum. 1,061 partitions, 1.796s.

## What this does and does not show

- The doubled score and the all-singletons cut at one platform come from a five-link cut that leaves A certain (it still reads P1) and fully blocks P1 and E1, each off next with probability 3/4. That cut's normalized score beats the leftover unit only in the three-person group, where five of the six possible links can be cut.
- At two platforms and at three platforms, the leftover unit wins again, as predicted by the same link-counting argument.
- Only this one state, AND-rule platforms, and one platform-and-not-A listener. The mixed-rule leftover-unit case is a separate study.

## Reproduce

```
python org_frontier/studies/why_score_doubles_in_smallest_group/run.py --write
python org_frontier/studies/why_score_doubles_in_smallest_group/run.py --quick
```
