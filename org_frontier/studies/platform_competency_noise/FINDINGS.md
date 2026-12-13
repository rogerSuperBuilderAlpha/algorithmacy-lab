# platform_competency_noise — findings

Hypotheses: `hypotheses.md` (commit 168e3963, pushed before `run.py` existed). Output: `results/results.json`
from `python -m org_frontier.studies.platform_competency_noise.run --write`. Same three-node model as
`platform_competency_triad` (#1407), exact IIT 4.0 Φ (PyPhi `new_big_phi.sia`, pinned commit b78d0e34),
maximum over all 8 states, six noise levels. Controls C1 (η = 0.1 reproduces #1407) and C2 (gate-irrelevant
cases match): PASS.

| noise η | S+I, AND | S+I, XOR | S+I+K, AND | S+I+K, XOR | gain from K under XOR |
|---:|---:|---:|---:|---:|---:|
| 0.01 | 1.898808 | 0.487773 | 1.898808 | 0.956230 | +0.468457 |
| 0.05 | 1.533412 | 0.438635 | 1.533412 | 0.793929 | +0.355294 |
| 0.1 | 1.155438 | 0.376945 | 1.155438 | 0.618190 | +0.241245 |
| 0.2 | 0.610634 | 0.255274 | 0.610634 | 0.347173 | +0.091899 |
| 0.3 | 0.276923 | 0.143536 | 0.276923 | 0.166501 | +0.022966 |
| 0.4 | 0.089648 | 0.054630 | 0.089648 | 0.056815 | +0.002185 |

- **H1 SUPPORTED.** The other six competency sets (none, S, I, K, I+K, S+K) have Φ = 0 under both arbiter rules at all six noise levels.
- **H2 SUPPORTED.** S+I and S+I+K have Φ > 0 at every noise level under both rules.
- **H3 SUPPORTED.** Under AND, adding Keeping Track changes Φ by 0 (to 1e-9) at every noise level.
- **H4 SUPPORTED.** Under XOR, adding Keeping Track raises Φ at every noise level; the gain shrinks from +0.468457 to +0.002185 as noise rises.
- **H5 SUPPORTED.** S+I under AND falls strictly as noise rises (1.898808 down to 0.089648).

The #1407 pattern is not specific to noise 0.1. Not tested: other ways of combining Keeping Track with
Interpreting (only P' = A AND P), more than three nodes, and η above 0.4.

Disclosure: this box's PyPhi was installed without `graphillion` (no Python headers to build it); a stub
module stands in for it. PyPhi imports it only for relation computations, which this study does not use. The
η = 0.1 control reproduces the numbers from the earlier run that had the real package, to 1e-6.

