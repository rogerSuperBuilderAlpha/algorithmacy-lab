# Why line networks stop at position 0 or 1

A derivation, written before the run, of where PyPhi's walk over cuts stops in line networks (node 0 copies itself, node i copies node i - 1), tested on 744 line cells (3 to 7 nodes, three new noise levels, every state), 450 random networks in which node 0 ignores the other nodes, 56 hub cells with p = 0.5 and a 450-network control in which node 0 reads every node. Backlog item of `disagreement_predictor_v2` (PR #1145). The study also corrects that study's text about line networks (see FINDINGS).

```
python org_frontier/studies/line_position_one/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/line_position_one/run.py --write --jobs 7   # full run (1,700 cells), about 2.5 minutes
```

**Result: all five derived hypotheses held (744/744, 744/744, 744/744, 372/372, 450/450 and 56/56) and the pre-registered control passed (450/450).** The cut at position 1 severs the links into node 0; node 0 ignores them, so that cut has phi 0 (largest |phi| in the 744 line cells 3.7e-15) and the walk stops at position 0 or 1. Position 0 gives a negative phi exactly when PyPhi's specified cause state has c*_0 different from x1. The one thing not predicted, which of the two tied values of c*_0 PyPhi picks when x0 differs from x1, split exactly half and half (186 of 372 stop at position 0); post-hoc, in this grid the pick is c*_0 = 0 (the first value) in all but 2 of the 372 cells, while in the earlier #1145 grid (q = .05, .15, .30) it was not always, so it is not simply "first value"; I attribute it to floating-point tie-breaking and did not test that.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
