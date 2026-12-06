# A two-party hub alone and inside a bigger hub: why a pair cut from a triad is not the stand-alone pair (and what that says about triads versus dyads)

Pre-registered in commit `21bc4731d0ea29e216aceb4ef651ef6ceff034b4` (derivation, hypotheses, law, predictions; before the fresh grid ran). Pinned PyPhi b78d0e342. Follows `triad_vs_dyad` (PR #1162), whose control failed.

```
python org_frontier/studies/pair_in_context/run.py --quick          # CI: 2 cells, about 2 seconds
python org_frontier/studies/pair_in_context/run.py --write --jobs 7  # full grid (43 cells), about 5 seconds
python org_frontier/studies/pair_in_context/gen_predictions.py       # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and all four hypotheses held in every one of 43 fresh cells, phi to better than 1e-15 and reported cut equal.**
- Pair law: phi = W_b min(Lh, Ls_b), with b the number of other people held on in the background, c_b = p + (1-2p)/(1+2p(2^b-1)), W_b = c_b (1-q)/(c_b+p), Lh = log2(2(1-q)), Ls_b = log2(2c_b/(c_b+p)). It describes the stand-alone pair (b = 0), the pairs inside the three-party hub (b = 1) and inside the four-party hub (b = 2, never run before).
- The 4 cells with p = q: PyPhi's value is exactly twice the formula's single-cut value and the reported cut is both links ('0110'). So the earlier miss at (0.02, 0.02) is the tie rule, not a failure of the law. The same doubling happens at the 2 designed in-context tie cells and at no other cell.
- Triad against its best pair: the laws say the triad is above the best pair in 41 of 43 cells and below it in the 2 in-context tie cells; PyPhi agrees in 43/43. The triad is not always above its best pair.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).
