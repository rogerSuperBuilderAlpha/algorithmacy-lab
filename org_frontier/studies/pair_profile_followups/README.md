# pair_profile_followups

Two follow-ups to [pair_profile_reduction](../pair_profile_reduction/README.md) (PR #1430): does the either-or gap survive when the left-out person is a coin flip, and when every node is noisy? With a random third person, XOR/XNOR pairs still score **0** against the triad's **0.5** (16/16 cells), and the AND/OR-like ties split downward (pairs **1.0**, triad **2.0**, 8/8). With 10% noise, the XOR/XNOR triad is above its pairs in only 32 of 64 cells (Φ **+0.376945** in four states of each network, **-0.331635** in the other four; pairs 0), while the AND/OR-like ties split upward (**1.155438** against **0.655332**, 8/8). Also corrects #1430's reachable-cell count.

- `hypotheses.md`: pre-registered (commit d9466da7)
- `study.py`: `python org_frontier/studies/pair_profile_followups/study.py --part R` (also `--part N --e 0.10`, `--part N --e 0.05 --sweep`, `--part N --e 0.20 --sweep`)
- `score.py`: `python org_frontier/studies/pair_profile_followups/score.py`
- `FINDINGS.md`, `BACKLOG.md`, `results/`
