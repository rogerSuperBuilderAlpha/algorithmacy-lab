# ergodic_n4_cycles — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_phi_fixed_points` (PR #1463) found that Φ barely predicts a form's number of fixed points
(ρ +0.0282 [−0.0080, +0.0627]) and that holding fixed points constant makes Φ's link to attractor count
*stronger* (+0.1486 → +0.1840), while negative two-way feedback pairs (F9) predict fixed points at ρ −0.1667.
So Φ's link to attractor count should come from **cycles** (attractors of length ≥ 2). This study splits each
triadic form's attractors into fixed points and cycles and asks: (1) does Φ track cycle measures? (2) does
controlling for the number of cycles remove Φ's link to attractor count and basin entropy? (3) do F9 or longer
negative feedback loops predict cycles better than Φ does? Cheap follow-up: (4) do longer feedback loops predict
fixed points better than F9 did?

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms: all triadic rows of `results/seed71_stream.csv` (877) and
`results/seed89_stream.csv` (2,110), copied unchanged from #1463. Triadic = Φ > 1e-6. Family as in
#1432–#1463 (node j reads the other three in index order; rule = 3-input truth table = the spec). Everything
new is computed from the spec alone with `find_attractors(next_map(...))` (16-state synchronous map). For an
attractor a, L_a is its cycle length and p_a = |basin(a)| / 16 (the basin includes the cycle states).

## Cycle measures (fixed here)

- **C1 n_cycles** — number of attractors with L_a ≥ 2. Attractor count = F6 n_fixed_points + C1 exactly
  (checked for all forms). Defined for all 2,987 forms.
- **C2 cycle_entropy_share** — Σ over cycle attractors of (−p_a log2 p_a) / basin entropy H. Defined only when
  H > 0 (forms with one attractor have H = 0 and are excluded from C2 analyses; n is reported).
- **C3 mean_cycle_length** — mean L_a over the cycle attractors of a form. Defined only for forms with at
  least one cycle (n reported).
- **C4 cycle_basin_mass** — Σ over cycle attractors of p_a (share of the 16 states that flow to a cycle).
  Defined for all forms. Reported as a supplement; no hypothesis.

## Rule features (all from the four truth tables; definitions of F2, F3, F4, F7–F10 unchanged from #1461, #1463)

F2 n_canalizing, F3 mean_bias, F4 net_sensitivity, F7 n_unate_nodes, F8 n_mutual_pairs,
F9 n_negative_mutual_pairs, F10 mean_density. **New feedback-loop features:** an essential edge "node a is
read by node b" has a sign (positive / negative / mixed) exactly as defined in #1463. A *loop* is a directed
cycle in the graph of essential edges (a → b means b reads a); it is *signed* if none of its edges is mixed,
and its sign is the product of its edge signs. Directed 2-loops are the unordered mutual pairs (F9 counts the
negative ones); directed 3-loops and 4-loops are counted once each (3 nodes × 2 orientations, 6 four-node
orders).
- **F11 n_negative_3loops** — signed directed 3-loops with sign −1.
- **F12 n_negative_4loops** — signed directed 4-loops with sign −1.
- **F13 n_negative_loops** = F9 + F11 + F12 (all lengths).
- **F14 n_positive_loops** — signed loops of length 2, 3 or 4 with sign +1.

