# Are the four-party no-symmetry binders only tie artefacts?

`lockstep_four_parties` found 3,072 four-party commits with no renaming symmetry at all that bind under the luckiest
PyPhi tie choice and none under every tie choice. This study scores every tie choice, in every reachable state, for
one commit of each of their 128 renaming classes and for a 60-class control.

```
python org_frontier/studies/lockstep_tie_choices/run.py --quick   # class counts only, ~2 s
python org_frontier/studies/lockstep_tie_choices/run.py --write   # full run, a few minutes
python org_frontier/studies/lockstep_tie_choices/posthoc.py --write
```

**Result: seven of eight pre-registered predictions supported, one refuted.** In 104 of 128 classes (81%) fewer
than half the tie choices at the best state bind, so most of them are tie artefacts; 24 are not. The median binding
share over all (state, choice) pairs is 0.0625. The tie always sits on the cause side (128 of 128). The prediction
that the no-symmetry classes are more artefact-like than the control (H8) is **refuted**: 0.268 against 0.250.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `3f427b95`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json),
[BACKLOG.md](BACKLOG.md).

CI check: `lockstep-tie-choices` in `ci/reproduce.json` re-derives the class counts (128 and 298).
