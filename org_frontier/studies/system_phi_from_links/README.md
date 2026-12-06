# System phi from link values

Predicts PyPhi's system phi, normalized phi and the reported cut of the threshold hub from the link-level cause/effect values (`cause_effect_link_cuts`) and PyPhi's list of system cuts, with no PyPhi call.

```
python org_frontier/studies/system_phi_from_links/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/system_phi_from_links/run.py --write --jobs 4   # full run (24 cells), seconds
```

**Result:** pre-registered rule 22/24 on system phi (two 3-of-3 cells refuted by a float-tie defect in my prediction code); with the tie handled as the hypotheses already stated (post-hoc, labelled) 24/24 on all seven hypotheses. System phi is 0 in all 16 spare-voter cells; in the 8 all-yes cells it is the cause or effect value of an all-links-of-one-family cut.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [posthoc.py](posthoc.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
