# ergodic_complex_presence — hypotheses (fixed before computing)

**Question.** Two runs on 7 December 2026, on the 4,096 three-node forms where each node reads
the other two (no self-input), suggested one reading:

- `ergodic_core_components` (B4, PR #1360): the mediator's place in the major complex barely
  moved attractor count once a form had any complex (gap 0.0623); forms with no complex averaged
  1.0662 attractors vs 1.7268–1.7891 for forms with one. That split was post hoc.
- `ergodic_richness_full_family` (PR #1362): Φ rank-correlated with basin entropy (0.3521) and
  attractor count (0.3750).

This study tests that reading, written down in advance, on fresh forms from a different family.

**Family (fixed).** Three-node forms with self-input: every node's next state is a Boolean
function of all three nodes (W, S, C), an 8-entry table. 3,000 forms drawn with
`random.Random(13)`, three tables (0..255) per form, node order W, S, C. Duplicates are kept
(16.7 million possible forms). Mediator S is index 1.

**Measures (fixed).** Attractor count and basin entropy (bits, over all 8 states) from
`ergodicity._boolean_ergo`. Major complex from `org_frontier.probes.lib.major_complex`; "has a
complex" = it returns a complex; "S in core" = that complex contains S. Whole-form Φ_MIP from
`classify_rules`. Mann–Whitney one-sided via `scipy.stats.mannwhitneyu`. Spearman ρ via
`scipy.stats.spearmanr`, 2,000-permutation null with `numpy.random.default_rng(7)`, p =
(1 + count of null ≥ observed) / 2001.

**Instrument gate.** Memoryless triad triadic at Φ = 2 with S in its complex; sticky mediator
dyadic at Φ = 0. Abort if either fails.

## H1 — having a complex goes with more attractors

mean attractors(has complex) − mean attractors(no complex) ≥ 0.5, and one-sided Mann–Whitney
p < 0.05. If either group has fewer than 30 forms, H1 is untestable and counts as refuted.

## H2 — the mediator's place in the complex does not matter

Among forms with a complex: |mean attractors(S in) − mean attractors(S out)| < 0.25. If either
group has fewer than 30 forms, H2 is untestable and counts as refuted.

## H3 — Φ tracks basin entropy

ρ(Φ, basin entropy) ≥ 0.20 and permutation p < 0.05.

## H4 — Φ tracks attractor count

ρ(Φ, attractor count) ≥ 0.20 and permutation p < 0.05.

## Verdict word

H1 and H2 → `COMPLEX_PRESENCE_NOT_MEDIATOR`; H1 only → `COMPLEX_PRESENCE_AND_MEDIATOR`;
otherwise `NO_PRESENCE_LINK`. H3 and H4 are reported separately.

## Prediction

All four hold.
