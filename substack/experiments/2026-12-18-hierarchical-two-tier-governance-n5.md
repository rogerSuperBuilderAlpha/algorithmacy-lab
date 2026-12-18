# Why Partial Board Escalation Binds a Five-Node Hierarchy—and Full Escalation Breaks It

*Study:* [`org_frontier/studies/hierarchical_two_tier_governance_n5/`](../../org_frontier/studies/hierarchical_two_tier_governance_n5/)  
*Date:* 2026-12-18

---

When an organization installs an algorithmic coordinator between frontline workers and senior leadership, a common instinct is to flatten the org chart: let the algorithm report straight to the oversight board, bypass middle management, and turn board escalation all the way up.

We tested that intuition directly in a five-node Integrated Information Theory (IIT 4.0) model—two frontline peer workers (`W1`, `W2`), an algorithmic coordinator (`A`), a middle manager (`M`), and an oversight board (`B`)—running **78,052 exact `pyphi.new_big_phi.sia()` evaluations** across **87 unique five-node networks** (`27` main-grid cells sweeping middle-management bypass `b ∈ {0.0, 0.50, 1.0}`, board escalation `e ∈ {0.0, 0.50, 1.0}`, and aggregation rules `AND`, `XOR`, `MAJ` at noise `eps = 0.05`, plus `60` corner noise-sweep networks across `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`).

Four of our six pre-registered hypotheses were **refuted**—and the refutations revealed a cleaner structural lesson than we expected.

### 1. Full board escalation fractures the very five-node hierarchy it tries to unify

We predicted (`H3`) that keeping middle management in place (`b = 0.0`) and turning board escalation all the way up (`e = 1.0`) under `XOR` would produce a dominant five-node complex `{W1, W2, A, M, B}`.

It did produce the highest five-node integration in the main grid (`mean Φ_5 = 0.432655` bits at `eps = 0.05`, rising to `0.500000` bits at `eps = 0.0`). Yet the five-node hierarchy won **`0/32` states**. Why? Because at `e = 1.0`, the two frontline peer workers `W1` and `W2` run pure deterministic `XOR` on each other's signals, forming a tight two-node sub-complex `{W1, W2}` whose `Φ` beats the five-node system on every single state (`32/32`).

The surprise appeared one step down, at **partial board escalation** (`b = 0.0, e = 0.50, XOR`):

- Mixing half local coordination and half board escalation weakens the `{W1, W2}` peer dyad just enough for the **full five-node complex `{W1, W2, A, M, B}` to uniquely win `8/32` states (`25.0%`)**, alongside `{W1, W2, A, M}` (`8/32`) and `{M, B}` (`16/32`).
- Middle manager `M` jumps to **`100.0%`** winning-complex inclusion and the oversight board `B` reaches **`75.0%`** (`mean Φ_5 = 0.248482` bits).

In short: in this five-node hierarchy, **moderate escalation integrates the whole organization; maximum escalation hands the winning complex back to a two-node local clique.**

### 2. Changing the aggregation rule flips who holds the winning complex

At full hierarchy and full escalation (`b = 0.0, e = 1.0, eps = 0.05`), switching the decision rule completely inverts which layer of the org chart dominates:

- Under **`XOR`**: frontline workers `{W1, W2}` win `32/32` states (`M = 0.0%`, `B = 0.0%`).
- Under **`AND`**: the upper governance dyad `{M, B}` wins `14/20` positive-`Φ` states (`M = 80.0%`, `B = 70.0%`, frontline `W1 = W2 = 15.0%`).
- Under **`MAJ`**: `{M, B}` wins `20/32` states (`M = 62.5%`, `B = 62.5%`), splitting the remainder with `{W1, W2}` (`12/32`).

### 3. Bypassing middle management expels `M` cleanly, but does not pull the board into the core

Setting middle-management bypass to `b = 1.0` expels `M` to **`0.0%`** winning-complex inclusion across all 9 `(b = 1.0, e, rule)` cells. But even when the board actively escalates (`b = 1.0, e = 1.0`), `B` fails to reach 50% inclusion under any rule (`AND = 22.22%`, `MAJ = 42.86%`, `XOR = 0.0%`, where `{W1, A}` and `{W2, A}` tie on all `32/32` states). Just as in the intact hierarchy, the board's best bypass-regime inclusion occurs at partial escalation (`b = 1.0, e = 0.50, XOR`, where `{A, B}` wins `16/32` states and `B = 50.0%`).

### 4. Clean controls and nine upstream PyPhi 4.0 defects

All three controls passed (`C1`: `max clamped Φ = 0.0` at `eps = 0.50`; `C2`: `0/9,984` clamped node-relabeling asymmetries; `C3`: `0` CM mismatches across all 87 networks and identical 77-file PyPhi SHA-256), and all **12/12** corner noise curves decayed monotonically to `0.0` (`H5` supported).

Our standing PyPhi 4.0 (`b78d0e342`) software-engineering audit reproduced **9/10** probed upstream defects at `n = 5`, including `2,942/68,068` negative raw `sia.phi` calls (min `-3.347738` bits), `356/9,984` raw relabeling asymmetries up to `2.109045` bits, a `30.481×` slowdown and `0.220898`-bit drift from `Network(tpm, cm=None)`, `992/1,023` asymmetric cut matrices from `_cut_matrices(5, symmetric=True)`, and `166` live `StateUnreachableError` hits across `11/12` deterministic `eps = 0.0` networks that both bypass `VALIDATE_SUBSYSTEM_STATES = False` (at `pyphi/tpm.py:699`) and double their error message when pickled across `ProcessPoolExecutor` workers (`pyphi/exceptions.py:13-19`).
