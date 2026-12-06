# outgoing_cause_is_platform_count

Whether the outgoing-only backward-looking score of the Family A peel equals the number of platforms, and whether cutting both ways doubles that.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `2d9a1b88`) before any five-platform free-cut system, and before any outgoing or both-ways cut on a platform-and-not-A, NAND, or not-A partner at a size other than three, was scored. Builds on `cause_scale_with_platforms`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1–H3 were all supported. At five platforms the outgoing-only cause score is 5 and cutting both ways scores 10, for each of the three Family A rules at E1. The same pattern holds with a platform-and-not-A partner at three platforms (3 and 6), and with NAND or not-A partners at two platforms (2 and 4).

```
python org_frontier/studies/outgoing_cause_is_platform_count/run.py --write
python org_frontier/studies/outgoing_cause_is_platform_count/run.py --quick
```
