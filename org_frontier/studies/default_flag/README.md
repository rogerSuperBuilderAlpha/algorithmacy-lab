# default_flag: a one-run flag for "does the default verdict depend on numbering?"

New module `org_frontier/tie_aware/numbering.py`: `tie_table` (one tie-aware PyPhi run: every tied cause state and the Φ of
each tie choice, per reachable state), `default_phi_under` (default Φ under any node relabelling, no PyPhi) and
`numbering_flag` (how many relabellings bind by default, and whether the verdict depends on the numbering). This study
tests it on classes it was not built on and applies it to all 676 four-party classes that bind under some tie choice.

```
python org_frontier/studies/default_flag/run.py --quick   # class counts only
python org_frontier/studies/default_flag/run.py --write   # full run (checkpointed), ~20 min on 5 cores
python org_frontier/studies/default_flag/posthoc.py       # scores H1-H6
```

**Result: six of six pre-registered predictions supported.** On 12 held-out classes (288 tables, all with a symmetry) the flag
matched direct PyPhi in 288 of 288 default verdicts and Φ values, and 12 of 12 per-class labels. Over all 676 classes, 104
(15.4%) are numbering-sensitive; none of the 114 classes that bind under every tie choice are. All 676 tables took 854 s.
Post hoc: 168 classes never bind by default, 404 always, and every count of binding renamings is even.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `c3a1a4a7`, together with the module), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
