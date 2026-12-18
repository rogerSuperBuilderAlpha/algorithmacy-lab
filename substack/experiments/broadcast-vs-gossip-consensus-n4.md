# Centralized Broadcasting Reaches 100% Consensus While Destroying Whole-System Integration

*Study: [`studies/broadcast_vs_gossip_consensus_n4/`](../../studies/broadcast_vs_gossip_consensus_n4/) | Exact IIT 4.0 (`n = 4`, 128 networks, 22,335 `sia()` calls)*

Organizations often judge a coordination system by one metric: **do people end up on the same page?** By that standard, a centralized algorithmic broadcaster—one hub pushing updates out to three human or oversight peers—looks indistinguishable from a peer-to-peer gossip network. Under noiseless majority or weighted-copy rules, both converge to **100.00% consensus**.

Using exact Integrated Information Theory (IIT 4.0 via PyPhi), we tested whether those two ways of reaching agreement produce the same kind of collective system. They do not.

## 1. Identical Consensus, Zero Integration

When a central broadcaster `A` pushes to `{H1, H2, O}` with no return feedback (`r = 0.0`), whole-system integrated information `Phi_4` is **exactly `0.000000`** across all four logic rules (`MAJORITY`, `COPY_WEIGHTED`, `OR`, `XOR`) and all three noise levels (`eps = 0.0, 0.05, 0.15`)—even while hitting **100.00% absorbing consensus** at `eps = 0.0`.

By contrast, decentralized peer-to-peer gossip topologies that reach the exact same 100.00% consensus sustain real whole-system integration:
- Under `COPY_WEIGHTED` at `eps = 0.0`, a simple 4-edge directed gossip ring reaches **`Phi_4 = 0.731822` bits** at 100% consensus, compared to `0.000000` for pure broadcast and just `0.016721` even for full-feedback broadcast (`r = 1.0`).
- Pooled across all rules and noise levels, peer-to-peer gossip averages **`0.340417` bits**—**`3.06x`** higher than broadcast with feedback (`0.111338` bits).
- Even when we match the exact number of cross-edges (**6 cross-edges**), decentralized `gossip_asymmetric` (`0.423856` bits) beats full-feedback `broadcast_r1.00` (`0.226639` bits) by **`1.87x`**.

## 2. Under Majority Voting, Feedback Never Fixes a Broadcaster

We pre-registered a hypothesis (H3) that adding enough return feedback `r` into the broadcaster would eventually restore whole-system integration for every rule. That prediction **failed**.

- For `COPY_WEIGHTED`, `OR`, and `XOR`, integration rises monotonically with feedback `r`, requiring `r = 0.50` to `0.75` to reach half of full-feedback `Phi_4` (with `XOR` jumping `3.79x` between `r = 0.35` and `r = 0.50`).
- **For `MAJORITY`, whole-system `Phi_4` stays `0.000000` at every single feedback level from `r = 0.00` to `r = 1.00`.** Because a 3-follower majority vote only needs two followers to set `A`'s next state, the third follower is always causally redundant across the whole-system cut. The system fractures into hub-anchored sub-complexes that include broadcaster `A` **`+31.38 pp`** more often than human peers (vs. **`0.00 pp`** skew in a bidirectional gossip ring).

## 3. Why Random Pairwise Gossip Also Fails Under Noise

A second pre-registered prediction (H6) also failed—and taught us something sharper. We expected random pairwise gossip (`gossip_pairwise`) to beat a static bidirectional ring (`gossip_ring`) at high noise (`eps = 0.15`). Instead, the static ring beat random pairwise gossip by **`17.48x`** (`0.281383` vs. `0.016101` bits) across all four rules. Randomizing partners at every step averages out each link's causal specificity: consensus stays high (`62.5%` mean), but intrinsic causal integration collapses.

## Bottom Line

Consensus accuracy cannot tell you whether a group is genuinely integrated or merely synchronized by a central pipe. Pure broadcast produces agreement with zero whole-system integration; majority feedback into a hub still leaves the whole system fragmented and skewed toward the hub; and overly randomized gossip dilutes causal specificity. Structured, local peer-to-peer loops—even a sparse 4-edge directed ring—consistently out-integrate centralized broadcast.
