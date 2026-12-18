# When Humans and the Algorithm Demand Opposite Thresholds, the System Splits in Two

**Study**: [`org_frontier/studies/threshold_quorum_spectrum_n4/`](../../org_frontier/studies/threshold_quorum_spectrum_n4/)  
**Date**: 2026-12-18  
**Method**: Exact IIT 4.0 (`pyphi.new_big_phi.sia()`), 78 unique 4-node networks, 13,728 `sia()` calls  

---

## The Question

Picture four parts of one system: two human peers (`H1`, `H2`), an algorithmic node (`A`), and an outcome node (`O`). Each part switches on only when enough of the parts it listens to are on. The number it needs is its **threshold**, or quorum:

- **1** means OR: any one input being on is enough.
- **2** means majority: at least two inputs must be on.
- **3** means AND: all three inputs must be on.

We gave the humans one threshold and the algorithm and outcome another, and tried all nine combinations. We did this on two wirings: everyone reads everyone else (`K_4`), and everyone also reads themselves (`K_4+`, self-memory). We also tried full coupling and half-strength coupling, and swept the noise on the corner cases. For each network we computed exact $\Phi$ for every group of 2, 3, or 4 nodes in every state.

---

## What Happened

**What matters is whether humans and the algorithm use the same kind of threshold. When they agree on an extreme (all OR, or all AND), the whole four-part system holds together. When they use opposite extremes, the system splits into a human pair and an algorithm–outcome pair.**

Whole-system $\Phi_4$ in bits (mean over 16 states, 5% noise, full coupling), `K_4`:

| Human threshold | Algorithm = 1 (OR) | Algorithm = 2 (MAJ) | Algorithm = 3 (AND) |
|---|---:|---:|---:|
| 1 (OR) | **0.518736** | 0.058215 | 0.000000 |
| 2 (MAJ) | 0.058215 | 0.476421 | 0.058215 |
| 3 (AND) | 0.000000 | 0.058215 | **0.518736** |

1. **Opposite thresholds split the system.** When humans use OR and the algorithm uses AND, or the reverse, the whole system scores exactly `0.000000`. The winning groups are the human pair `{H1, H2}` in 3 states and the algorithm–outcome pair `{A, O}` in 3 states.
2. **Majority does not win.** We predicted that all-majority would beat all-OR and all-AND. At full coupling it does not (`0.476421` against `0.518736`). At half coupling it does (`0.100817` against `0.078054`).
3. **OR and AND are mirror images.** Flipping every yes and no turns an all-OR system into an all-AND system. Their $\Phi$ values match in every group and state, to within `10^{-15}`. On `K_4+` the mirror of OR is AND over four inputs, and those matched too.
4. **Self-memory hurts selectively.** Adding self-loops leaves all-OR unchanged (`0.518736`) but drops all-"at least 3" to `0.000000`. Six of the nine combinations fell; three did not, so the prediction that self-loops always lower integration failed.
5. **Strict human thresholds do not push humans out.** On `K_4`, the human pair is in every winning group equally often under permissive and strict human thresholds (`0.270130` each). Human majority thresholds give the highest inclusion (`0.533333`).

Of six pre-registered hypotheses, three held (`H2`, `H3`, `H6`) and three did not (`H1`, `H4`, `H5`).

---

## PyPhi 4.0 Upstream Audit (8/10 Defects Reproduced)

Running against pinned PyPhi `1.2.1.dev1470+gb78d0e342`, with all 77 `site-packages/pyphi/**/*.py` files verified unchanged, reproduced 8 of 10 known upstream defects, including:
- `1,766 / 13,728` negative raw `sia.phi` values (minimum `-3.883057` bits),
- `346 / 5,104` raw asymmetries under symmetry relabelings, up to `1.632603` bits, while the clamped values stayed invariant in all `5,104` checks,
- mirror-image (OR/AND dual) networks that agree on clamped $\Phi$ but differ in raw `sia.phi`,
- a `1e-9` ghost self-loop that shifts raw $\Phi$ by up to `0.635228` bits,
- `maximal_complex()` returning 62 singletons, 102 `NullPhiStructure` errors, and 60 winner flips under reversal across 288 states,
- `1,084` unreachable-state errors whose message is doubled when passed between processes.

Full numbers are in [`FINDINGS.md`](../../org_frontier/studies/threshold_quorum_spectrum_n4/FINDINGS.md).
