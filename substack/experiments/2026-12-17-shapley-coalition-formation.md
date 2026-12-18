# Why a node with a negative Shapley value can still sit inside the core

*Study: [`org_frontier/studies/shapley_coalition_formation`](../../org_frontier/studies/shapley_coalition_formation/). Every number below comes from `run.py` and `analyze.py` in that folder.*

Earlier lab runs found that a party's exact Shapley value predicts whether it belongs to a system's
IIT-4.0 major complex much better than single-node influence. At five nodes, however, eight parties broke
the simple sign rule: their Shapley value was negative, yet they still sat inside the core. We tested
240 structured four- and five-node forms across three coalition-formation designs—sequential entry,
veto-player gating, and two-bloc antagonism—and audited all eight five-node hub exceptions to find out why.

**Three distinct reasons a negative-Shapley node stays in the core.** Across the 8 five-node hub
exceptions and 38 negative-Shapley core members in the 240 structured forms (221 usable with $\Phi > 0$,
995 node observations), three mechanisms account for every single case:

1. **Mixing states hides the real contribution (most cases).** The earlier Shapley score valued every
   subset by its best $\varphi_s$ across all reachable states, even though the major complex forms at one
   specific state $x^*$. Fixing the coalition game to $x^*$ turns 7 of the 8 five-node hub exceptions and
   31 of the 38 structured-form exceptions non-negative, and lifts pooled rank-AUC from **0.812 to 0.964**
   (versus **0.697** for single-node influence), beating both state-aggregated Shapley and influence in all
   six topology-by-size cells.
2. **Helpful to the winning group, harmful to rival groups.** Four structured-form exceptions and one
   five-node hub exception (form 83, node `P3`) stay negative even at the single state $x^*$, yet their
   marginal contribution to the winning complex itself is strictly positive ($+0.15$ to $+2.00$ bits). They
   are essential to the winning coalition while dragging down two or three competing subsets at the same state.
3. **Free-riding inside a tie.** The other three fixed-state exceptions sit in multi-way ties at
   $\Phi^* = 2.0$ where dropping them leaves $\varphi_s$ unchanged ($\Delta = 0$). Two of them never raise
   $\varphi_s$ for *any* coalition at $x^*$. PyPhi's `maximal_complex` keeps them only because it searches
   subsets from largest to smallest and returns the first tied winner.

**Two surprises that refuted two of our four predictions.** First, we expected two-bloc antagonism to
produce the most negative-Shapley core members; instead, **veto-player gating** produced the highest rate
(11.60% under state-aggregated Shapley, 2.21% at $x^*$), ahead of blocking/antagonistic (8.28% / 1.18%)
and sequential entry (2.08% / 0.69%). Second, under the O02 thread's convention of setting single-node
coalitions to zero, the major complex matched the argmax coalition in only **214 of 221** forms (96.83%)
instead of 100%, refuting our coalition-formation hypothesis (overall verdict:
`COALITION_ACCOUNT_REFUTED`).

**Why the 7 misses happened.** Every single one of those 7 misses was a **one-node core** with a
self-loop ($\Phi^* = 1.0$ in six cases and $0.276692$ in one). In IIT 4.0, a single unit wired back to
itself can carry integrated information on its own, and 107 of the 221 usable forms had at least one
positive singleton. Once exact singleton values are included in the coalition game instead of zeroed out,
the argmax match returns to **221 of 221 (100%)**, and greedy condensation matches the globally optimal
partition in **213 of 221 (96.38%)** forms.

*Method note: exact IIT-4.0 calculations ran with PyPhi pinned at `b78d0e342` and stub `graphillion`
(unused by `sia` and `maximal_complex`). Running the audit also surfaced an upstream dead-code bug in
PyPhi's `sia()` (`pyphi/new_big_phi/__init__.py:350-352`) and 212 negative `sia(sub).phi` values on
reachable full-network states of deterministic Boolean networks.*
