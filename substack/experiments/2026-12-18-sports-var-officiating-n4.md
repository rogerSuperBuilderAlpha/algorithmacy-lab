# When video review sidelines the referee — and when an override brings the whole field back in

**Study:** [`studies/algorithmic_sports_officiating_var_n4/`](../../studies/algorithmic_sports_officiating_var_n4/)  
**Date:** 2026-12-18

---

When a sports league adds automated tracking and video review (VAR, Hawk-Eye, automated strike zones), the promise is simple: keep the referee on the field, add a sharper camera, and make better calls together.

We built a four-party causal model of sports officiating to test when that actually happens—and when automation quietly pushes the athlete and referee out of the decision loop altogether.

### The four parties

1. **Athlete / Captain (`P`)** — plays on or raises a challenge.
2. **On-Field Referee (`R`)** — blows the whistle or stands with the flow of play.
3. **Automated Tracking / VAR (`A`)** — flags an infraction or clears the play.
4. **League Review Center (`L`)** — issues the official ruling.

We swept two institutional knobs from `0` to `1` across three ways the League Review Center can combine inputs—**`AND`** (unanimity required to overturn), **`MAJ`** (majority vote), and **`XOR`** (every party's signal can flip the ruling)—at 5% channel noise (`eps = 0.05`), plus a noise sweep and deterministic corners (**123 unique settings, 21,648 exact IIT 4.0 `sia()` calculations**):

- **Automated call authority (`a`)**: how much the official ruling relies on automated tracking `A` versus the on-field referee `R`.
- **Referee override / challenge (`c`)**: how strongly the on-field referee can challenge the automated flag and pull field play back into the review loop.

### 1. Full automation without override locks out both athlete and referee

When automated authority is off (`a = 0.0`), the on-field pair `{P, R}` owns **100%** of the integrated decision core across all 15 tested combinations of override and rule. Automated tracking and the league office sit downstream at **0.0%** inclusion.

When automated authority reaches `a = 1.0` with no referee override (`c = 0.0`), the system flips completely: the automated VAR–League pair `{A, L}` uniquely wins **100%** of states (16/16) across `AND`, `XOR`, and `MAJ`. Both the athlete `P` and the on-field referee `R` drop to **0.0%** inclusion. They are still on the pitch, but causally they are just receiving verdicts from the booth.

Even more striking is how abruptly the handoff happens when override is off (`c = 0.0`):

- At `a = 0.0` and `a = 0.25`, the referee stays in the core **100.0%** of the time.
- At `a = 0.50`, the core splits **50.0% / 50.0%** between the field and the booth.
- By `a = 0.75`, the referee drops to **0.0%** across all three rules.

There is no smooth middle ground without an override channel. Once automated authority crosses half, the booth takes over completely.

### 2. Adding a referee override brings field actors back, but the decision rule decides whether all four work as one

Turning on full referee override (`a = 1.0, c = 1.0, eps = 0.05`) brings both the athlete and the referee back into the winning core under every rule—but only one rule unites all four parties into a single 4-node complex:

- **`XOR` (every input can flip the call):** `P = 100.0%`, `R = 100.0%`, and the full four-party system `{P, R, A, L}` uniquely wins **100.0%** of states (16/16), with mean whole-system integration `Φ_4 = 1.508465` bits.
- **`MAJ` (majority vote):** `P = 100.0%`, `R = 66.7%`, but the full four-party system uniquely wins only **16.7%** of positive states (`mean Φ_4 = 0.079403` bits).
- **`AND` (unanimity to overturn):** `P = 100.0%`, `R = 50.0%`, and the full four-party system uniquely wins only **25.0%** of positive states (`mean Φ_4 = 0.055650` bits).

Across the whole 75-cell main grid, average four-party integration strictly orders **`XOR` (`0.111740` bits) > `AND` (`0.017399` bits) > `MAJ` (`0.015085` bits)**. And under `AND` and `MAJ`, four-party integration actually peaks slightly *below* full override, at `(a = 1.0, c = 0.75)` (`0.086958` bits for `AND`, `0.097057` bits for `MAJ`), because keeping a partial direct link between VAR and the league office prevents majority/unanimity redundancy from washing out the loop.

### 3. Noise erodes integration smoothly everywhere

Across five noise levels from `1%` to `50%` (`eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`), all nine rule-by-regime curves decrease monotonically and reach `0.0` at `50%` noise. At `(a = 1.0, c = 1.0)`, `XOR` falls smoothly from `1.893336` bits at 1% noise to `1.508465` (5%), `0.799228` (15%), `0.233102` (30%), and `0.0` (50%).

### 4. What we also found in PyPhi 4.0 while running this study

Every run in the lab also audits the measurement tool itself (`pyphi` pinned at `b78d0e342`, verified byte-for-byte unmodified before and after). On these sports officiating networks we reproduced **6 of 8** probed upstream issues (logged with exact `file:line` locations and reproducers in `results/pyphi_audit.json`):

- **2,287 / 21,648** (`10.56%`) exact `sia()` calls returned negative `phi` values (down to `-1.323996` bits), with **21** node-relabeling asymmetries up to `0.324687` bits on those negative values (while clamped `max(0, phi)` is invariant to `4.44e-16`).
- Round-tripping `sbn2sbs → sbs2sbn` introduced `2.22e-16` float drift that mutated **75/75** main-grid networks in `ExplicitTPM.infer_cm()`, injecting **496** false edges.
- Passing `cm=None` on our sparse automated regime defaulted to an all-ones 16-edge connectivity matrix, slowing `sia()` by **19.41×** and shifting raw `phi` by `0.749510` bits; a single `1e-9` ghost edge caused a **19.66×** slowdown.
- `ExplicitTPM.conditionally_independent()` crashed with a `ValueError` on **15/15** valid 2D state-by-node TPMs; `NullPhiStructure` lacked `.node_indices` on **16/16** zero-`Φ` states; and `StateUnreachableError` doubled its error message when pickled across worker processes.

### The takeaway

Giving automated tracking full authority without a real on-field override doesn't create a human–AI officiating team—it replaces the field with a closed booth loop once authority crosses 50%. Restoring an override brings the athlete and referee back into the core, but whether all four actors actually function as one integrated officiating system still depends on the decision rule: majority and unanimity rules mostly leave the four-party loop fragmented, while a parity-style rule where every actor's signal remains decisive binds the whole system together.
