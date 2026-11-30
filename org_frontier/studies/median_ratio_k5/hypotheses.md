# Fresh test of the 3k − 2 core-to-whole ratio at five answer values

Fixed before this study's computation.

## Gap

On the mediator + three parties median hub, `ternary_majority_noise` found that the best core φ at a
whole-Φ state is exactly 4 × whole Φ with two answer values and exactly 7 × with three, at every
noisy rate. `alphabet_ladder_hub` tested k = 4. Its pre-registered procedure looked at only the first
whole-Φ state and missed the ratio 10. A post-hoc pass over every whole-Φ state found that the best
core φ is exactly 10 × whole Φ at every noisy rate, matching 3k − 2. That k = 4 confirmation was not
pre-registered. Item 1 of `alphabet_ladder_hub`'s backlog asks for a fresh test at k = 5, where
3k − 2 = 13, using the all-states procedure from the start.

Values already seen before this file: k = 2 median at r = 0.1, whole Φ 0.026981, best-core ratio 4,
from `ternary_majority_noise/results/results.json`; k = 3 median at r = 0.1, whole Φ 0.022209,
best-core ratio 7, from the same file; k = 4 median at r = 0.1, whole Φ 0.017985, best-core ratio 10,
from `alphabet_ladder_hub/results/allpeaks_median_k4.json`. At k = 2, 3 and 4 the best core sat at a
state where the mediator is at one extreme of the alphabet and every party is at the other extreme.
No k = 5 value has been computed. Before the k = 5 cells, only the run time of one φ evaluation may
be measured, not its value.

## Model

Same as `alphabet_ladder_hub` and `ternary_majority_noise`: mediator S + three parties on {0,…,k−1};
S misreads each party with probability r, uniformly to one of the k − 1 other values; S commits the
median of its readings; parties copy S. k = 5 at r ∈ {0, 0.05, 0.1, 0.2}. k = 2, 3 and 4 at r = 0.1
are controls. Whole Φ = largest full-system φ over reachable states. At every whole-Φ state the
maximal complex is computed. The best-core-to-whole ratio is the largest of those core φ values
divided by whole Φ. This is the procedure that found the ratio 10 at k = 4, now pre-registered.

## Controls (must pass)

- C1: k = 2, 3 and 4 median at r = 0.1 match the earlier studies to 1e-6 in whole Φ (0.026981,
  0.022209, 0.017985) and to 1e-6 in the best-core-to-whole ratio (4, 7, 10).

## Outcomes (threshold 1e-9; ratio tolerance 1e-6 relative, or 1e-5 absolute for the integer 13)

- H1: k = 5 median at r = 0 has whole Φ ≤ 1e-9.
- H2: k = 5 median has whole Φ > 1e-9 at every noisy rate, and the maximal complex is never the
  full group at any whole-Φ state.
- H3: the k = 5 best-core-to-whole ratio is the same at every noisy rate.
- H4: that ratio is 3k − 2 = 13.
- H5: at every noisy rate, a state that attains the best core has the mediator at an extreme of
  the alphabet (0 or 4) and every party at the opposite extreme.
