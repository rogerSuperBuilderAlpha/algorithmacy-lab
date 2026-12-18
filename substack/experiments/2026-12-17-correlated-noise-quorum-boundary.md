# Mapping where shared reading errors bind a whole committee — and where a unique heavy voter loses control

In our last experiment ([`weighted_quorum_correlated_noise`](../../org_frontier/studies/weighted_quorum_correlated_noise/)), we found the first crack in a rule that had held across every independent-noise quorum we had tested. Under independent reading errors, an interior voting rule never puts the whole group into the winning core; only unanimous AND and single-veto OR do. Yet at one high-noise, high-correlation point (`η = 0.40, ρ = 0.75`), two four-voter committees broke that rule: `1111q2` (2-of-4) made the full five-node group `SP1P2P3P4` the unique winning core, and `2211q3` tied the full group with six smaller subsets.

Was that a one-point curiosity, or a real phase of the system? To find out, we locked six hypotheses in advance and mapped all 10 interior three- and four-voter weighted-quorum rules across a high-noise, high-correlation grid—264 exact IIT 4.0 systems in all ([`org_frontier/studies/correlated_noise_quorum_boundary/`](../../org_frontier/studies/correlated_noise_quorum_boundary/)).

## It is a broad diagonal phase island, not a single point

We expected full-group binding to stay confined to very high noise (`η ≥ 0.30`) and correlation strictly above `ρ = 0.50`, and we expected `2211q3` to stay trapped in ties everywhere. Both predictions were refuted:

- **Both `1111q2` and `2211q3` bind the full group across more than half the fine grid.** On our 48-point grid (`η ∈ [0.20, 0.45]`, `ρ ∈ [0.50, 0.95]`), `1111q2` puts `SP1P2P3P4` in the winning core in **27 of 48 cells** (unique in 16, peaking at `Φ = 0.041171`), and `2211q3` does so in **29 of 48 cells** (peaking at `Φ = 0.045495`).
- **They share the exact same diagonal onset.** Even at modest error rate `η = 0.20`, full-group binding switches on at `ρ = 0.90`; as `η` rises (`0.25, 0.30, 0.35, 0.40, 0.45`), the onset drops steadily (`ρ = 0.85, 0.80, 0.75, 0.60, 0.50`).
- **`2211q3` also achieves a unique full-group core.** Along the lower-`ρ` edge of the island, `2211q3` makes `SP1P2P3P4` the *unique* winning core in **6 of its 29 breaking cells**—most strongly at `(0.40, 0.70)`, where the full group scores `0.045495` against `0.023170` for the next-best subset.

## Two regimes separated by a narrow coalition notch

Inspecting the minimum information partitions reveals why the island has two zones:

1. **The unique-core ridge.** Just above onset, the full five-node system breaks apart into four or five pieces under its minimum cut, giving a higher `Φ` (`0.031–0.045`) than any smaller subset can match.
2. **The all-subsets tie plateau.** Closer to `ρ = 1.0`, both the full group and every smaller subset containing the hub fall onto a simpler two-part cut with identical `Φ`, producing a 15-way tie on `1111q2` and a 7-way tie on `2211q3`.
3. **The notch on `1111q2`.** At `(0.35, 0.90)` and `(0.40, 0.85)`, the five-node system drops to the two-part cut slightly before the four-node subsets do, opening a narrow two-cell gap where four-node coalitions (`SP1P2P3`, etc.) briefly outscore the full group.

## One more surprise: a unique heavy voter loses its lock

Across every earlier run, any committee with a single heaviest voter kept the winning core locked on the hub-plus-leader pair `SP1`. That held on 107 of 108 unique-leader cells here—except **`3221q4` at `η = 0.45, ρ = 0.50`**, where the four-node coalition `SP1P2P3` (`Φ = 0.038169`) displaced `SP1` as the unique winning core. Self-dual rules (`111q2` and `2111q3`), by contrast, stayed 100% immune everywhere.

## What held without a single exception

Three structural laws held 100% across all 264 cells:

- **One disagreement state drives every break.** All **56 / 56** full-group breaking cells occur exclusively on state `10000` (hub says 1 while all four voters sit at 0).
- **Zero tie sensitivity.** Checking every tied maximal intrinsic-information cause-and-effect state across all 56 breaking cells (176 evaluations, up to 6 tied cause states) gave a maximum spread of `2.78 × 10⁻¹⁷`—exact invariance.
- **Complete state-space separation from negative `Φ`.** Negative per-state `whole_phi` appeared in 191 of 264 cells (and 56 of 56 breaking cells), but *only* on the `P_all = 1` states (`01111, 11111` at `n = 4`; `0111, 1111` at `n = 3`)—never on the `10000` breaking state—and in 91.2% of non-breaking non-self-dual cells as well.

Full data, code, and the PyPhi upstream audit (including how `maximal_complex()` silently masks the 7-way tie on `2211q3` as a single full-group complex) live in [`org_frontier/studies/correlated_noise_quorum_boundary/`](../../org_frontier/studies/correlated_noise_quorum_boundary/).
