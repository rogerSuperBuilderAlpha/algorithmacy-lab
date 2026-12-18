# Adding a bypass around a single algorithmic choke-point can double integration—or collapse it to zero

*Study:* [`org_frontier/studies/causal_bottleneck_hourglass_n4/`](../../org_frontier/studies/causal_bottleneck_hourglass_n4/)

Many real-world organizations have an hourglass shape: two human inputs (`H1` and `H2`) funnel through a single algorithmic choke-point (`A`) to produce an institutional outcome (`O`), and that outcome feeds back to the humans (`O -> {H1, H2}`). A natural reform is to add a direct human bypass (`H1, H2 -> O`) so people are no longer forced through a single narrow intermediary.

We tested this exact four-node hourglass using exact IIT 4.0 (`pyphi.new_big_phi.sia()`) across **75 networks** and **13,631 exact `sia()` evaluations**, sweeping feedback strength (`f in {0.0, 0.5, 1.0}`), direct bypass strength (`b in {0.0, 0.25, 0.5, 0.75, 1.0}`), noise (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), and three decision rules (`AND`, `XOR`, `MAJ`).

## What happened

1. **No feedback, no integration.** When institutional feedback is cut (`f = 0.0`), every single hourglass—pure or bypassed, across all 15 `(rule, b)` settings—scores **`0.000000`** bits at both the whole-system and subset levels. A one-way funnel never forms an integrated whole.
2. **Bypassing the choke-point helps or hurts depending on the rule:**
   - Under **`XOR`** (parity), adding full direct human channels (`b = 0.0 -> 1.0` at `f = 1.0, eps = 0.05`) **exactly doubles** whole-system `Phi_4` from **`0.208351`** to **`0.416703`** bits (`+100.0%`), and the 4-node system stays the winning complex in `100.0%` of positive states.
   - Under **`AND`** (unanimity), full bypass lifts `Phi_4` modestly from **`0.094279`** to **`0.102561`** bits (`+8.8%`, peaking at `b = 0.50` with `0.124788` bits).
   - Under **`MAJ`** (majority vote), full bypass **collapses whole-system `Phi_4` from `0.087739` to `0.000000` bits (`-100.0%`)**. Because a 3-input majority over `(H1, H2, A)` makes the choke-point `A` redundant whenever the two humans agree, the whole four-node system breaks apart and a smaller human–outcome sub-complex takes over (`WinPhi = 0.191630` bits).
3. **Who sits inside the winning complex flips completely.** In the pure hourglass (`b = 0.0`, pooled across all three rules at `f = 1.0, eps = 0.05`), the algorithmic choke-point `A` sits inside **`100.0%`** of positive winning complexes, while individual humans average **`61.1%`** (a `+38.9` percentage-point advantage for `A`). At full bypass (`b = 1.0`), `A` inclusion drops to **`38.5%`** while human inclusion rises to **`65.4%`**—reversing the gap to `-26.9` percentage points.
4. **Noise lowers integration smoothly across all six corners.** Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`, whole-system `Phi_4` is monotonically non-increasing in all 6 corner-rule series and hits `0.000000` at `eps = 0.50`. At `eps = 0.0`, deterministic unreachable subset states cut evaluable subset coverage down to `24.4%–38.6%`.

## PyPhi 4.0 check

All 6 pre-registered hypotheses (`H1–H6`) were supported, and our controls verified zero PyPhi modifications (`0/77` `.py` files), exact analytic connectivity (`75/75`), and clamped node-relabeling invariance across all 24 permutations of `S_4` (`max_clamped_asym = 6.66e-16`). At the same time, the study reproduced **8 of 9** upstream PyPhi 4.0 defects—including **675** negative raw `sia.phi` values (min `-2.260060`), **509/1,104** raw relabeling asymmetries (max `0.691271`), and **721** live `StateUnreachableError` pickle doublings—all logged with exact `file:line` references in `results/pyphi_audit.json`.
