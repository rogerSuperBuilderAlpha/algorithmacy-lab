# Even a small feed bias cuts out the rest of the creators—and chasing the feed cuts out the user

When a platform's feed ranks creators for a user, who actually forms a single coordinated whole? We tested a five-part creator–feed–user system—three creators (`C1, C2, C3`), one algorithmic feed (`F`), and one user (`U`)—using exact Integrated Information Theory (`IIT 4.0`, `Φ_4`) across all 26 groups of size 2 to 5 and all 32 system states (**32 setups, 24,128 exact `Φ_4` calculations**).

Three clear results came out of the run.

## 1. Any tilt toward a top creator immediately locks out the other two

Under our winner-take-all feed (`WinnerTakeAll_Top1`), the feed weights Creator 1 by `α` and splits the rest `(1 - α)/2` between Creators 2 and 3.

- At exact symmetry (`α = 1/3`), all three creator–feed–user triads tie (`Φ_4 = 0.184966` bits), already outscoring the full 5-part ecosystem (`0.055930` bits).
- The moment `α` rises even slightly to **`0.45`**, the favored triad `{C1, F, U}` becomes the **unique** strongest unit on **32 out of 32 states (100%)**, and stays at 100% all the way to `α = 1.0`.
- Meanwhile, whole-ecosystem integration `Φ_4` drops strictly step by step (Spearman `ρ = -1.0000`), from `0.013983` at `α = 1/3` down to `0.000000` at `α = 1.0`.

The same pattern held when we swept a softmax exploration temperature `T` from `0.05` to `10.0` on fixed creator scores `(1.0, 0.5, 0.0)`. There was **no** sweet-spot exploration temperature `T*`: whole-system integration rose monotonically toward uniform curation (`0.000000 -> 0.013230`), and `{C1, F, U}` still captured **100% of states** at every finite temperature we tested.

## 2. Contrast holds the whole ecosystem together; consensus does not

We compared two symmetric feeds that treat all three creators equally:

- **Trending majority (`MAJ`)**, which amplifies whenever at least two of three creators are active, produced **`0.000000`** whole-ecosystem integration on **all 32 states** (and on all 8 reachable states in the noise-free deterministic check). It always fractured into tied 3-part sub-triads (`24/32` states) or nothing (`8/32`).
- **Diversity parity (`XOR`)**, which amplifies novel contrast across the three creators, was the **only** regime that ever made all five parts hang together as a unique whole: **8 of 32 states (25.0%)** under `5%` noise (peak `0.208898` bits, mean `0.052225`) and **8 of 8 reachable states (100%)** in the noise-free check (`0.250000` bits).

## 3. When creators react to the feed itself, the user gets cut out

In our baseline setup, creators responded only to user engagement (`U`). When we added direct feedback from the feed's trending signal (`F`) so creators responded to `0.5 U + 0.5 F`, two things happened at once:

- Whole-ecosystem integration dropped by **77.2%** on both `Diversity_Parity` (`0.052225 -> 0.011916`) and uniform curation (`0.013983 -> 0.003191`).
- **The user `U` vanished from 100% of winning cores across every single regime.** Winner-take-all collapsed from `{C1, F, U}` to `{C1, F}` (32/32 states), majority collapsed from tied `{Ci, F, U}` triads to tied `{Ci, F}` pairs (24/32), and even `Diversity_Parity` shrank from the 5-part `{C1, C2, C3, F, U}` to the 4-part `{C1, C2, C3, F}` (8/32).

Once creators optimize for the feed alongside the user, the tighter creator–feed loop outscores every loop that passes through the user.

## What we also found in PyPhi 4.0

Running these `n = 5` bottleneck networks surfaced five concrete upstream issues in PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`, run with the local `graphillion` stub which does not affect `sia()`):

1. Leaving `cm=None` builds an all-ones connectivity matrix that disables strong-connectivity pruning, slowing starved winner-take-all networks by **58.43×** (and `Softmax(T=0.05)` spends **6.30 s** across 4 states—**2,099× slower** than `α = 1.0`—just to return `3.18e-10` bits).
2. Negative `sia.phi` early-exit values broke exact creator-relabeling symmetry on **116** symmetric checks (by up to `0.712035` bits) and shifted by `0.595447` bits when we reversed the partition order on `Trending_Majority` state `10000`.
3. `maximal_complex()` silently drops ties across **108** tied states, breaking relabeling symmetry on `3/24` probed states, and returns a `NullPhiStructure` without `.node_indices` on **8/8** decoupled-user states.

Full code, raw tables, controls, and PyPhi audit reproducers are in [`org_frontier/studies/gatekeeper_attention_bottleneck_n5/`](../../org_frontier/studies/gatekeeper_attention_bottleneck_n5/).
