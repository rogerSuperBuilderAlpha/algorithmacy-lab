# Adding an Oversight Board to Automated Content Moderation Restores the Human Moderator—Not Always the Creator

*Plain-language report for [`org_frontier/studies/algorithmic_social_content_moderation_appeals_n4/`](../../org_frontier/studies/algorithmic_social_content_moderation_appeals_n4/). Every number below comes directly from `results/summary.json` and `results/pyphi_audit.json` (111 networks, 19,536 exact IIT 4.0 `sia()` calls, plus 1,424 control calls).*

---

When a social platform hands content takedowns to an automated classifier, the standard governance fix is to bolt on an independent oversight board with binding reversal power. If a creator appeals a bad takedown, the board can overrule the classifier and order a human moderator to restore the post.

Does that actually pull the creator back into the platform's causal coordination loop?

We tested this directly using exact Integrated Information Theory (IIT 4.0) via PyPhi on a four-actor moderation system:

- **Creator (`C`)** — publishes content, experiences takedowns, and files appeals.
- **Human Moderator (`M`)** — coordinates directly with creators and implements oversight rulings.
- **Automated Classifier (`A`)** — runs automated takedowns (weight `a`) and exchanges policy telemetry with the board.
- **Independent Oversight Board (`B`)** — audits takedowns and issues binding reversals (weight `r`).

We swept automated takedown weight `a` and oversight reversal weight `r` across `{0.0, 0.25, 0.5, 0.75, 1.0}` under three coordination rules (`AND`, `XOR`, `MAJ`) at `eps = 0.05` (75 main cells), plus a noise sweep (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`) and deterministic corners (`eps = 0.0`). All three controls passed: decoupled null network (`176/176` exact zeros), node-relabeling invariance (`0/96` clamped mismatches), and `eps = 0.50` noise-floor collapse (`1,056/1,056` exact zeros).

## 1. Without oversight reversal, automation expels both creator and moderator—starting at `a = 0.50`

At `(a = 0.0, r = 0.0)` (pure community moderation), the Creator and Human Moderator form the unique winning complex `{C, M}` in `16/16` (`100%`) of states across all three rules, with `A = B = 0%`.

Turn up automated takedowns without oversight reversal (`r = 0.0`), and the system snaps cleanly: at `a = 0.25`, `{C, M}` still holds `100%`, but by `a = 0.50`—and all the way to `a = 1.0`—the automated classifier and board `{A, B}` uniquely win `16/16` (`100%`) of states across `AND`, `XOR`, and `MAJ`. Both the Creator (`0.0%`) and the Human Moderator (`0.0%`) are completely expelled from the winning complex (**H1 supported**). Even though the classifier still acts on the creator one-way, one-way enforcement carries zero bidirectional integration.

## 2. Full oversight reversal restores the human moderator, but leaves the creator sidelined under `AND` and `MAJ`

We pre-registered the expectation (**H2**) that turning on full binding oversight reversal at `(a = 1.0, r = 1.0)` would restore both the Creator and Human Moderator to at least `50%` inclusion across all three rules. **That hypothesis was refuted.**

At `(a = 1.0, r = 1.0)` (`eps = 0.05`):

- **`XOR` (synergistic rule):** All four actors bind into a unique `{C, M, A, B}` complex in `8/8` (`100.0%`) positive states, with `mean Phi_4 = 0.436225` bits and `C = 100.0%`, `M = 100.0%`.
- **`AND` (consensus rule):** The Human Moderator recovers strongly to `M = 84.62%` (`11/13` positive states, `mean Phi_4 = 0.086841` bits), **but the Creator recovers to only `38.46%` (`5/13`)**, and unique 4-node `{C, M, A, B}` wins are `0/13` (`0.0%`). Instead, the system fractures into `{M, A}` (6 states), `{C, M, B}` (5 states), and `{A, B}` (2 states).
- **`MAJ` (majority/averaging rule):** The Human Moderator recovers to `M = 75.00%` (`12/16`, `mean Phi_4 = 0.018955` bits), **but the Creator reaches only `25.00%` (`4/16`)**, with `0/16` (`0.0%`) unique 4-node wins (splitting `8 {M, A}`, `4 {C, M, B}`, `4 {A, B}`).

The same pattern refuted **H3** at `(a = 0.0, r = 1.0)`: even with zero automation, adding an oversight board creates a `100%` unique 3-actor `{C, M, B}` triad only under `XOR` (`16/16`), while `AND` (`0/12`) and `MAJ` (`0/16`) split into `{M, B}` and `{C, M}` dyads.

Across the full 75-cell grid, mean clamped `Phi_4` strictly ordered `XOR (0.041096) > AND (0.018214) > MAJ (0.009105)` bits (**H4 supported**), and all six noise curves decayed monotonically to `0.000000` at `eps = 0.50` (**H5 supported**).

## 3. What this means for platform governance

Formal appeal rights do not automatically re-integrate the person being moderated. Under conservative consensus (`AND`) or averaging (`MAJ`) rules, an oversight board primarily rebuilds the internal governance loop between the **human moderator, classifier, and board** (`M >= 75%`), while the creator remains peripheral (`25%–38%`). Re-integrating the creator into a unified four-actor system requires genuine sensitivity to disagreement between automated signals and human appeals—the exact property that separates `XOR` from `AND` and `MAJ`.

## 4. Upstream PyPhi 4.0 Audit (6/8 probes reproduced)

Following our standing lab rule (**H6 supported**), we logged six concrete upstream PyPhi 4.0 (`b78d0e342`) defects in `results/pyphi_audit.json`:
1. `2,055` negative raw `sia.phi` calls in the main grid (min `-0.663306` bits) and `40/96` raw relabeling asymmetries up to `0.474716` bits (`pyphi/new_big_phi/__init__.py:297-413`).
2. `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) mutating `75/75` networks in `ExplicitTPM.infer_cm()` (`495` false edges; `pyphi/convert.py:218-391`, `pyphi/tpm.py:478-488`).
3. `Network(tpm, cm=None)` causing a `17.76x` slowdown and `0.394479`-bit raw drift on sparse anchor `(1.0, 0.0)` `AND` (`pyphi/network.py:58-92`).
4. `NullPhiStructure` missing `.node_indices` on `16/16` zero-`Phi` states (`pyphi/new_big_phi/__init__.py:519-526`).
5. `ExplicitTPM.conditionally_independent()` raising `ValueError` on 2D state-by-node TPMs (`pyphi/tpm.py:329-347`).
6. `StateUnreachableError` doubling its message string across pickle round-trips (`pyphi/exceptions.py:13-19`).
