# Ring gauge

Why ring phi is the same in every present state: a derivation (a symmetry of noisy parity networks), a test on 46 fresh parity networks, and a control on 8 threshold hubs.

```
python org_frontier/studies/ring_gauge/run.py --quick   # CI subset (3 states of one ring)
python org_frontier/studies/ring_gauge/run.py --write --jobs 6   # full run (46 networks + 8 hubs), about 100 seconds
```

**Result: the derivation held; one hypothesis about the other side was refuted.** In all 30 invertible networks (rings, rings with inverting links, random invertible parity networks, with unequal noise) phi was identical across the tested present states (H1, 30/30, to 1e-9), PyPhi's specified states were exactly the predicted c* = A^-1 (x XOR b) and e* = A x XOR b in 312/312 cells (H2), and the whole list of cut values was identical across states in 20/20 networks with 3 or 4 nodes (H3). In the 16 singular networks, the states inside the image of A XOR b shared one phi in 16/16 (H4). H5 (the other states make phi differ, in at least 90% of singular networks) is refuted as written: 8/16 = 50%. All 8 misses are networks where phi is 0 in every state (post-hoc). The control passed: phi varies with the state in 8/8 threshold hubs (C1). Seven of the 30 invertible networks have phi = 0 in every state, so H1 holds there trivially; the other 23 have positive phi.

Files: [hypotheses.md](hypotheses.md) (the derivation), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
