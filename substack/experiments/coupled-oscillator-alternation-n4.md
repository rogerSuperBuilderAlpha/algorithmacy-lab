# Turn-taking oscillators beat lockstep on system integration, lose on internal structure, and expose a new PyPhi symmetry bug

*Study: [`studies/coupled_oscillator_alternation_n4/`](../../studies/coupled_oscillator_alternation_n4/)*

Does a group that takes turns—alternating and pushing back—integrate more information than a group that moves in lockstep?

We tested this directly on a four-node coordination ring (`H1 → A → H2 → O → H1`) using exact Integrated Information Theory 4.0 (`pyphi.new_big_phi.sia()` and `phi_structure()`). Across **162 networks** (`28,512` exact `sia()` calls) and **48 networks** of full cause-effect structure (`702` exact `phi_structure()` evaluations), we compared three alternating/inverting rules (`NOT`, `XOR`, `XNOR`) against three synchronous lockstep rules (`COPY`, `MAJ`, `AND`) across bidirectional cross-coupling (`b ∈ {0, 0.5, 1}`), self-inertia (`m ∈ {0, 0.25, 0.5}`), and channel noise (`eps ∈ {0, 0.05, 0.15}`).

Only **1 of our 6 pre-registered hypotheses (H3)** survived intact, while the 5 refutations uncovered three sharper lessons.

## 1. Whole-system `Φ` and internal Φ-structure pull in opposite directions

Averaged across all 162 networks, alternating rules did beat lockstep on full-system `Φ_4` (`0.213731` vs. `0.182312` bits, `+17.2%`, below our pre-registered `1.25×` bar for H1) and showed lower state-to-state variability (`CV = 2.2377` vs. `2.5242` at `eps = 0.05`, supporting H3).

But the surprise came when we opened the hood and counted distinctions (`|D|`) and relations (`|R|`):

- **Pure 1-input rings (`NOT` and `COPY` at `b = 0, m = 0, eps = 0.05`)** hit the highest whole-system integration in the study: **`1.508465` bits** (`2.000000` bits without noise), uniform across every state (`CV = 0.0000`). Yet their internal Φ-structure is bare-bones: just **`4.00` distinctions** and **`1.00` relation** (`big_phi = 4.3985`).
- **Synchronous majority (`MAJ` at `b = 0.5, m = 0, eps = 0.05`)** has `13.7×` lower whole-system `Φ_4` (`0.109681` bits), yet builds an explosion of **`876.13` relations** (`|D| = 5.00`, `big_phi = 98.4406`). Across the `eps = 0.05` slice, `MAJ` pulled lockstep (`|D| = 4.97`, `|R| = 207.74`) ahead of alternation (`|D| = 4.87`, `|R| = 178.32`), refuting H4.
- **Unidirectional `XOR`/`XNOR` (`b = 0, m = 0, eps = 0.05`)** found the middle ground: strong whole-system integration (`0.455427` bits) paired with rich internal structure (`|D| = 6.00`, `|R| = 241.81 / 240.38`).

High whole-system `Φ` does not guarantee a rich internal cause-effect web, and a massive web of relations does not guarantee a tightly bound whole.

## 2. Adding reverse links breaks parity oscillators on an even ring

We expected bidirectional coupling (`b = 0 → 1`) to boost multi-input parity rules (`XOR`, `XNOR`) just like `MAJ` (H5). Instead, `MAJ` surged **+415%** (`0.070701 → 0.364185` bits) and `AND` rose **+93%** (`0.094279 → 0.182093`), while `XOR` and `XNOR` **collapsed by 74.7%** (`0.455427 → 0.115111` bits) and dropped from `6.00` distinctions down to `1.00`.

Why? On a 4-node ring without self-inertia, connecting each node to its two neighbors (`u` and `v`) splits the ring into a bipartite graph (`{H1, H2}` talking only to `{A, O}`). Parity rules decouple across those two halves; `MAJ(u, v, s)` stays bound because its three-way vote includes each node's own state.

## 3. A genuine gauge symmetry—and a brand-new PyPhi 4.0 bug

On a 4-node ring, an inverting ring (`NOT`) and a copying ring (`COPY`) are mathematically identical after relabeling `0 ↔ 1` on alternating nodes (`A` and `O`). Adding self-inertia (`m = 0.25`) does not change their average `Φ_4` (`0.584351` bits for both, differing by `1.9e-16`); it only rotates *which* states peak—alternating states `0101/1010` for `NOT` (`0.623790` vs. `0.499398`) and uniform states `0000/1111` for `COPY`.

That exact symmetry turned into an unexpected software detector. At `b = 0, m = 0.50, eps = 0.05`, `NOT` and `COPY` are still mathematically identical to `1.11e-16`. Yet PyPhi 4.0 returned **`0.092697` bits for `NOT` vs. `0.070701` bits for `COPY`**—a **23.73% discrepancy** across `8/16` states (up to `0.175963` bits on a single state). Tracing the code pinned the bug to `pyphi/new_big_phi/__init__.py:370`: when two maximal cause/effect states tie, PyPhi breaks the tie by state-label order and evaluates partitions only against that one winner, so simply renaming `0 ↔ 1` on two nodes changes clamped `Φ`.

Every number in this post reproduces from `studies/coupled_oscillator_alternation_n4/run_study.py` (controls C1–C3 all pass; `0/77` PyPhi files modified).
