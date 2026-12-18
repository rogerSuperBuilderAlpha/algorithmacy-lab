# Adding a Human Override Around an AI Veto Doesn't Integrate the AI — It Expels It

*Study: [`studies/veto_cascade_chain_n4/`](../../studies/veto_cascade_chain_n4/)*

When organizations put an AI screening gate in the middle of an approval chain — say, an upstream reviewer `H1` hands a proposal to an AI filter `A`, which passes it to a senior reviewer `H2`, who triggers the organizational outcome `O` — two common intuitions guide governance design:

1. **The bottleneck intuition:** Putting a strict AI veto in the middle of a serial chain will isolate the upstream human `H1`.
2. **The override intuition:** Giving the senior human `H2` an escalation bypass to see `H1`'s proposal directly and override `A`'s veto will restore whole-system integration.

We tested both intuitions directly using exact Integrated Information Theory 4.0 (`Φ_s`) across **84 four-node institutional networks** (`17,952` exact `pyphi.new_big_phi.sia()` evaluations), comparing serial veto cascades (`H1 → A → H2 → O → H1`), parallel unanimous approval (`{H1, A, H2} → O` with shared feedback), and override-capable escalation (`H2` overrides `A`'s veto with probability `α ∈ [0, 1]`).

Four of our six pre-registered hypotheses were **refuted** — and the refutations tell a much sharper story than the intuitions did.

## 1. A strict serial AI veto shrinks the approval window, not upstream human inclusion

In a pure serial cascade with return feedback (`H1 → A → H2 → O → H1`), there is only one closed causal loop. Any subset that drops a single stage breaks the loop and collapses to `Φ = 0`. As a result, whenever the system integrates at all, **all four nodes `{H1, A, H2, O}` are included 100% of the time** — upstream `H1` is never selectively expelled.

Instead, the AI veto acts on the **size of the active state space**:
- All responsive parity gates (`XOR`): full 4-node integration in **16/16 states** (mean `Φ_4 = 1.366220` bits).
- Responsive humans with a strict AI `AND`-veto (`MIXED`): **4/16 states** (mean `Φ_4 = 0.341555` bits).
- All strict `AND`-veto gates (`AND`): **1/16 states** — only unanimous approval (mean `Φ_4 = 0.085389` bits).

And surprisingly, **it does not matter where the AI veto sits in the serial ring**. Moving `A` upstream (`A → H1 → H2 → O`), midstream (`H1 → A → H2 → O`), or downstream (`H1 → H2 → A → O`) under `MIXED` produces the **exact same `Φ_4 = 0.341555` bits** (to machine precision, spread `3.25 × 10⁻¹⁶`). The weakest cut shifts around the loop, but the total integration is invariant.

## 2. The Override Paradox: a bypass expels the AI immediately

What happens when we add a direct escalation channel `H1 → H2` so that `H2` can override `A`'s veto with probability `α`?

The exact opposite of what we predicted:
- **Full-system 4-node integration `Φ_4` drops monotonically** as override power rises. Moving from `α = 0.0` to `α = 0.50` cuts `Φ_4` by **78.9%** under both `AND` (`0.085389 → 0.018021` bits) and `MIXED` (`0.170778 → 0.036042` bits), reaching `0.000000` at `α = 1.0`.
- **The AI gate is expelled from the winning complex immediately** — `P(A ∈ S*) = 0.0%` across *every* override level `α ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` under `AND` and `MIXED`.
- **Meanwhile, the surviving 3-node human-outcome triad `{H1, H2, O}` surges in integration**, jumping from `0.090743` to `0.181485` bits under `AND` (`2.13×` above the serial cascade) and from `0.430994` to `1.451882` bits under `MIXED` (`4.25×` above the serial cascade).

Once `H2` can hear `H1` directly, the 3-node loop `H1 → H2 → O → H1` closes tighter than the 4-node loop through `A`. The minimum-information partition slices `A` clean off (`{A, H1H2O}`). The organization doesn't become a better-integrated human-AI system — it becomes a tightly integrated human-only loop with an AI observer hanging off the side.

## 3. Parallel approval helps homogeneous veto gates, but collapses under rule mismatch

Comparing parallel unanimous approval (`{H1, A, H2} → O`) against the serial cascade reveals a sharp rule-dependent reversal:
- Under homogeneous `AND`-veto gates, **parallel beats serial by 37.2%** (`0.117179` vs `0.085389` bits).
- Under `MIXED` rules (responsive `XOR` humans + strict `AND` AI), **parallel collapses completely to `Φ_4 = 0.000000` bits** across all 16 states and all 3 noise levels, expelling `A` (`0.0%`), while the serial cascade sustains `0.341555` bits.

## Bottom line for institutional design

If you want a strict AI veto gate to remain causally integrated with human reviewers, **serial coupling with closed feedback keeps everyone in the loop** (at the cost of a smaller active approval basin). The moment you build a human escalation bypass around the AI — even before humans use it heavily — the causal core snaps into the human-only triad `{H1, H2, O}`, leaving the AI outside the integrated system.