**Feedback set FB** = {F9, F11, F12, F13, F14}. **Extended set E** = {F2, F3, F4, F7, F8, F9, F10, F11, F12,
F13, F14}. A feature with sd 0 in the analysed set is excluded and disclosed. For joint partials ("all
features") F13 is left out because it is the exact sum F9 + F11 + F12.

## Statistics

- ρ = Spearman (ties averaged). One bootstrap per analysed set: 2,000 resamples of its forms with replacement
  (numpy seed 11); every quantity below is recomputed inside each resample; percentile 95% intervals.
- **Comparison statistic** for a cycle target T: Δ_FB = ρ(Φ, T) − max over FB of |ρ(F, T)|; Δ_E likewise over E.
  The best feature is re-selected inside every resample. **Δ > 0 means Φ predicts T better.**
- **Does Φ add beyond features?** partial ρ(Φ, T | best of FB), best re-selected per resample.
- **Mediation (full pool).** partial ρ(Φ, M | C1) for M = count and M = entropy, by the same formula as #1463;
  share removed = 1 − partial / ρ(Φ, M).
- **Follow-up (full pool).** B = max over {F11, F12, F13, F14} of |ρ(F, F6)|, re-selected per resample;
  Δ_long = B − |ρ(F9, F6)|.
- Analysed sets: full pool (n = 2,987) for C1, C4, mediation and the F6 follow-up; the cycle-bearing forms for
  C3; the forms with H > 0 for C2.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row
  of each stream (2 rows).
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; recomputed attractor count and basin entropy equal the
  CSV for all 2,987; F6 + C1 = attractor count for all forms.
- #1463 values on the pool: ρ(Φ, entropy) 0.1017, ρ(Φ, count) 0.1486, ρ(Φ, F6) 0.0282, ρ(F9, F6) −0.1667,
  partial ρ(Φ, count | F6) 0.1840, partial ρ(Φ, entropy | F6) 0.1060.

## Predicted values (nothing has been computed on cycles or on F11–F14)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| ρ(Φ, C1) | 0.15 | [0.11, 0.19] |
| ρ(Φ, C1) − ρ(Φ, F6) (paired) | 0.12 | [0.07, 0.17] |
| ρ(Φ, C3) | 0.10 | [0.05, 0.15] |
| ρ(Φ, C2) | 0.10 | [0.04, 0.16] |
| partial ρ(Φ, count \| C1) | 0.07 | [0.03, 0.11] |
| share removed, count | 0.50 | [0.25, 0.75] |
| max over FB of `|ρ(F, C1)|` | 0.20 | [0.14, 0.26] |
| Δ_FB for C1 | −0.05 | [−0.12, +0.02] |
| Δ_E for C1 | −0.10 | [−0.17, −0.03] |
| partial ρ(Φ, C1 \| best of FB) | 0.08 | [0.03, 0.13] |
| Δ_long (F6 follow-up) | 0.00 | [−0.04, +0.04] |

Basis: count = F6 + C1 and Φ is unrelated to F6, so Φ's link to count has to run through C1; with
ρ(C1, count) around 0.6 a partial near half of the raw link is expected. Negative loops are the textbook source
of oscillation, but two-way loops are most of what exists among four nodes, so I expect F13 and F9 to be close.
These are guesses.

## Hypotheses

- **H1.** ρ(Φ, C1) has a 95% interval lower bound > 0.
- **H2.** Φ tracks cycles more than fixed points: the paired difference ρ(Φ, C1) − ρ(Φ, F6) has a lower bound > 0.
- **H3.** ρ(Φ, C3) (mean cycle length, cycle-bearing forms) has a lower bound > 0.
- **H4.** ρ(Φ, C2) (cycle entropy share, forms with H > 0) has a lower bound > 0.
- **H5.** Controlling for cycles removes part of Φ's link to count: share removed is in [0.30, 0.70] (point).
- **H6.** The removal is not complete: partial ρ(Φ, count | C1) has a lower bound > 0.
- **H7.** FB features beat Φ for C1: Δ_FB interval upper bound < 0. *(Predicted to fail: the predicted interval
  straddles 0.)*
- **H8.** The extended set beats Φ for C1: Δ_E interval upper bound < 0.
- **H9.** The best FB feature for C1 in the full pool is a longer-loop feature (F11, F12 or F13), not F9 alone.
- **H10.** Longer loops do not beat F9 for fixed points: Δ_long interval includes 0.
- **H11.** Φ adds beyond FB for C1: partial ρ(Φ, C1 | best of FB) has a lower bound > 0.

## Verdict rules

- Per cycle target (C1, C2, C3) and set (FB, E): `PHI_BEATS_FEATURES` if Δ lower bound > 0;
  `FEATURES_BEAT_PHI` if Δ upper bound < 0; else `TIE_UNRESOLVED`.
- Source of Φ's link to count: `LINK_FROM_CYCLES` if the partial ρ(Φ, count | C1) interval includes 0;
  `LINK_PARTLY_FROM_CYCLES` if its lower bound > 0 and its point is below ρ(Φ, count); else
  `LINK_NOT_FROM_CYCLES`.

## Prediction

H1–H6, H8–H11 hold; H7 fails. Calls: C1 FB `TIE_UNRESOLVED`; C1 E `FEATURES_BEAT_PHI`;
`LINK_PARTLY_FROM_CYCLES`.
