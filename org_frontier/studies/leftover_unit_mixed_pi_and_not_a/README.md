# leftover_unit_mixed_pi_and_not_a

Whether the listeners-off leftover unit still holds when two listeners use different Family B rules and one of them is platform-and-not-A.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `89c4cba2`) before any such mixed leftover-unit system was scored. Builds on `leftover_unit_platform_and_not_a`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1–H4 were all supported. With two platforms, one platform-and-not-A listener and one XOR listener, the score is 2 × log2(8/7) and the cheapest cut isolates both listened platforms. With three platforms, the same cut pattern holds and the score is 2 × log2(16/15), whether the second listener is XOR, NAND, or not-A.

```
python org_frontier/studies/leftover_unit_mixed_pi_and_not_a/run.py --write
python org_frontier/studies/leftover_unit_mixed_pi_and_not_a/run.py --quick
```
