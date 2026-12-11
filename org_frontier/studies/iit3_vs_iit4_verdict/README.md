# iit3_vs_iit4_verdict — does the verdict depend on the IIT version? (O05)

Runs the 256-form strict-mediation family through IIT 3.0 (PyPhi 1.2.0) and IIT 4.0 (the repo pin) and
cross-tabulates the dyadic/triadic verdicts. Verdict **VERSION_ROBUST_MOSTLY**: 240/256 agree; every
4.0-triadic form is also 3.0-triadic; the 16 disagreements are all 3.0-triadic, 4.0-dyadic.

| file | what |
|---|---|
| `hypotheses.md` | locked before any script (commit `808f925a`) |
| `run_iit3.py` | IIT 3.0 side; standalone, needs a PyPhi 1.2.0 environment |
| `analyze.py` | IIT 4.0 recompute and the cross-tab (CI check `iit3-vs-iit4-verdict`) |
| `results/iit3_phi.csv` | 3.0 max Φ and per-state Φ for each form |
| `results/crosstab_forms.csv` | both verdicts per form |
| `FINDINGS.md` | results, where the versions differ, limits |
| `BACKLOG.md` | next runs |

Plain-language post: `substack/experiments/2026-12-07-two-versions-of-the-theory-mostly-agree.md`.
