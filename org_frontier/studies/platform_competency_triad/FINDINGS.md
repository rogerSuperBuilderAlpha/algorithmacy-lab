# platform_competency_triad — findings

Hypotheses: `hypotheses.md` (commit 5c32406b, pushed before `run.py` existed). Output: `results/results.json`
from `python -m org_frontier.studies.platform_competency_triad.run --write`. Three binary nodes, noise 0.1,
exact IIT 4.0 Φ (PyPhi `new_big_phi.sia`), max over all 8 states. Control C1 (gate-irrelevant cases match): PASS.

| competencies | Φ (arbiter AND) | Φ (arbiter XOR) |
|---|---:|---:|
| none (bare platform) | 0 | 0 |
| Keeping Track only | 0 | 0 |
| Interpreting only | 0 | 0 |
| Interpreting + Keeping Track | 0 | 0 |
| Specifying Intent only | 0 | 0 |
| Specifying Intent + Keeping Track | 0 | 0 |
| Specifying Intent + Interpreting | 1.155438 | 0.376945 |
| all three | 1.155438 | 0.618190 |

- **H1 SUPPORTED** (Φ = 0 in the bare platform). The system is reducible there, so PyPhi reports no cut; the
  "P cut off on its own" half of H1 was not separately measured.
- **H2 SUPPORTED.** No single competency gives Φ above 0. Neither does Interpreting + Keeping Track, nor
  Specifying Intent + Keeping Track.
- **H3 SUPPORTED.** Specifying Intent and Interpreting together give Φ > 0 under both arbiter rules.
- **H4 REFUTED.** Keeping Track adds nothing when the arbiter is AND (1.155438 both ways). It raises Φ only
  when the arbiter is XOR (0.376945 to 0.618190).
- **H5 SUPPORTED.** In all four integrated cases the weakest cut is a three-part cut that separates every
  party from the others, not a cut that drops the participant alone.

Disclosure: the `p_alone` flag reads the cut from PyPhi's printed partition text; for Φ = 0 cases it is set to
True by default, not measured. H5 depends only on the four Φ > 0 cases, whose cut text is in the CI expect lines.
Run on a box with load ~85 from a minimal copy of the study folder, not a full worktree (git was stalling).
