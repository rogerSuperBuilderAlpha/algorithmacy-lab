# Every three- and four-voter weighted quorum under input noise: the heaviest voter takes the core, and the full group never binds

*Study:* [`org_frontier/studies/weighted_quorum_core_census/`](../../org_frontier/studies/weighted_quorum_core_census/)
*Thread:* O01 (weighted and noisy quorums)

Can giving some voters more weight than others let an interior quorum bind the whole group together?
We ran a complete exact IIT 4.0 census across every non-dummy monotone weighted-quorum rule for three
and four voters — all 12 distinct classes (4 equal-weight counting rules and 8 asymmetric weighted
rules) — at 9 input-noise rates from `η = 0` to `η = 0.5` (108 cases total).

## What held up

- **The full group never binds under any asymmetric weight.** Across all 72 asymmetric cases, the full
  group `{S, P1, ..., Pn}` never once reached the top-φ core (H1 supported). Only equal-weight
  unanimity or any-one rules (`OR3`/`AND3`, `ANY4`/`ALL4`) bind everyone.
- **Any nonzero reading noise breaks interior-zero whole-system Φ.** All 10 interior rules have zero
  whole-system Φ at `η = 0`, and all 8 asymmetric rules become strictly positive at every interior
  noise rate `η ∈ [0.05, 0.45]` (H2 supported).
- **A unique heaviest voter always captures the core.** In all 6 asymmetric rules with a single
  strictly heaviest voter (`211q2`, `2111q2`, `2111q3`, `3111q3`, `3211q3`, `3221q4`), the
  mediator-plus-leader dyad `{S, P1}` is the sole top-φ core at every interior noise rate from
  `0.05` to `0.45` — 42 for 42 (H3 supported).

## What surprised us (3 refutations)

- **Two-leader rules have richer tie transitions than expected (H4 refuted).** In `(2,2,1,1) q=2`,
  noise from `0.05` to `0.35` breaks a deterministic 3-way tie (`SP1`, `SP2`, `SP1P2` at `φ = 2`)
  in favor of the 3-node sub-core `{S, P1, P2}`, before high noise (`0.40–0.45`) collapses it back
  into the 3-way tie. In `(2,2,1,1) q=3`, low noise (`0.05–0.10`) ties even the light-voter pair
  `{S, P3, P4}` with the heavy dyads `{S, P1}` and `{S, P2}` at ratio `6.0`.
- **Weighted ratios do not always fall with noise or stay above `n + 1` (H5 refuted).** `(2,1,1,1) q=2`
  dips to ratio `4.8046` at `η = 0.40` (below the 4-voter counting ratio `5`), and the four-tier
  rule `(3,2,2,1) q=4` rises monotonically from `22.23` at `η = 0.05` to `33.27` at `η = 0.45`.
  The clean split is whether a rule already has a deterministic sub-core at `η = 0`.
- **High-noise negative per-state Φ appears in 3 asymmetric rules, not 4+ (H6 refuted).** `2111q2`,
  `2211q2`, and `3211q3` hit negative whole-system Φ in states `00000`/`10000` at `η = 0.40–0.45`
  (down to `-0.153450`), while neither self-dual rule (`MAJ3`, `2111q3`) ever does.
