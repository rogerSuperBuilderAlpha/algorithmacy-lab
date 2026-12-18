# XOR Ignores Devil's Advocates, AND and Majority Do Not

**Study**: [`org_frontier/studies/inhibitory_vs_excitatory_coupling_n4/`](../../org_frontier/studies/inhibitory_vs_excitatory_coupling_n4/)  
**Date**: 2026-12-18  
**Method**: Exact IIT 4.0 (`pyphi.new_big_phi.sia()`), 105 unique 4-node networks, 18,480 `sia()` calls  

---

## The Question

Picture two humans (`H1`, `H2`), an algorithm (`A`), and a shared outcome (`O`) linked in a loop: `H1` influences `H2`, `H2` influences `A`, `A` influences `O`, and `O` feeds back to `H1`. There are also cross-links between `H1` and `A`, and between `H2` and `O`.

Most links are **excitatory**: when the source says "yes", it pushes the target toward "yes". Some links are **inhibitory**: the source's "yes" pushes the target toward "no". An inhibitory link acts like a devil's advocate, a party whose role is to contradict.

We varied how many of the four loop links are inhibitory ($k = 0$ to $4$) and how strongly they invert ($	ext{inh} = 0$, $0.5$, $1$). At $	ext{inh} = 0.5$ an inhibitory link stops carrying information at all. We ran three rules for combining a node's two inputs (`AND`, `XOR`, majority `MAJ`), then measured exact integrated information $\Phi$ for every group of two or more nodes.

---

## What Happened

Three of six pre-registered hypotheses held. The main result: **the effect of dissent depends on the rule.**

1. **`XOR` does not care about signs (H1 supported).**  
   With full inversion, `XOR` gives the same whole-system $\Phi_4 = 0.683140$ bits for every $k$ from 0 to 4. The full set of $\Phi$ values across all groups and states is identical too. With an odd number of inhibitory links, the values are only shuffled among states, because flipping signs is equivalent to renaming some nodes' "yes" and "no". `XOR` only tracks whether inputs differ, so inverting an input does not remove information.

2. **`AND` loses integration as soon as dissent appears (H2 supported).**  
   `AND` drops from `0.347365` bits with no inhibitory links to `0.039702` with one, and to `0.000000` with two or more.

3. **Dissent does not rescue `MAJ` (H3 refuted).**  
   We expected majority voting to gain from dissent. Instead, one, two, or three inhibitory links drive `MAJ`'s $\Phi_4$ from `0.083935` to `0.000000`. With all four links inhibitory, `MAJ` returns exactly to `0.083935`, because inverting every loop input is equivalent to swapping "yes" and "no" for `H2` and `O`.

4. **Even versus odd is not the dividing line (H4 refuted).**  
   `AND` with two or four inhibitory links (even, "balanced") averages `0.000000` bits, below the `0.019851` average for one or three (odd, "frustrated"). What matters is whether inhibitory links exist, not their parity. The overall rule ordering was as predicted: `XOR` (`0.500969`) > `AND` (`0.172185`) > `MAJ` (`0.048185`).

5. **Half-strength inhibition is worst for `XOR`.**  
   At $\text{inh} = 0.5$, an inhibitory input is a constant $0.5$. For `XOR`, a constant input makes the output constant too, so the target's other input stops mattering. With even one such link, `XOR` has $\Phi = 0$ for every group in every state.

6. **A little noise can raise measured integration (H5 refuted).**  
   Four of twelve noise curves, all `AND`, rise from $\varepsilon = 0.0$ to $\varepsilon = 0.01$ before falling to `0.0` at $\varepsilon = 0.50$. With no noise, 863 subsystem states cannot be reached, and PyPhi treats them as zero.

---

## PyPhi 4.0 Upstream Audit (8/10 Defects Reproduced)

On pinned PyPhi `1.2.1.dev1470+gb78d0e342` (all 77 PyPhi source files verified unchanged), this study reproduced **8/10** known upstream defects, including 1,271 negative raw `sia.phi` values (minimum `-2.521344` bits), 228/3,168 raw node-relabeling asymmetries (none after clamping negatives to zero), 66 `NullPhiStructure` results that raise `AttributeError`, doubled `StateUnreachableError` messages after pickling, and 32/63 asymmetric "symmetric" cut matrices.

Full numbers and reproduction commands are in [`FINDINGS.md`](../../org_frontier/studies/inhibitory_vs_excitatory_coupling_n4/FINDINGS.md).
