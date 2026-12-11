# negative_phi_anatomy — hypotheses (fixed before the full computation)

**Question.** #1366 and #1367 report negative whole-system Φ for a 3-of-5 majority hub when a block
of three readings shares errors (k = 3). The negative cases are ρ = 0.5, 0.75 and 1 at η = 0.1 and
0.2. Where does the negative number come from inside PyPhi's IIT-4.0 system analysis
(`new_big_phi.sia`)?

**What I looked at before writing this (disclosed).** One state of one case: k = 3, ρ = 1,
η = 0.2, state 000000. I saw these values:

- φ_s = −0.067251, `effect.phi` = −0.067251, `cause.phi` = +0.004448.
- The cause side's `repertoire` is 0.896 and its `partitioned_repertoire` is 0.848. I did not
  print the effect side's repertoires.
- The specified cause state is 010000 and the effect state is 000000.
- The partition is {P1} | rest.

The hypotheses below generalize that one look. They are tested on all 6 negative cases × 4
reachable states = 24 state-cases (the one I looked at included), plus the positive cases as a
contrast.

**Cases (fixed).** The `shared_block_partial` model (#1367): 3-of-5, k = 3, η ∈ {0.1, 0.2},
ρ ∈ {0, 0.25, 0.5, 0.75, 1}. 10 cases, every reachable state. The TPM builder is copied verbatim
from #1367 (not yet in contrib).

**Readings per state.** From `sia`: φ_s, `cause.phi`, `effect.phi`, the effect side's `repertoire`
and `partitioned_repertoire` (the probability of the specified effect state with and without the
cut), and the partition. Also printed: `pyphi.config.REPERTOIRE_DISTANCE`.

**Control.** C1: the max φ_s over states reproduces #1367's whole Φ for every case (±5e-7).

## H1 — the effect side makes it negative

In every state of every case with negative whole Φ (24 state-cases): φ_s equals `effect.phi`
(±1e-9), `effect.phi` < −PHI_EPS, and `cause.phi` ≥ −PHI_EPS.

## H2 — the cut makes the specified effect more likely

In those 24 state-cases, the effect side's `partitioned_repertoire` > `repertoire`.

## H3 — the same cut every time

In those 24 state-cases, the partition separates {P1} from the rest.

## H4 — no negative effect side in the positive cases

In every state of the ρ = 0 and ρ = 0.25 cases, `effect.phi` ≥ −PHI_EPS.

## Prediction

H1–H4 hold.
