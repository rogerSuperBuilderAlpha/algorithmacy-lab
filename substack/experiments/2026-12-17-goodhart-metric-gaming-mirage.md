# Goodhart's Law creates an "integrated mirage": metric gaming inflates causal integration even as the real outcome dies

*Experiment adversarial_gaming_goodhart_n4, algorithmacy-lab, 2026-12-17.*

When an organization optimizes hard for a proxy metric, Goodhart's Law warns that the metric stops being a good measure of the real outcome. In a four-part organization — a Worker (`W`), a Proxy Metric (`M`), a Platform Optimizer (`P`), and the True Outcome (`O`) — what happens to the system's exact causal integration (`Φ_4`) as metric gaming increases? Does gaming tear the organization apart into low-integration noise, or does the gaming loop lock together even more tightly once the real outcome drops out?

We tested this across 195 exact IIT-4.0 parameter settings (34,320 subset-state evaluations in PyPhi `1.2.1.dev1470+gb78d0e342`, pin `b78d0e342`, with a one-file `graphillion` stub that system `Φ` does not use) spanning three mechanism families: a linear decoupling loop (`F1`), an antagonistic gaming loop where gaming actively inverts the true outcome (`F2`), and a synergistic principal evaluation where real outcomes require both worker effort and platform coordination under a steep logistic optimizer (`F3`). All six hypotheses and three controls were pre-registered before running the code.

## The integrated mirage

Under pure metric optimization (`γ = 0, κ = 1`), pushing gaming intensity `g` from `0` to `1` does not collapse integration — it relocates and **inflates** it. In the linear loop (`F1`), the full four-node organization `WMPO` drops from `1.893` bits to `0.000`, while the three-node gaming loop `WMP` climbs from `0.000` to `1.912` bits and captures 100% of states. In the synergistic organization (`F3`), the effect is dramatic: `WMPO` collapses from `0.859` bits to `0.000`, while the gaming triad `WMP` surges to `1.788` bits — **more than double (`2.08×`)** the integration of the healthy four-node organization.

Cutting out the slower, synergistic outcome node turns `W → M → P → W` into a tight, self-referential echo chamber. Anyone monitoring only peak integration would see the organization looking *more* coordinated precisely as its true purpose disconnects.

## Why half-measures fail to re-anchor the outcome

We also swept direct principal oversight `γ ∈ [0, 1]` (how much the platform optimizer attends directly to the true outcome `O` instead of the proxy `M`). Three surprises emerged from the refutations of our pre-registered thresholds:

1. **A 50/50 split is not enough.** At heavy gaming (`g = 0.75`), we predicted that giving the real outcome half the platform's weight (`γ ≤ 0.50`) would re-anchor `O` into the main complex. That failed in all three families: the platform needed **60% to 75% direct oversight** (`γ* = 0.75` in `F1` and `F3`, `0.60` in `F2`) to break the `WMP` mirage.
2. **Threshold optimizers lock in the mirage early.** In linear loops (`F1, F2`), doubling optimizer gain from `κ = 0.5` to `1.0` multiplied `WMP` integration by `4.55×` (`0.420 → 1.912` bits). Under the steep logistic optimizer (`F3`), `WMP` was already near-saturated at `1.358` bits by `κ = 0.5`, rising to `1.788` bits at `κ = 1.0`.
3. **Decoupled vs. inverted gaming behave completely differently at `g = 1`.** Once gaming completely severs `W → O` (`F1, F3`), no amount of platform oversight (`γ = 1`) can re-anchor `O` (`0%` inclusion everywhere). When gaming *inverts* `O` instead of erasing it (`F2`, `O' = NOT W`), full oversight `γ = 1` re-anchors `O` into a `1.912`-bit negative-feedback complex `WPO` on 100% of states. Meanwhile, dropping the metric completely (`γ = 1`) in a healthy synergistic organization (`F3, g = 0`) lets the Platform-Principal dyad `PO` close on itself and sideline the Worker in 75% of active states.

## PyPhi audit

Running 34,320 exact evaluations also surfaced four concrete PyPhi upstream issues logged in `results/pyphi_audit.json`: negative `sia.phi` values on 129 of 150 main-grid cells (worst `-5.449` bits) that broke exact `0 ↔ 1` bit-flip symmetry 7 times on `F1` (up to `0.900` bits, with 0 breaks on positive-`Φ` states); `VALIDATE_SUBSYSTEM_STATES = False` being bypassed by `_backward_tpm`; `StateUnreachableError` doubling its message when pickled across worker processes; and `maximal_complex()` silently dropping ties and returning `NullPhiStructure` on unreachable states.

Three of six pre-registered hypotheses held (H1, H4, H6), three were refuted informatively (H2, H3, H5), and all three controls passed.

Study: [`org_frontier/studies/adversarial_gaming_goodhart_n4/`](../../org_frontier/studies/adversarial_gaming_goodhart_n4/)
