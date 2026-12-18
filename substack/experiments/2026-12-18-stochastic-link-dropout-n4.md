# When Oversight Links Flicker: Majority Rules Rebound Under Double Dropout While Parity Ejects the Outcome

*Exact IIT 4.0 study: [`org_frontier/studies/stochastic_link_dropout_n4/`](../../org_frontier/studies/stochastic_link_dropout_n4/)*

In real organizations, oversight channels rarely fail cleanly all at once. A human reviewer misses an alert 20% of the time; an AI monitor drops a signal 40% of the time; both flicker independently during a crunch. What happens to whole-system causal integration (`Φ_4`) when links into the outcome node fail intermittently?

We built a symmetric 4-node recurrent oversight network — Human (`H`), AI (`A`), Regulator (`R`), and Outcome (`O`) — and ran **24,916** exact IIT 4.0 `sia()` evaluations across 144 configurations (pinned PyPhi `b78d0e342`), sweeping dropout probability `p_drop` from `0.0` to `1.0` under three dropout modes (`human_only`, `ai_only`, `symmetric_both`) and three decision rules (`AND`, `XOR`, `MAJ`).

## 1. The First 20% of Dropout Does Most of the Damage

Across every decision rule, the steepest collapse happens immediately between `p_drop = 0.0` and `p_drop = 0.2`. At `eps = 0.05` under `symmetric_both` dropout, that first 20% flicker destroys:
- **85.3%** of `XOR` integration (`3.016929 -> 0.443382` bits),
- **81.8%** of `AND` integration (`0.518736 -> 0.094390` bits), and
- **79.4%** of `MAJ` integration (`0.476421 -> 0.170245` bits).

For `AND` under `symmetric_both`, whole-system integration hits an exact zero wall by `p_drop = 0.6` (`0.000000` bits).

## 2. Majority Voting Breaks Monotonicity — and Rebounds

We pre-registered monotonic decay (H1). **The data refuted it.** Under `MAJ` with `symmetric_both` dropout (`eps = 0.05`), `Φ_4` drops to a trough of `0.075011` bits at `p_drop = 0.6`, then **climbs back up** to `0.076100` at `p_drop = 0.8` and `0.090896` bits at `p_drop = 1.0` — a **+21.2% rebound**.

Even more strikingly, the full 4-node oversight loop wins `0.0%` of states from `p_drop = 0.0` through `0.6`, then re-emerges to win **12.5% of states** (`2/16`) at `p_drop = 0.8` and `1.0`. Once both noisy `H -> O` and `A -> O` channels clear out, the clean `R -> O -> {H, A, R}` loop regains causal coherence.

## 3. Resilience Follows `MAJ > AND > XOR` — and `XOR` Ejects the Outcome Instead of the Human

Under single-link `human_only` dropout (`H -> O` severed at `p_drop = 1.0`, `eps = 0.05`):
- **`MAJ`** retains exactly **1/3** of its baseline integration (`0.158807 / 0.476421 = 33.33%`),
- **`AND`** retains **8.38%** (`0.043444 / 0.518736`), and
- **`XOR`** collapses completely to **0.000000** bits across all three dropout modes.

We also predicted that severing `H -> O` would push the human `H` out of the winning complex (H4). That held partially for `MAJ` (`75.0% -> 50.0%`, below `A`'s `62.5%`) and `AND` (`50.0% -> 37.5%`, below `A`'s `43.8%`), but **failed completely for `XOR`**: `H` stayed in the winning complex in **100% of states** (`16/16`). Because losing one parity input turns `O` into a 50/50 coin flip, the winning complex doesn't drop the human — it drops the **outcome node `O`** and retreats into the 3-node `{H, A, R}` bubble.

## Controls & PyPhi 4.0 Audit

All three controls passed (`C1` null at `eps = 0.50`: `0.000000` bits; `C2` clamped relabeling: `0/424` asymmetries, `max = 4.44e-16` bits; `C3` engine integrity: `0/77` PyPhi files modified). Our run also reproduced **7/7** upstream PyPhi 4.0 defects — including `1,402` negative raw `sia.phi` values (`min = -4.205675` bits), `1,276` `StateUnreachableError`s with live pickle message doubling at `eps = 0.0`, and `78/424` raw relabeling asymmetries (`max = 2.129283` bits) — logged in [`results/pyphi_audit.json`](../../org_frontier/studies/stochastic_link_dropout_n4/results/pyphi_audit.json).
