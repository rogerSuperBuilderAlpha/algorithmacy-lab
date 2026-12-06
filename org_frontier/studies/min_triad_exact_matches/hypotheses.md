# Are the two equal min-triad scores exact matches?

Fixed before this study's computation.

## Gap

`min_triad_core_loss` (and the later fine window) reported, to six digits, that under the min
rule:

- uniform noise at r = 0.40 and ordinal noise at r = 0.75 both give whole Φ 0.610558
- uniform noise at r = 0.50 and uniform noise at r = 1.00 both give whole Φ 0.292481

Those equalities were noticed after the first grid and were not pre-registered there. Item 3 of
the `min_triad_core_loss` backlog, still open after `min_triad_fine_window`, asks whether they
are exact identities. This study recomputes just those four cells and tests the differences at
1e-12, which is tighter than the six digits already published.

## Model

Same min triad and the same two noise shapes as `min_triad_core_loss`. The four cells are
(uniform, 0.40), (ordinal, 0.75), (uniform, 0.50) and (uniform, 1.00). Whole Φ is the largest
full-system φ over reachable states. "Full core" means the whole system is the maximal complex
at every whole-Φ state.

## Controls (must pass)

- C1: the four cells match `min_triad_core_loss` to 1e-6 in whole Φ and in the full-core flag:
  uniform 0.40 = 0.610558 yes; ordinal 0.75 = 0.610558 yes; uniform 0.50 = 0.292481 yes;
  uniform 1.00 = 0.292481 yes.

## Outcomes (threshold 1e-12)

- H1: |Φ_uniform(0.40) − Φ_ordinal(0.75)| < 1e-12.
- H2: |Φ_uniform(0.50) − Φ_uniform(1.00)| < 1e-12.
- H3: both sides of H1 have a full core, and both sides of H2 have a full core.
- H4: both sides of H1 have the same best-core set, and both sides of H2 have the same
  best-core set.
