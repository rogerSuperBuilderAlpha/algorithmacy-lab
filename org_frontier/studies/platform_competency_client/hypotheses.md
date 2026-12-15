# platform_competency_client — hypotheses (fixed before any script exists)

**Question.** `platform_competency_triad` (#1407) gave the worker the three competencies and left the
counterpart (client) fully connected: the arbiter acts on the worker's and the client's inputs, and the
client reads the arbiter's verdict. What if the client lacks the matching competencies? Does the worker's
full set still bring the triad into one integrated system?

**Model (fixed).** Nodes A arbiter, P worker, C counterpart; noise 0.1; exact IIT 4.0 system Φ
(`new_big_phi.sia`), maximum over all 8 states. The worker has all three competencies:
P' = A AND P. The arbiter rule is AND or XOR. Client variants:

| variant | arbiter rule | client rule |
|---|---|---|
| full (control) | A' = g(P, C) | C' = A |
| client cannot read the verdict | A' = g(P, C) | C' has no input (on with probability 0.5) |
| client cannot state intent | A' = P | C' = A |
| client has neither | A' = P | C' has no input |
| client keeps track | A' = g(P, C) | C' = A AND C |

with g = AND or XOR. 5 variants × 2 gates = 10 cases. (For "client cannot state intent" the gate is
irrelevant, so AND and XOR give the same network; both are run as a check.) For each case the study also
reports the Φ of the worker–arbiter pair {A, P} alone, in its best state.

**Hypotheses.**

- **H1.** Full client reproduces `platform_competency_triad`: 1.155438 (AND) and 0.618190 (XOR).
- **H2.** A client who cannot read the verdict gives whole-system Φ = 0 under both rules.
- **H3.** A client who cannot state intent gives whole-system Φ = 0 (client is outside the loop).
- **H4.** In the cases of H2 and H3, the worker–arbiter pair {A, P} alone has Φ > 0.
- **H5.** A client who keeps track (C' = A AND C) gives Φ ≥ the full-client Φ under both rules, to 1e-9.

**Control.** C1: the full-client rows match #1407's published values to 1e-6; C2: the gate-irrelevant
variants match across AND and XOR.

Every number in the write-up comes from `run.py` output. Refutations will be stated plainly.
