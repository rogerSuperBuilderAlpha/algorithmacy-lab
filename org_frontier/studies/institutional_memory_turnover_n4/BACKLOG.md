# institutional_memory_turnover_n4 — backlog

1. **Fine-grid threshold localization around `p_turn* ∈ [0.20, 0.35]`**: Pinpoint the exact continuous
   crossover `p_turn*` where A3 `(AND, SJ_sym)` transfers the maximal complex from `SJP` to `PM` (between
   `0.20` and `0.35`), and where A2 `(AND, SJ_sym)` jumps from 2-part `{JP, SM}` to 3-part `{S, J, PM}`.
2. **Onboarding / playbook-assisted turnover**: Model turnover where an incoming Junior reads `M` immediately
   on step 1 (instead of resetting to `Bern(0.5)`), testing whether A2's shared playbook eliminates the
   `p_turn = 1.0` collapse of `whole_phi`.
3. **Noise-rate sweep (`ε ∈ {0.01, 0.05, 0.10, 0.20}`)**: Check whether the XOR one-time-pad collapse of
   background-conditioned subsets (`SPM, PM, SP`) persists under biased priors or asymmetric noise, and
   whether the `SJ_sym > J_only` symmetric turnover paradox shifts with `ε`.
4. **Upstream PyPhi PRs**: File minimal reproducers and PR fixes for (a) the unreachable `if partitions == "GENERAL":`
   bug at `pyphi/new_big_phi/__init__.py:352`, (b) `maximal_complex()` silent tie-dropping at lines `578–582`,
   and (c) negative-`Φ` short-circuiting / permutation-symmetry breaking at lines `381–394`.
