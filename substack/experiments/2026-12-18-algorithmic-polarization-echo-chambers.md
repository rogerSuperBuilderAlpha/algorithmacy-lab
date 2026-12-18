# Why even a bridge-building feed cannot hold a polarized public sphere together

*Every number in this post comes from exact Integrated Information Theory (IIT 4.0) runs in [`org_frontier/studies/epistemic_echo_chamber_polarization_n5/`](../../org_frontier/studies/epistemic_echo_chamber_polarization_n5/).*

When people argue about social media polarization, the standard diagnosis is simple: engagement-maximizing feeds split society into echo chambers, so if we replace them with a bridge-building feed—something like Community Notes, which requires agreement from both sides before amplifying a post—the shared public sphere will heal.

We tested that claim directly in an exact 5-node coordination model: two Left-bloc users (`L1, L2`), two Right-bloc users (`R1, R2`), and one shared algorithmic feed (`F`). We swept two dials across 84 configurations (69,888 exact PyPhi 4.0 `sia()` evaluations):

- **Homophily (`h ∈ [0, 1]`):** how much users attend to their own bloc peer versus the opposite bloc.
- **Feed mediation (`f ∈ [0, 1]`):** how much users rely on the algorithmic feed `F` versus direct peer-to-peer contact.

We tested four symmetric feed rules:
1. **`Engagement_Amplifier`** — amplifies unilateral partisan mobilization (fires when one bloc is unanimous and the other dissents).
2. **`Consensus_Bridge`** — Community-Notes style bridging (fires only when at least one Left user *and* at least one Right user endorse `1`).
3. **`Majority_Feed`** — global majority across all four users.
4. **`Contrarian_XOR_Feed`** — cross-cutting parity provocation where every single user can flip the feed in every state.

### What we expected—and what actually happened

Five of our six pre-registered hypotheses held, and the one that failed turned out to be the sharpest lesson in the whole study.

1. **High homophily fractures the public sphere into echo chambers and partisan feed-blocs (H1, H6 supported).** Under `Engagement_Amplifier` at `h = 1.0` and moderate feed weight (`f = 0.25, 0.50`), disjoint echo-chamber dyads (`{L1, L2}`, `{R1, R2}`) and 3-node partisan bloc-plus-feed complexes (`{L1, L2, F}`, `{R1, R2, F}`) capture **93.75%** of positive states, while the 5-node public sphere (`WHOLE_5`) wins **0.0%**. At `f = 0.50, 0.75`, the 3-node partisan bloc-plus-feed complex is positive on **51.56%** of states and integrates **24.28×** more strongly than `WHOLE_5` (`0.097233` vs `0.004004` bits).

2. **Bridge-building did *not* beat engagement amplification under high homophily (H3 refuted).** Across mediated high-homophily settings (`h ∈ {0.75, 1.0}`, `f ∈ {0.25, 0.50, 0.75}`), `Consensus_Bridge` actually scored slightly *lower* on whole-sphere integration than `Engagement_Amplifier` (`0.005545` vs `0.005732` bits), and **both** won `WHOLE_5` exclusion on **0.0%** of states. In fact, across all 84 configurations, **none of the three standard feeds (`Engagement_Amplifier`, `Consensus_Bridge`, `Majority_Feed`) ever won `WHOLE_5` exclusion in a single state.**

   Why? Because `Consensus_Bridge` uses an `OR` inside each bloc (`AND(OR(L1, L2), OR(R1, R2))`). Once one Left user endorses a post, the second Left user is redundant to the feed. That redundancy makes the 5-node sphere easy to cut apart, so the tightest real coordination remains inside the 2-node echo chambers (`38.28%` pooled share) or 3-node bloc-plus-feed groups (`11.10%` pooled share).

3. **Only cross-cutting pivotality (`Contrarian_XOR_Feed`) ever integrates the whole public sphere (H2 supported).** Pooled across mediated configs, `Contrarian_XOR_Feed` reached `0.016810` bits of `WHOLE_5` integration (peaking at `0.832209` bits at `h = 0.0, f = 0.25`)—**3.49×** higher than `Majority_Feed` (`0.004822`), **3.30×** higher than `Consensus_Bridge` (`0.005089`), and **3.94×** higher than `Engagement_Amplifier` (`0.004262`). It was the only rule to win `WHOLE_5` exclusion (13 of its 16 mediated configs).

4. **Replacing direct human ties with pure algorithmic mediation collapses standard feeds into one-on-one spokes (H4 supported).** All **4 / 4** feed rules peaked in `WHOLE_5` integration at an intermediate feed weight (`f = 0.25` for Engagement, Bridge, and Majority; `f = 0.50` for Contrarian XOR), not at pure algorithmic mediation (`f = 1.0`). At `f = 1.0`, `Engagement_Amplifier`, `Consensus_Bridge`, and `Majority_Feed` all collapsed to `WHOLE_5 = 0.000000` bits and shattered into isolated user-plus-feed dyads (`80.0%`, `64.3%`, and `100.0%` win shares), whereas `Contrarian_XOR_Feed` kept `WHOLE_5` positive (`0.013745` bits) and won **100.0%** of positive states.

5. **Direct cross-bloc exposure kills echo chambers across every feed rule (H5 supported).** Lowering homophily from `h = 1.0` to `h = 0.0` at `f = 0.50` drove echo-chamber dyad wins from **75.0%–87.5%** straight down to **0.0%** for all four feed rules.

### The takeaway for platform design

Changing a feed from outrage amplification to monotone cross-bloc bridging is not enough to create an integrated public sphere when users remain homophilous or stop talking directly to one another. A shared public sphere holds together as a single irreducible system only when two things are true: people keep direct cross-bloc ties alive (`h < 1, f < 1`), and the shared feed makes every participant genuinely pivotal rather than redundant.
