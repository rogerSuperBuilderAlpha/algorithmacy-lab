# ergodic_richness_full_family — hypotheses (fixed before computing)

**Question (Ergodicity × Algorithmacy, B5 widened).** B5
(`studies/ergodic_ensemble_richness/`) asked, on the 256 strict-mediation
three-node forms, whether whole-form Φ_MIP rank-correlates with basin
entropy or attractor count. Its Limits section: "Strict-mediation n=3
only." Does the answer change on the complete three-node family, where the
two parties may also read each other?

**Already known (cited, not reopened).** B5: `NO_ENSEMBLE_LINK`;
ρ(Φ, entropy) 0.1015 (p 0.0510), ρ(Φ, count) 0.1286 (p 0.0185), both under
the 0.20 margin; triadic 24 of 256; class-mean entropy gap 0.2164 bits
(H3 held); class-mean count gap 0.3218 (H4 refuted).

**Family (fixed).** Every three-node form with no self-input in which each
node reads the other two: W' = f_W(S, C), S' = f_S(W, C), C' = f_C(W, S),
each f one of the 16 two-input Boolean tables; 16³ = 4,096 forms. Labels
(W, S, C). The 256 strict-mediation forms are the subset where f_W ignores
C and f_C ignores W.

**Measures (fixed, B5's definitions).** Φ_MIP = whole-form maximum over
reachable states from `classify_rules`; triadic when > PHI_EPS. Attractor
count and basin entropy (bits, over all 8 states) from
`ergodicity._boolean_ergo` (`find_attractors`, `next_map`). Spearman ρ via
`scipy.stats.spearmanr`. Permutation null: 2,000 permutations of the Φ
vector, `numpy.random.default_rng(7)`; one-sided p =
(1 + count of null ρ ≥ observed) / 2001 (positive), mirror for negative.

**Controls (abort if any fails).**
- C1: memoryless triad triadic at Φ = 2; sticky mediator dyadic at Φ = 0.
- C2: on the 256 strict-mediation forms inside this family the script
  reproduces B5: 24 triadic, ρ_entropy 0.1015, ρ_count 0.1286 (4 dp).

## H1 — basin entropy tracks Φ on the full family

ρ(Φ, basin entropy) ≥ 0.20 and positive one-sided permutation p < 0.05.

## H2 — attractor count tracks Φ on the full family

ρ(Φ, attractor count) ≥ 0.20 and positive one-sided p < 0.05.

## H3 — triadic forms have higher mean basin entropy

Triadic mean − dyadic mean ≥ 0.1 bits.

## H4 — triadic forms have more attractors on average

Triadic mean − dyadic mean ≥ 0.5.

## H5 — the back-channel forms alone

On the 3,840 forms outside the strict-mediation subset, H1's rule holds.

## Verdict word (B5's order, first match wins)

H1 and H2 → `RICHNESS_TRACKS_PHI`; H1 → `ENTROPY_ONLY`; H2 → `COUNT_ONLY`;
H1 or H2 with ρ ≤ −0.20 and negative p < 0.05 → `NEGATIVE_ASSOCIATION`;
else `NO_ENSEMBLE_LINK`.

## Prediction

`NO_ENSEMBLE_LINK` again (B5's pattern), H3 held, H4 refuted. No prior on H5.
