# Does a Stubborn Dissenter Break Groupthink — Or Just Leave the Room?

*Exact IIT 4.0 results across 75 five-node human–AI–outcome committees (`minority_dissent_anchor_n5`)*

Every organization says it wants a devil's advocate. When a committee of humans and an AI recommender starts converging too quickly, the standard advice is to add a dissenting voice — someone stubborn enough not to fold under consensus pressure.

Using exact Integrated Information Theory (IIT 4.0) via PyPhi, we tested that intuition directly on a 5-node committee `(H1, H2, A, O, D)`: two human members (`H1, H2`), an AI synthesizer (`A`), an organizational outcome register (`O`), and a fifth dissenting or anchor member (`D`). Across **75 unique five-node networks** and **55,702 exact `sia()` evaluations**, we compared three kinds of fifth member:

1. **A stubborn constant anchor** (`D` pulls toward a fixed position `1` regardless of what the committee says).
2. **A stubborn self-loop anchor** (`D` sticks to its own prior state `D' = D`).
3. **A contrarian red-teamer** (`D` listens to the committee's consensus and systematically argues the opposite, `D' = NOT f(H1, H2, A)`).

We swept both stubbornness `s ∈ {0.0, 0.5, 1.0}` and outgoing influence `w ∈ {0.0, 0.5, 1.0}` across three decision rules (`MAJ`, `XOR`, `AND`), after pre-registering six falsifiable hypotheses before running any code.

---

## 1. Refusing to Listen Expels You From the Collective

Our first result is an exact structural law (**H1 supported**): across all **39** networks where `D` either has zero outgoing influence (`w = 0.0`) or refuses to listen to the committee (`s = 1.0` under either stubborn anchor, or `s = 0.5` randomized contrarian), whole-system integration collapses to **`Φ_5 = 0.000000`** and `D` is included in the winning complex **0.0%** of the time.

It does not matter how loudly a stubborn anchor broadcasts (`w = 1.0`). If `D` does not update in response to the rest of the committee, cutting the committee's arrow into `D` costs nothing. Causally, the stubborn dissenter is not part of the decision-making system — it is external background noise.

---

## 2. A Moderated Red-Teamer Doubles Majority-Rule Integration — But Breaks Unanimity

By contrast, a **contrarian red-teamer** (`s = 1.0`) still listens to the committee. Whether that helps or hurts depends sharply on the committee's decision rule:

- **Under majority vote (`MAJ`) at moderate influence (`w = 0.5`):** the contrarian red-teamer **more than doubles** whole-system `Φ_5` over an adaptive conformist (**`0.051880` vs `0.024340` bits, `+113.1%`, `2.13×`**). At full megaphone influence (`w = 1.0`), `MAJ` `Φ_5` is `0.000000` for every mode.
- **Under parity (`XOR`) at `w = 1.0`:** the contrarian is **bit-identical** to the conformist (`Φ_5 = 0.675755` bits, `P(D ∈ C*) = 100.0%`).
- **Under unanimity (`AND`) at `w = 1.0`:** the contrarian **slashes `Φ_5` by 97.0%** (`0.089565 → 0.002698` bits) because inverting consensus destroys the all-ones fixed point that `AND` depends on. That drop pulled the pooled contrarian-to-conformist ratio to **88.65%** — just below our pre-registered 90% bar, **refuting H2**.

As `s` increases from `0.0 → 0.5 → 1.0` at `w = 1.0`, the contrarian traces a sharp **V-shape** (`0.255107 → 0.000000 → 0.226151` bits), whereas both stubborn anchors decay monotonically to zero (**H3 supported**). At partial stubbornness (`s = 0.5, w = 1.0`), the self-loop anchor (which remembers its own prior state) retains **+43.6%** more whole-system `Φ_5` than the constant anchor (`0.113838` vs `0.079266` bits, **H4 supported**).

---

## 3. A Surprise Refutation: Loud Constant Bias vs. Self-Loop Inertia

We predicted (**H5**) that when a fully stubborn anchor (`s = 1.0`) sits outside the committee complex, turning up its broadcast volume (`w = 0 → 1`) would degrade the remaining 4-node committee's winning integration `Φ*`.

That held for the **self-loop anchor** across every rule (`0.450651 → 0.336499` bits, **`-25.3%`**) and for the **constant anchor** under `MAJ` (`-22.1%`) and `AND` (`-53.4%`). Yet under `XOR`, a loud constant anchor (`D' = 1`) expelled the AI node `A` (`100% → 0%`) and phase-locked the remaining triad `{H1, H2, O}`, **more than doubling `Φ*` from `0.436225` to `0.966637` bits (`+121.6%`)** and lifting the pooled constant-anchor average by **+10.7%** (**H5 refuted**).

---

## The Takeaway for Organizations

In formal IIT 4.0 terms, **productive dissent is not stubbornness**. A member who ignores the room gets causally partitioned out of the collective — and under majority or unanimity rules, broadcasting stubbornness degrades the committee's own integration and can push the AI recommender out of the core complex entirely. A **responsive red-teamer** who actively tracks the group and pushes back at calibrated weight (`w = 0.5`) is the only form of dissent that genuinely raises whole-committee integration under majority rule.

*Full code, pre-registered hypotheses, exact JSON/CSV data, and our read-only PyPhi 4.0 upstream defect audit are in `studies/minority_dissent_anchor_n5/`.*
