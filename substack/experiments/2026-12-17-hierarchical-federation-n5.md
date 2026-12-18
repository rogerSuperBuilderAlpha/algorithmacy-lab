# Why Connecting Workers Unifies a Two-Tier Organization While Connecting Managers Splits It Apart

*Plain-language summary of [`org_frontier/studies/hierarchical_federation_n5/`](../../org_frontier/studies/hierarchical_federation_n5/).*

Suppose you run a five-person, two-tier organization: two frontline workers (`A1` and `A2`), each reporting to a local manager (`L1` and `L2`), who both report to a central headquarters (`P`). Everyone sends signals up and down the chain with some noise.

Now you want the whole five-person organization to act as a single integrated unit—not as two separate local offices, and not as a headquarters clique detached from the field. If you can add one horizontal link across the org chart, **who should you connect: the two managers (`L1 <-> L2`), the two frontline workers (`A1 <-> A2`), or both?**

We tested all four designs—a strict **Tree**, **Bridged-Managers**, **Bridged-Workers**, and a **Ring-with-Hub** (both horizontal links)—using exact Integrated Information Theory (IIT 4.0) in PyPhi (`b78d0e342`, with the lab's stub `graphillion` module, which is not called during these calculations). Across 125 parameter combinations, four decision rules (majority/copy, unanimous `AND`, contrast/parity `XOR`, and disjunctive `OR`), and all 32 system states, we scored not only the five-person whole but all 26 non-trivial subgroups to see which group actually forms the organization's main integrated core.

## 1. A strict hierarchy never integrates as a whole

In the strict **Tree** (`A1 <-> L1 <-> P <-> L2 <-> A2`), the five-person whole was the main integrated core in **0 out of 384** positive states (**0.0%**). Its whole-organization integration averaged just **8.9%** of the strongest subgroup's score. Instead, the hierarchy fractured into local manager-worker pairs (`{A1, L1}` or `{A2, L2}`), which won **58.9%** of states. Every link in a strict tree is a single-point bottleneck, so local pairs always beat the full chain.

## 2. Connecting the managers hurts whole-organization integration

Adding a horizontal link between the two managers (**Bridged-Managers**) *lowered* average five-person integration by **20.8%** relative to the strict Tree (**0.0230** vs **0.0291** bits). Why? Because connecting `L1` and `L2` leaves the two workers hanging off the outside while creating a tight two-manager shortcut (`{L1, L2}`, which captured **20.8%** of states overall and **43.8%** under balanced `XOR`). Under majority/copy rules, manager bridging did pull integration onto the three-person management triad `{L1, P, L2}` (**18.8%** vs **0.0%** in the Tree), but it never unified the whole five-person group (**1.0%** overall).

## 3. Connecting the workers is the only link that unifies the whole

Connecting the two frontline workers (**Bridged-Workers**, `A1 <-> A2`) closes the outer loop (`A1-L1-P-L2-A2-A1`) with no dangling leaves and no inner shortcut to steal integration away from the whole. Across the main sweep, **Bridged-Workers** beat every other architecture:
- **+51.1%** higher average five-person integration than the Tree (**0.0440** vs **0.0291** bits),
- **+90.8%** higher than Bridged-Managers (**0.0230** bits), and
- **+46.2%** higher than Ring-with-Hub (**0.0301** bits).

Under balanced `XOR` coordination, **Bridged-Workers** made the full five-person organization the main integrated core in **50.0%** of states (16/32, averaging **0.2741** bits). Under unanimous `AND` (and disjunctive `OR`), it reached a peak of **2.2188** bits—more than double any other design.

## 4. Adding *both* links backfires

You might expect **Ring-with-Hub** (connecting both managers and workers) to do best. Instead, adding the manager link on top of worker bridging *cut* average five-person integration by **31.6%** (**0.0301** vs **0.0440** bits) and cut five-person core dominance from **5.2%** to **2.9%**, because lateral pairs (`58.9%`) and the four-person ring without HQ (`{A1, L1, L2, A2}`) outcompeted the full five-person group. Even more dramatically, under majority/copy rules, **Ring-with-Hub** collapsed five-person integration by **10.8×** (to **0.0030** bits, and exact **0.0000** with zero noise), because three-input majority at the managers makes headquarters redundant whenever a worker and the other manager agree.

## 5. Two-way balance and low noise matter enormously

- **Two-way balance beats one-way command:** Balanced upward and downward coupling (`0.9, 0.9`) averaged **0.0738** bits—**6.0×** higher than bottom-up reporting (`0.9, 0.4`: **0.0123** bits) and **8.6×** higher than top-down command (`0.4, 0.9`: **0.0086** bits).
- **Noise always erodes integration:** Raising execution noise from `1%` to `30%` reduced five-person integration monotonically in all **8 of 8** architecture-rule series, wiping out **73.5% to 88.3%** of the score.
- **What we found in PyPhi along the way:** While auditing exact symmetries, we uncovered a new PyPhi bug: flipping every `0` and `1` simultaneously (`AND` vs `NOISY_OR`) with identical node ordering changed PyPhi's returned negative `Phi` by **0.0622** bits because tied maximal cause states reverse order under bit-flip and trigger different early-exit cuts (zero effect on positive `Phi`). Full details and reproducers are in `results/pyphi_audit.json`.
