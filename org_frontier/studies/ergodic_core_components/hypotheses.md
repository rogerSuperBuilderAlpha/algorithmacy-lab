# ergodic_core_components — hypotheses (fixed before computing)

**Question (Ergodicity × Algorithmacy, Strand B4).** Does the mediator's
membership in the major complex predict the number of ergodic components
(attractors), holding party count fixed and controlling for the mediator's
indegree?

**Already known (cited, not reopened).**
- `studies/ergodic_components_vs_phi/` (B1, 9-form designed panel):
  `NO_ERGODIC_SIGNATURE`; mean component count triadic 2.1429 vs dyadic
  2.0000, under δ_c = 0.5.
- `studies/ergodic_ensemble_richness/` (B5, 256-form strict-mediation
  census): `NO_ENSEMBLE_LINK`; its Limits section names B4 as still open.
- B4 in `ergodicity/AGENDA.md` is marked computable and carries no run tag.
  This study is the first B4 run.

**Definitions (fixed).**
- **n = 3 census.** Every three-node form with no self-input in which each
  node reads the other two: W' = f_W(S, C), S' = f_S(W, C), C' = f_C(W, S),
  each f one of the 16 two-input Boolean tables. 16³ = 4,096 forms. The
  mediator is S (index 1). Labels (W, S, C).
- **n = 4 sample.** 400 four-node forms, no self-input, each node's next
  state a uniformly random 3-input Boolean table over the other three nodes
  (`random.Random(11)`, tables drawn node by node, form by form). Mediator S
  is index 1. Labels (W, S, C, D).
- **Major complex / S in core.** `org_frontier.probes.lib.major_complex`:
  the maximal complex (`pyphi.new_big_phi.maximal_complex`) with the largest
  φ over reachable states. **S in core** = that complex exists and contains
  S. A form with no complex at any reachable state is **S out**.
- **Attractor count.** Number of attractors (fixed points and limit cycles)
  of the synchronous deterministic map over all 2^n states, from
  `ergodicity._boolean_ergo.find_attractors`.
- **Mediator indegree k.** Number of nodes whose state actually changes S's
  next state (column S of `cm_from_rules`). n = 3: k ∈ {0, 1, 2}; n = 4:
  k ∈ {0, 1, 2, 3}.
- **Margin.** δ_c = 0.5 attractors, the B1 / B5 component-count margin.
- **Mann–Whitney.** `scipy.stats.mannwhitneyu(in, out, alternative="greater")`.
- **Stratified difference.** D_k = mean(in, k) − mean(out, k) over strata k
  where both groups have at least one form; D = Σ w_k D_k with
  w_k = (forms in stratum k) / (forms in all such strata).
- **Stratified permutation p.** 2,000 permutations of the S-in-core label
  within each indegree stratum, `numpy.random.default_rng(7)`;
  p = (1 + count of permuted D ≥ observed D) / 2001.

**Instrument gate.** Before any census row: memoryless triad
(`rules_memoryless`) is triadic at Φ = 2 and its major complex contains S;
sticky mediator (`rules_sticky`) is dyadic at Φ = 0. Abort if either fails.

## H1 — n = 3: S-in-core forms have more attractors

mean attractors(S in core) − mean attractors(S out) ≥ 0.5, and the one-sided
Mann–Whitney p < 0.05.

Null: difference < 0.5, or p ≥ 0.05.

## H2 — n = 3: the gap survives the mediator-indegree control

Stratified difference D ≥ 0.5 and stratified permutation p < 0.05.

Null: D < 0.5, or p ≥ 0.05.

## H3 — n = 4: S-in-core forms have more attractors

Same rule as H1 on the 400-form n = 4 sample.

## H4 — n = 4: the gap survives the mediator-indegree control

Same rule as H2 on the n = 4 sample (strata k = 0..3).

## H5 — n = 3, forms with a complex only

Restricted to n = 3 forms whose major complex exists, the H1 rule holds
(difference ≥ 0.5 and p < 0.05). This separates "S is in the complex" from
"there is any complex at all".

## Verdict words

- `CORE_PREDICTS_COMPONENTS` if H1 and H2 hold (and H3, H4 if n = 4 agrees).
- `CORE_PREDICTS_COMPONENTS_N3_ONLY` if H1 and H2 hold but H3 or H4 fail.
- `NO_CORE_COMPONENT_LINK` if H1 or H2 fails.

## Prediction

The agenda's support case: S-in-core forms have more components. I expect
H1 to hold. I have no prior on the indegree control or on n = 4.

## Reported but not tested

Basin entropy by group; the full 2×k table of counts and means; the share
of forms with no complex. Anything else found after the run is labelled
post hoc.
