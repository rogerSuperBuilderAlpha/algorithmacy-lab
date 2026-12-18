# When Automated Load-Shedding Takes Over the Grid, a Manual Override Button Isn't Enough

*Study: [`org_frontier/studies/algorithmic_electric_grid_demand_response_n4/`](../../org_frontier/studies/algorithmic_electric_grid_demand_response_n4/)*

Modern electric grids are moving fast toward automated demand response: smart thermostats, rooftop solar inverters, and EV chargers wired directly into utility software and regional grid operators. When a heat wave hits, an automated load-shedding AI can cut residential power in milliseconds without waiting for a homeowner or a control-room operator to pick up the phone.

The standard reassurance is simple: *keep a manual override in the loop.* Let households opt out and let utility operators countermand the AI.

We tested whether that reassurance actually holds up using exact Integrated Information Theory (IIT 4.0) via PyPhi across **135 four-actor grid networks** (**22,244** exact subsystem evaluations). Our four actors are the **Household Prosumer (`H`)**, the **Utility Grid Operator (`G`)**, the **Automated Load-Shedding AI (`A`)**, and the **Regional ISO/Regulator (`R`)**. We swept automation weight $a$ from `0.0` to `1.0`, manual override weight $o$ from `0.0` to `1.0`, and three decision rules: unanimous consensus (`AND`), parity/difference-sensitive coordination (`XOR`), and majority vote (`MAJ`).

---

## 1. Automation Expels Humans Earlier Than Expected

Without manual override ($o = 0.0$), the grid flips cleanly from one two-actor loop to another:

- At $a = 0.0$ and $a = 0.25$, the manual loop between Household `H` and Utility Operator `G` uniquely wins **100% (16/16)** of states.
- By **$a = 0.50$**, the system snaps. The automated loop between the AI `A` and the Regional ISO `R` takes over **100% (16/16)** of states across all three rules (`AND`, `XOR`, `MAJ`).
- At full automation ($a = 1.0, o = 0.0$), `{A, R}` wins **16/16** states with mean $\Phi = 1.671429$ bits, while Household `H` and Utility Operator `G` drop to **0.00%** inclusion and whole-grid 4-node integration $\Phi_4$ collapses to **0.000000** bits.

The household and the utility operator still receive commands from the AI and the ISO, so on an org chart they look connected. Causally, they are downstream endpoints with no return path. They are outside the system that is actually coordinating the grid.

---

## 2. The Surprise: Full Manual Override Still Fails Under `AND`

Before running PyPhi, we predicted (`H2`) that turning manual override all the way up ($o = 1.0$) under full automation ($a = 1.0$) would bring both Household `H` and Utility Operator `G` back above 50% inclusion under all three decision rules.

**That prediction was refuted.**

At $(a = 1.0, o = 1.0, \varepsilon = 0.05)$:
- Under **`XOR`**, both `H` and `G` recover to **100.00%**, and the full 4-actor grid `{H, G, A, R}` uniquely wins **100.00% (8/8)** of positive-$\Phi$ states (mean $\Phi_4 = 0.416703$ bits).
- Under **`MAJ`**, `H` and `G` recover to **60.00%** each, but the 4-actor grid never wins as a single whole (**0.00%** unique 4-node wins; mean $\Phi_4 = 0.047140$ bits). Instead, it splits across smaller pairs and triads.
- Under **`AND`**, even full manual override fails to keep humans in the loop: `H` inclusion reaches only **44.44%** and `G` reaches only **33.33%** across the 9 positive-$\Phi$ states (with 3 tied states and 6 unique wins fractured across `AR`, `HA`, `GR`, and `HG`).

Why? Because `AND` only fires when every input agrees on `1`. Whenever any actor is at `0`, the other actors' overrides cannot move the needle. Wiring an override button into a unanimous-consent rule does not create a unified four-party grid; it creates a fragile patchwork of competing pairs.

---

## 3. Across the Whole Grid, Rule Choice Beats Wiring

Across all 25 $(a, o)$ combinations at $\varepsilon = 0.05$, mean 4-node integration $\Phi_4$ strictly ordered:

- **`XOR`:** `0.044015` bits
- **`AND`:** `0.023112` bits
- **`MAJ`:** `0.014517` bits

And across all 12 anchor noise curves ($\varepsilon \in \{0.01, 0.05, 0.15, 0.30, 0.50\}$), integration decayed monotonically to `0.000000` bits at $\varepsilon = 0.50$. All three methodological controls—decoupled null (`C1`), exact node-relabeling clamped invariance (`C2`), and maximum-noise collapse (`C3`)—passed cleanly.

---

## 4. What Our Run Caught Inside PyPhi 4.0

Following our standing lab rule to audit PyPhi itself after every experiment (without touching any of the 77 installed files on disk; SHA-256 verified unchanged before and after), this run reproduced **10 out of 10** upstream PyPhi 4.0 defects with exact file and line citations:

1. **Negative raw `sia.phi`:** `2,416` of `22,244` exact `sia()` calls returned negative values, down to `-2.367170` bits (`pyphi/new_big_phi/__init__.py:297-413`).
2. **Raw relabeling asymmetry:** Reversing node labels $(H,G,A,R) \to (R,A,G,H)$ with zero TPM error produced `71` raw `sia.phi` discrepancies up to `0.818595` bits (though clamped $\Phi$ had `0` discrepancies).
3. **Round-trip float drift mutating `infer_cm()`:** Converting `sbn -> sbs -> sbn` introduced `2.22e-16` drift that injected **480 false edges** across **75/75** main-grid networks (`pyphi/convert.py:218-391; pyphi/tpm.py:478-488`).
4. **Silent `cm=None` and `1e-9` ghost-edge slowdowns:** Omitting `cm` slowed sparse runs by **`15.47x`** with `0.414094`-bit raw drift, and a single `1e-9` ghost perturbation injected 3 false edges and slowed runs by **`17.76x`**.
5. **Live `NullPhiStructure` crash & API bugs:** `maximal_complex()` flipped a winner on relabeling (`1/48`) and returned `NullPhiStructure` (`6/48`) lacking `.node_indices`; `ExplicitTPM.conditionally_independent()` raised `ValueError` on valid 2D TPMs; `StateUnreachableError` doubled its error string across `ProcessPoolExecutor` pickling (`58 -> 104` chars); and `_cut_matrices(4, symmetric=True)` returned `32/63` asymmetric matrices.

---

## Takeaway

If you automate electric grid load-shedding, a manual override switch is necessary—but not sufficient. By 50% automation without override, households and grid operators are already expelled from the active coordination core. And even with 100% override wired back in, a unanimous `AND` rule still leaves households and operators outside the winning complex more than half the time. Keeping humans causally inside an automated grid depends not just on whether they have a button, but on the logic rule that combines their signal with the machine's.
