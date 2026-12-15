# platform_competency_client — findings

Hypotheses: `hypotheses.md` (commit 3852af5c, pushed before `run.py` existed). Output: `results/results.json`
from `python -m org_frontier.studies.platform_competency_client.run --write`. Three nodes (arbiter A,
worker P with all three competencies, counterpart C), noise 0.1, exact IIT 4.0 Φ (PyPhi `new_big_phi.sia`,
pinned commit b78d0e34), maximum over all 8 states. Controls C1 (full client matches #1407) and C2
(gate-irrelevant variants match): PASS.

| client | Φ whole system, AND | Φ whole system, XOR | Φ pair {A,P}, AND | Φ pair {A,P}, XOR |
|---|---:|---:|---:|---:|
| full (control) | 1.155438 | 0.618190 | 1.373755 | 0.494339 |
| cannot read the verdict | 0 | 0 | 1.373755 | 0.427059 |
| cannot state intent | 0 | 0 | 1.373755 | 1.373755 |
| neither | 0 | 0 | 1.373755 | 1.373755 |
| keeps track too | 1.155438 | 0.618190 | 1.373755 | 1.373755 |

- **H1 SUPPORTED.** The full client reproduces 1.155438 (AND) and 0.618190 (XOR).
- **H2 SUPPORTED.** A client who cannot read the verdict gives whole-system Φ = 0 under both rules.
- **H3 SUPPORTED.** A client who cannot state intent gives whole-system Φ = 0 under both rules.
- **H4 SUPPORTED.** In all three Φ = 0 variants the worker–arbiter pair alone has Φ > 0 (0.427059 to 1.373755).
- **H5 SUPPORTED, with no gain.** A client who keeps track matches the full client exactly (1.155438, 0.618190); it adds nothing to the whole-system Φ.

Unregistered observation, reported because it qualifies the #1407 headline: in the full-client AND case the
pair {A,P} alone has Φ = 1.373755, higher than the whole three-party system's 1.155438. Under IIT's rule that
the system with the highest Φ is the one that counts, the integrated unit there is the worker and arbiter, with the
client outside it. #1407 measured the whole triad only. Under XOR the triad (0.618190) is above the pair
(0.494339) in the full-client case. The pair Φ is computed with the client's state held fixed as background.

Not tested: partial client skills in a larger network, other noise levels, and other ways of combining client memory with the verdict.

Disclosure: this box's PyPhi was installed without `graphillion` (no Python headers to build it); a stub
module stands in for it. PyPhi imports it only for relation computations, which this study does not use. The
full-client control reproduces #1407's numbers to 1e-6.

