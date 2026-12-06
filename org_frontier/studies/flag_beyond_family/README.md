# flag_beyond_family: does the numbering flag work outside the four-party family?

`form_numbering_flag` (new, in `org_frontier/tie_aware/numbering.py`, also behind `python -m org_frontier.tie_aware.cli --form NAME --numbering`)
predicts a network's default PyPhi verdict under every renumbering of its nodes from one tie-aware run. This study scores all n! renamings both
ways, flag and direct PyPhi, on 5 built-in 3-node forms, 200 random 3-node networks, 40 random 4-node networks and two 5-node relay families (80 input-symmetry
classes each).

```
python org_frontier/studies/flag_beyond_family/run.py --quick        # counts only
python org_frontier/studies/flag_beyond_family/run.py --write        # 325 flag runs + 2,190 direct runs (~8 min, 5 cores)
python org_frontier/studies/flag_beyond_family/run_ring.py --write   # ring relay: 80 flag runs + 720 direct runs (~33 min on a busy machine)
python org_frontier/studies/flag_beyond_family/score.py --write; python org_frontier/studies/flag_beyond_family/score_ring.py --write
python org_frontier/studies/flag_beyond_family/posthoc.py --write
python org_frontier/tie_aware/test_numbering.py                      # unit tests, including one PyPhi check
```

**Result: 2,910 of 2,910 direct checks agree with the flag (verdict and Φ).** Of 12 pre-registered predictions, 8 held, 3 were refuted, 1 was untestable.
Refuted: H2's second clause (9 of 200 random 3-node networks are numbering-sensitive, not at most 4), H4 (the first relay family never binds, 0 of 80, because
its relay node only listens), H12 (the ring-relay direct phase took 31.7 minutes, not under 30). H5 was untestable for the same reason as H4.

Files: [hypotheses.md](hypotheses.md) (first commit `490f6b4e`; addendum with the ring family committed in `802a33ea` before it ran),
[FINDINGS.md](FINDINGS.md), `results/`, [BACKLOG.md](BACKLOG.md).
