# Why Shared Pricing Algorithms Split Into Spokes—And Why Banning Them Isn't Enough

Antitrust regulators have a clear mental picture of algorithmic price collusion, shaped by lawsuits over shared pricing software like RealPage. Two competing firms plug into the same pricing hub, the hub pools their data and sets higher prices, and the three of them—Firm 1, Firm 2, and the Algorithm—lock together into a tight cartel that shuts consumers out.

We tested that picture directly using exact Integrated Information Theory (IIT 4.0) via PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, using the repo's stub `graphillion` module, which is not invoked by exact IIT-4.0 `sia()`). We built a four-node market—Firm 1 (`F1`), Firm 2 (`F2`), Pricing Algorithm (`A`), and Consumer Demand (`D`)—and compared five market designs across **196 parameter settings** and **34,496 exact calculations**:

1. **Independent pricing:** Both firms react only to consumer demand `D`; the hub `A` is disconnected.
2. **Bilateral tit-for-tat:** The two firms watch and match each other directly, with no pricing hub.
3. **Shared hub (RealPage-style):** A single algorithm `A` reads both firms' prices and consumer demand, recommends a price via majority rule, and both firms follow it with compliance `c ∈ [0, 1]`.
4. **Asymmetric adoption:** Only Firm 1 subscribes to `A`, while Firm 2 watches Firm 1 and consumer demand directly.
5. **Two independent algorithms `(F1, A1, A2, F2)`:** No shared vendor at all—each firm runs its own proprietary pricing algorithm that scrapes both firms' posted prices.

We pre-registered six quantitative predictions before running a single calculation. **Every single one of our six predictions was wrong—and the reasons why change how we should think about algorithmic collusion.**

## Surprise 1: A Shared Hub Splits Into Spokes, Not a 3-Node Cartel—Yet Still Locks Out Consumers

We expected the shared pricing hub to create a tighter three-party cartel `{F1, F2, A}` than direct two-firm tit-for-tat `{F1, F2}`. The exact opposite happened.

At full compliance (`c = 1.0`, demand noise `ε = 0.05`), direct bilateral tit-for-tat reaches **`1.8648` bits** on `{F1, F2}` across all 16 market states. Under the shared hub, the three-node `{F1, F2, A}` triad reaches only **`0.0782` to `0.1082` bits**—less than **5%** as strong—and wins **0 out of 12** positive states as the market's dominant complex.

Why? Because when both firms obey the exact same hub, they become redundant copies of the hub. Splitting one firm away from the other leaves the hub's signal largely intact. Instead of a unified three-party cartel, the market breaks into **two separate firm–algorithm dyads: `{F1, A}` and `{F2, A}`** (`0.2668`–`0.2731` bits).

Here is the catch for consumers: **even though the shared hub is weaker as a three-node triad, it still locks Consumer `D` out of the market's core 100% of the time once firms fully delegate pricing (`c = 1.0`).** Sweeping consumer demand elasticity—how hard buyers push back against high prices—all the way from `e = 0.0` (captive buyers) to `e = 1.0` (full boycott) moved Consumer `D`'s inclusion in the winning complex from **0% to 0%**. The full four-node market `{F1, F2, A, D}` stayed at **`0.0000` bits** at every elasticity level.

Consumer pushback *does* work—but only when firms still listen partially to demand themselves. At **50% compliance (`c = 0.50`)**, raising elasticity from `0.0` to `1.0` pulls Consumer `D` back into the dominant complex from **0% to 88%** of states (crossing 50% at `e* = 0.75`). Once delegation reaches 100%, consumer elasticity stops working altogether.

## Surprise 2: Partial Adoption Creates a Stronger Cartel Triad Than Full Shared Adoption

We predicted that if only Firm 1 adopted the pricing hub while Firm 2 merely reacted to Firm 1, the cartel would be weaker. Instead, **asymmetric adoption produced `2.18×` higher average `{F1, F2, A}` integration** across `c >= 0.50` (`0.2738` vs `0.1257` bits), reaching `0.3481` bits at `c = 1.0` and winning **50% (6 / 12)** of positive states as the unique maximal complex across every elasticity level `e ∈ [0, 1]`.

The geometry explains why. Symmetric adoption creates a hub-and-spoke star where Firm 1 and Firm 2 are redundant. Asymmetric adoption creates a **directed three-node loop** (`F1 → F2 → A → F1`): Firm 1 follows the hub, Firm 2 follows Firm 1, and the hub feeds on both. Cutting any single link breaks the loop. In antitrust terms, you do not need every firm in a market to sign a contract with the pricing vendor to form an irreducible three-party pricing core; one subscriber plus one reactive competitor can bind tighter than two subscribers.

## Surprise 3: Banning the Shared Vendor Doesn't Stop Market-Wide Integration

What if regulators ban shared third-party pricing hubs, so each firm builds its own proprietary algorithm (`A1` for Firm 1, `A2` for Firm 2) that scrapes public competitor prices?

We predicted this fragmented setup would integrate more weakly than a shared hub. Instead, **the four-node `{F1, F2, A1, A2}` market beat the shared hub's `{F1, F2, A}` triad in 11 out of 12 matched settings**, peaking at **`1.6662` bits** at `c = 1.0, e = 0.0` (**21.3×** higher than the shared hub's `0.0782` bits). Even though each firm's own `{F1, A1}` or `{F2, A2}` pair still won 87.5% of states at `c = 1.0, e = 0.50`, cross-scraping algorithms create strong market-wide feedback loops without a single shared vendor in the middle.

## Bonus: Our Symmetry Check Caught a Critical Bug in PyPhi 4.0

Every symmetric market in our study was checked by swapping Firm 1 and Firm 2's labels and re-running PyPhi. On `Two_Independent_Algos (c = 0.0, e = 1.0, ε = 0.05)`, the transition matrix is bit-for-bit identical after swapping the two firms (`0.0` difference). Yet PyPhi returned **`+0.408019` bits (irreducible)** for `{F1, F2}` in state `(1,0,0,0)` and **`-0.413267` bits (reducible)** in the exact mirror state `(0,1,0,0)`. Both states tie on intrinsic information, and PyPhi silently picks the first tied state in index order regardless of how the firms are numbered.

Alongside that bug, our audit logged **1,000 spurious edges** invented by `ExplicitTPM.infer_cm()` after lossless state-by-state matrix conversion, **3,934** negative `sia.phi` calls (11.4% of all runs), **601** silent tie-drops in `maximal_complex()`, a **13.7×–25.5× slowdown** when `cm=None` is passed, and a `ValueError` crash in `ExplicitTPM.conditionally_independent()` on 2D state-by-node TPMs. All six issues are documented with minimal reproducers in `results/pyphi_audit.json`.

*Full code, data, and reproduction check: `org_frontier/studies/algorithmic_collusion_pricing_n4/`.*
