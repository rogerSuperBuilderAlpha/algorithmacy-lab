# Does insensitivity at the unanimous states stop a commit from binding?

`lockstep_four_parties` found that exactly six of its 30 count-only commits do not bind. Looking at them, they are
exactly the non-constant ones where one party changing its mind from a unanimous input leaves S' unchanged. This
study states that as a rule ("unanimity-insensitive"), notes that it fits all stored three- and four-party results
(in-sample), and tests it on a five-party sample, which had not been scored.

```
python org_frontier/studies/unanimity_insensitive/run.py --quick   # counts only, no Φ
python org_frontier/studies/unanimity_insensitive/run.py --write   # 30 five-party commits; under an hour on 3 cores
python org_frontier/studies/unanimity_insensitive/posthoc.py --write
```

**Result: five of six pre-registered predictions supported, one refuted.** None of the 14 unanimity-insensitive
five-party count-only commits binds, none of 6 random non-count-only unanimity-insensitive tables binds (0 of 20 in
all), and all 10 sampled count-only commits that are not insensitive bind under some tie choice. The prediction that
every binding count-only commit also binds under PyPhi's default tie choice (H6) is **refuted**: 8 of 10 do.
The rule is a sufficient condition, not a full explanation: at four parties 7,424 of 57,600 commits that are
insensitive on neither side bind, and no derivation of the rule is given.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `183f46dd`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json),
[BACKLOG.md](BACKLOG.md).

CI check: `unanimity-insensitive` in `ci/reproduce.json` re-derives the table counts.
