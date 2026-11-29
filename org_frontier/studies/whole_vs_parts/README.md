# Is the whole hub above its own parts? The four-party hub against its best triad, the five-party hub against its best tetrad

Pre-registered in commit `935e74704f9dbe63584a8bd61ab82abf26bc27c6` (hypotheses, laws, predictions; before the grid ran). Pinned PyPhi b78d0e342. Uses the in-context law of `triad_in_context` (PR #1170) and the whole-hub laws of `system_phi_closed_form`.

```
python org_frontier/studies/whole_vs_parts/run.py --quick           # CI: 2 cells
python org_frontier/studies/whole_vs_parts/run.py --write --jobs 7   # full grid (42 cells x 2 networks), about 2 minutes
python org_frontier/studies/whole_vs_parts/gen_predictions.py        # regenerate predictions.json from laws.py (no PyPhi)
```

**Result: both controls and hypotheses H1 to H4 held in all 42 fresh cells for both networks (all predicted signs, all phi values within 3.2e-15 of the laws).**
- Every subsystem of a hub has a closed-form phi: hub plus r of its m people is the in-context law (r, m - r), the whole hub is the stand-alone law, people-only subsystems score 0.
- The four-party hub (hub + 3 people, 4 nodes) is above its best triad in 37 of 42 cells and below it in 5 (all at people noise q = 0.40, commit noise p <= 0.28). The five-party hub (hub + 4, 5 nodes) is above its best tetrad in 34 cells and below it in 8 (q = 0.30 with p <= 0.16, and q = 0.40 with p <= 0.28). Exactly as predicted before the run.
- Largest-phi subsystem (main complex): the whole in 37 (four-party network) and 34 (five-party network) cells; a triad in 5 and a tetrad in 4 plus a triad in 4, respectively.
- So more parties is not always a bigger whole: with noisy people (q >= 0.30) a smaller group of the same hub scores higher than all of it.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [run.py](run.py), [results/results.json](results/results.json), [FINDINGS.md](FINDINGS.md), [BACKLOG.md](BACKLOG.md).
