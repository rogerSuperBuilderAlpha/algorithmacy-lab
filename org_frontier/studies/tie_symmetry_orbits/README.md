# Do ties between states related by a renaming ever matter?

If PyPhi's tied cause states are carried into one another by a renaming of the parties that leaves the commit
unchanged, the tie should not change Φ. This study checks that on every four-party commit class that binds under
some tie choice (676 classes), scoring every tie choice in every reachable state.

```
python org_frontier/studies/tie_symmetry_orbits/run.py --quick   # class counts only, ~2 s
python org_frontier/studies/tie_symmetry_orbits/run.py --write   # full run, ~40 min on 3 cores under load
python org_frontier/studies/tie_symmetry_orbits/posthoc.py --write
```

**Result: three of five pre-registered predictions supported, two refuted.** Tie choices in the same orbit gave the
same Φ in every case (0 violations over 21,632 scored choices), and all 562 classes that bind under some but not every
tie choice have ties across at least two orbits. But symmetric ties explain very little: none of the 114 classes that
bind under every tie choice has symmetric ties at every state (H4 **refuted**: predicted at least 60%), and scoring
one choice per orbit cuts the work by 29.66%, just short of the predicted 30% (H5 **refuted**).

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `40b97586`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json),
[BACKLOG.md](BACKLOG.md).

CI check: `tie-symmetry-orbits` in `ci/reproduce.json` re-derives the class counts (676, 114, 562).
