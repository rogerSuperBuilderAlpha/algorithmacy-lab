# Coalition-formation account of Shapley membership at n = 4 and n = 5 (O02) — hypotheses

Pre-committed before writing any run or analysis script for this study.

## Context and question

The O02 thread (`org_frontier/threads/shapley_membership/THREAD.md`) showed that exact Shapley values over
the state-aggregated coalition game $v_{\text{agg}}(S) = \max_x \varphi_s(S, x)$ predict IIT-4.0
major-complex membership far better than single-node influence (AUC 0.870 at $n=3$; 0.80 at $n=4$).
The five-node hub study (`org_frontier/studies/shapley_n5_hub/FINDINGS.md`, verdict `SHAPLEY_HOLDS_N5`)
found AUC 0.968 vs 0.814, refuted the "negative Shapley means excluded" extreme with 8/278 negative-Shapley
nodes still inside the core, and noted that **the coalition-formation account remained untested**.

This study tests a coalition-formation account of major-complex membership at $n = 4$ and $n = 5$ across
three structured coalition-formation topologies (40 seeded forms per topology × size = 240 forms total,
seed 17), plus a full mechanism audit of the 8 negative-Shapley core members from `shapley_n5_hub`:

1. **Sequential entry (`sequential_entry`)**: node 0 (founder/hub) takes feedback from $(1, n-1)$; each
   subsequent entrant $k \ge 1$ depends on $(k-1, 0)$ via a non-constant Boolean rule.
2. **Veto-player coalition (`veto_player`)**: node 0 (hub) aggregates all parties; node 1 (veto gatekeeper)
   takes input from $(0, 2)$ and gates every downstream party $k \ge 2$ via AND or XOR with a non-constant
   function of $(0, k)$.
3. **Blocking / antagonistic coalition (`blocking_antagonistic`)**: two competing blocs (Bloc A: $\{0, 1\}$
   at $n=4$ or $\{0, 1, 2\}$ at $n=5$; Bloc B: remaining nodes) with strong intra-bloc feedback and
   cross-bloc inhibitory/XOR coupling.

For each form we compute exact IIT-4.0 $\varphi_s(S, x)$ using PyPhi (pinned at `b78d0e342`, stub
`graphillion` disclosed) over all subsets $S \subseteq N$ and all reachable states $x$, extracting:
- the major complex $C^*$ and its maximizing state $x^*$,
- state-aggregated Shapley $\phi^{\text{Sh}}_{\text{agg}}(i)$ and state-fixed Shapley $\phi^{\text{Sh}}_{x^*}(i)$,
- winning-coalition marginal $\Delta_{C^*, x^*}(i) = v_{x^*}(C^*) - v_{x^*}(C^* \setminus \{i\})$ for $i \in C^*$,
- best-coalition marginal (both aggregated and state-fixed) and single-node influence,
- greedy condensation partition vs globally optimal coalition-structure partition $\arg\max_\pi \sum_{B \in \pi} v_{x^*}(B)$ at $x^*$.

## Pre-committed hypotheses

- **H1 (Two-mechanism explanation of negative-Shapley core members, with positive core marginal):**
  Every negative-Shapley core member (under either $\phi^{\text{Sh}}_{\text{agg}} < 0$ or
  $\phi^{\text{Sh}}_{x^*} < 0$) across both the 8 `shapley_n5_hub` exceptions and the 240 structured forms
  has a strictly positive marginal contribution to the winning complex at $x^*$:
  $\Delta_{C^*, x^*}(i) > 0$ (100% of non-tied core members; zero free-riders). Furthermore, both
  mechanisms operate:
  - **Mechanism A (state-aggregation artifact):** $\phi^{\text{Sh}}_{\text{agg}}(i) < 0$ but
    $\phi^{\text{Sh}}_{x^*}(i) \ge 0$.
  - **Mechanism B (fixed-state cross-coalition antagonism):** $\phi^{\text{Sh}}_{x^*}(i) < 0$ even at
    the single state $x^*$, caused by negative marginals $v_{x^*}(S \cup \{i\}) < v_{x^*}(S)$ on rival
    or mixed coalitions outweighing the positive marginal on $C^*$.
  *Falsification:* Refuted if any non-tied negative-Shapley core member has $\Delta_{C^*, x^*}(i) \le 0$,
  OR if Mechanism B never occurs across the 240 structured forms.

- **H2 (State-fixed Shapley dominates state-aggregated Shapley and influence across all 6 cells):**
  In every one of the 6 topology × size cells (`sequential_entry`, `veto_player`, `blocking_antagonistic`
  × $n \in \{4, 5\}$), state-fixed Shapley $\phi^{\text{Sh}}_{x^*}$ achieves strictly higher rank-AUC
  for major-complex membership than state-aggregated Shapley $\phi^{\text{Sh}}_{\text{agg}}$, and both
  strictly beat single-node influence.
  *Falsification:* Refuted if $\text{AUC}(\phi^{\text{Sh}}_{x^*}) \le \text{AUC}(\phi^{\text{Sh}}_{\text{agg}})$
  or if $\text{AUC}(\text{influence}) \ge \text{AUC}(\phi^{\text{Sh}}_{x^*})$ in any of the 6 cells.

- **H3 (Blocking/antagonistic topology concentrates negative-Shapley core members):**
  Measured as a fraction of all core members, `blocking_antagonistic` produces a strictly higher rate of
  negative-Shapley core members than `sequential_entry` and `veto_player` pooled, under both
  $\phi^{\text{Sh}}_{\text{agg}}$ and $\phi^{\text{Sh}}_{x^*}$.
  *Falsification:* Refuted if `blocking_antagonistic` has a lower or equal negative-Shapley-in-core rate
  than the pooled `sequential_entry` + `veto_player` rate under either measure.

- **H4 (Coalition-formation account — exact argmax match, internal stability, and greedy condensation):**
  Across all usable forms ($\Phi > 0$) in the 6 structured cells:
  1. $C^*$ is a global maximizer of $v_{x^*}(S)$ in 100% of usable forms.
  2. Every non-tied member $i \in C^*$ satisfies $\Delta_{C^*, x^*}(i) > 0$ (internal stability).
  3. Greedy condensation (recursive peeling of the maximal complex at $x^*$) matches the globally optimal
     coalition-structure partition $\max_\pi \sum_{B \in \pi} v_{x^*}(B)$ in at least 80% of usable forms.
  *Falsification:* Refuted if argmax match < 100%, or if any non-tied core member has
  $\Delta_{C^*, x^*}(i) \le 0$, or if pooled greedy condensation optimality is < 80%.

## Overall verdict rules

- `COALITION_ACCOUNT_SUPPORTED`: H1, H2, H3, and H4 all supported.
- `COALITION_ACCOUNT_PARTIAL`: H1 and H4 supported (mechanism and coalition-formation rules hold),
  while H2 or H3 is refuted.
- `COALITION_ACCOUNT_REFUTED`: H1 or H4 refuted.
