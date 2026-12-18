# Does User-Centric Streaming Payout Bring the Artist Back Into the Loop?

*Study: [`org_frontier/studies/algorithmic_music_royalty_streaming_n4/`](../../org_frontier/studies/algorithmic_music_royalty_streaming_n4/)*

Streaming music platforms sit between four actors: the **Recording Artist (`R`)**, the **Listener (`L`)**, the **Playlist Algorithm (`P`)**, and the **Royalty Pool Clearinghouse (`G`)**. Two policy debates dominate the industry: how much discovery is handed over to algorithmic playlists (`p`), and whether replacing the pro-rata royalty pool with user-centric direct patronage (`u`) puts artists back at the center of the system.

We modeled this 4-node system with exact Integrated Information Theory (IIT 4.0) using pinned PyPhi (`b78d0e342`), running **150 systems** and **28,700 exact `sia` evaluations** across three coordination rules (`XOR`, `AND`, and unbiased soft majority `MAJ`), noise sweeps from `eps = 0.01` to `0.50`, deterministic `eps = 0.0` anchors, and three controls (all passing).

## 1. Under pro-rata pooling, algorithmic playlisting expels the artist before it even reaches 100%

When royalties are settled through a pro-rata pool (`u = 0.0`), turning up algorithmic playlisting `p` pushes the recording artist `R` completely out of the winning complex. At full playlisting (`p = 1.0`), `R` has `0.0%` inclusion across all three rules—the platform's own sub-complexes (`{P, G}`, `{L, P}`, or `{L, P, G}`) win `100%` of positive states (**H1 supported**).

More surprisingly, you do not have to reach `p = 1.0` for total artist expulsion. At `p = 0.75` and `u = 0.0`, `R` inclusion has already dropped to **`0.0%` in all three rules** (`XOR`, `AND`, and `MAJ`).

## 2. User-centric patronage works—or fails completely—depending on the coordination rule

Before running the experiment, we predicted (**H2**) that turning on user-centric direct patronage at full algorithmic playlisting (`p = 1.0, u = 1.0`) would bring `R` back above `50%` inclusion in at least two rules, without making the full 4-node system `{R, L, P, G}` the majority unique winner.

That hypothesis was **refuted in both directions**:

- **Under `XOR` (synergistic coordination):** `R` inclusion jumps from `0.0%` to **`100.0%`**, and the full 4-node system `{R, L, P, G}` becomes the **unique winning complex on `16/16` (`100.0%`) states**.
- **Under `AND` (conjunctive coordination):** `R` inclusion rises only to **`30.0%`** (`3/10` positive states, all `3` unique 4-node wins), while the listener–playlist dyad `{L, P}` still wins `6/10` states.
- **Under `MAJ` (additive soft majority):** `R` inclusion stays at **`0.0%` across every patronage level `u ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`**. At `(p = 1.0, u = 1.0)`, `{L, P}` wins `16/16` states.

The takeaway is direct: switching a streaming service from pro-rata pooling to user-centric payouts is not a guaranteed structural fix if discovery remains 100% algorithmic. When curation and settlement are purely additive (`MAJ`), the listener–playlist feedback loop still locks out the artist. Only when the artist's signal is genuinely non-redundant (`XOR`, and partially `AND`) does user-centric payout re-integrate all four actors.

## 3. Without algorithmic playlisting, user-centric patronage collapses cleanly to the artist–listener dyad

At `(p = 0.0, u = 1.0)`—organic discovery plus direct listener patronage—both the playlist algorithm `P` and the clearinghouse `G` drop to `0.0%` inclusion across all three rules, and the direct artist–listener dyad `{R, L}` is the unique winning complex on `16/16` (`100.0%`) states in `AND`, `XOR`, and `MAJ` (**H3 supported**).

## 4. Rule ordering, noise decay, and PyPhi 4.0 audit

- **Rule ordering (H4 supported):** Main-grid mean clamped `Φ_4` strictly ordered `XOR (0.228496)` > `AND (0.034695)` > `MAJ (0.021137)` bits.
- **Noise decay (H5 supported):** Mean clamped `Φ_4` decreased monotonically across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` for every rule and collapsed to `0.0` at `eps = 0.50`.
- **PyPhi 4.0 upstream audit (H6 supported):** Running this study reproduced **8 upstream PyPhi 4.0 issues** (logged in `results/pyphi_audit.json`), including `sbn2sbs -> sbs2sbn` round-trip drift injecting `512` false edges across `74/75` networks in `ExplicitTPM.infer_cm()`, `25.72x` slowdowns and `0.1227`-bit drift from `cm=None`, `17.44x` slowdowns from `1e-12` ghost edges, `NullPhiStructure` missing `.node_indices` on `14/240` `maximal_complex()` calls, and `6/178` relabeling winner flips in `maximal_complex()`.
