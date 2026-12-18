# One-Sided Ratings Don't Cut Out the Customer — Platform Shadow Scores Do

When a platform rates workers and uses those ratings to decide who gets work, it is easy to assume that a sticky reputation score automatically locks the worker, the platform, and the score into a closed loop that leaves the customer on the outside.

We tested that assumption directly with exact Integrated Information Theory (IIT 4.0) calculations on a four-part platform: a **Worker (W)**, a **Customer (C)**, a **Platform Matcher (P)**, and a **Reputation Score (R)**. Using PyPhi (`b78d0e342`, with a stub `graphillion` package unused by exact IIT 4.0), we ran 153 complete networks across all 16 states and all 11 multi-node subsets—sweeping reputation stickiness `λ` from memoryless (`0`) to nearly frozen (`0.9999`) and rating-gating weight `w_R` from ungated (`0`) to fully rating-gated (`1`).

## The surprise: one-sided ratings keep the customer inside the loop

We compared three rating designs:
1. **One-sided (`C` rates `W`):** Customer and worker actions update the score `R`; the platform gates the worker on `R`.
2. **Mutual two-sided:** Both worker and customer are gated symmetrically on `R`.
3. **Platform-curated shadow score:** The platform itself shapes half of `R` directly (`0.5(W∧C) + 0.5(P∧W)`), while keeping the customer connected to `R`.

Before running a single calculation, we predicted that heavy gating (`w_R = 0.75, 1.0`) plus sticky scores (`λ = 0.50–0.90`) under one-sided ratings would lock out the customer in at least half of all integrated states.

The exact calculation refuted that prediction. Under **one-sided ratings**, the customer stayed inside the winning integrated group in **62.5% of positive-Φ states** (excluded in only 18 of 48 states across the six high-gating, high-persistence cells). Why? Because `P → C → R → P` forms a clean three-step feedback loop: the platform matches the customer, the customer updates the score, and the score drives the platform. At `λ = 0.50, w_R = 1.0`, `{C, P, R}` won 6 of 10 integrated states while `{W, P, R}` won only 1.

## What actually expels the customer: platform-curated shadow scoring

The moment the platform directly shapes the reputation score (**platform-curated scoring**), the picture flips completely. At full gating (`w_R = 1.0`), **the customer is excluded from 100% of integrated states across every single stickiness level from `λ = 0` to `λ = 0.9999`**.

This happens even though the customer is still causally wired into `R`, so the full four-node system remains strongly connected. Instead of integrating all four parts, causal power consolidates inside `{W, P, R}`, `{W, R}`, and—uniquely in this architecture—the direct platform-score pair `{P, R}` (`Φ = 0.3491` at `λ = 0`, `0.1971` at `λ = 0.50`, compared to exact `0.0000` everywhere in one-sided and mutual rating).

## Mutual ratings help full-system integration, but don't guarantee a four-node whole

Making ratings mutual raised average four-node integration `Φ(WCPR)` above one-sided ratings in **6 of 6** high-gating cells, with exact worker–customer symmetry on every positive-Φ state. Even so, the full four-node system won in only **5.0%** of positive states (versus **10.4%** in one-sided). Whenever worker and customer were in different states, the active side pulled the complex onto its own three-node triad (`{W, P, R}` or `{C, P, R}`).

## Sticky scores freeze integration linearly—and caught a PyPhi precision bug

Two clean boundary laws held across all three architectures:
- **Gating is non-monotone:** Turning rating-gating on (`w_R = 0 → 0.50`) activates four-node integration in all three architectures (`0.6781` one-sided, `0.7020` mutual, `0.2813` platform-curated at `λ = 0.50`), but pushing gating to `w_R = 1.0` cuts four-node `Φ` by **60.1%** in one-sided and **75.2%** in platform-curated.
- **Extreme stickiness freezes `Φ` linearly in `1 - λ`:** As `λ → 1`, integration falls below `0.0005` bits at `λ = 0.999` and below `0.00005` bits at `λ = 0.9999` (rank correlation `ρ = 1.0000` in all 9 series, scaling cleanly as `3.28 × (1 - λ)` down to `1 - λ = 10⁻⁸`), hitting exact `0` when `λ = 1`.

Testing those nearly frozen chains (`1 - λ = 10⁻⁴`) also surfaced a concrete upstream bug in PyPhi: at `PRECISION = 6`, PyPhi's cut-minimization key rounds `normalized_phi` to fixed decimal places rather than significant digits, causing a **2.50× jump** (`2.248 × 10⁻⁵` vs. `8.993 × 10⁻⁶`) and a wrong 3-part cut on `platform_curated, λ = 0.9999, w_R = 1.0, state = 1111`.

---

*Code, pre-registered hypotheses, full results, and PyPhi audit: [`org_frontier/studies/reputation_scoring_feedback_n4/`](../../org_frontier/studies/reputation_scoring_feedback_n4/).*
