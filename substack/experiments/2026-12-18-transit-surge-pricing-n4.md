# When Surge Pricing Takes Over Public Transit, Fare Caps Alone Don't Bring Commuters Back

When a city hands dynamic transit pricing and congestion routing over to an algorithm, what happens to the riders and the municipal regulator? And if the city later bolts on a fare cap or equity override, does that restore commuters to the decision loop?

We tested this exact question using Integrated Information Theory (IIT 4.0) and PyPhi on a 4-party transit system: **Commuter (`C`)**, **Public Transit Operator (`O`)**, **Dynamic Pricing/Routing Algorithm (`A`)**, and **Municipal Regulator (`R`)**. Across **135 parameter regimes** and **22,185 exact IIT 4.0 `sia()` evaluations**, we swept algorithmic pricing delegation (`p` from `0` to `1`) against municipal cap/override strength (`r` from `0` to `1`) under three governance rules: veto consensus (`AND`), mismatch/synergy (`XOR`), and inertial majority (`MAJ`).

## 1. The Algorithmic Takeover Cliff

With no municipal cap (`r = 0.0`), the commuter's role in the system's winning causal core does not fade out smoothly—it falls off a cliff between `p = 0.50` and `p = 0.75`:
- At `p = 0.00` (pure public transit), commuters and the operator (`{C, O}`) form the unique winning core on **100% (16/16)** of positive states.
- At `p = 0.50` (half-delegated), commuter inclusion drops to **75%** across all three rules.
- At `p = 0.75` and `p = 1.00` (full algorithmic surge pricing), commuter inclusion hits **0.0%**. The operator–algorithm dyad `{O, A}` uniquely wins **100% (16/16)** of positive states across `AND`, `XOR`, and `MAJ`. Riders become pure price-takers, and the regulator is absent.

## 2. Why Fare Caps Fail Under Veto and Inertial Majority Rules

Before running any code, we pre-registered the expectation (`H2`) that turning on full municipal cap and override authority (`p = 1.0, r = 1.0`) would restore commuters to more than half of positive states across all three rules. **The data refuted that prediction.**

- Under **`XOR`** (where operator, algorithm, and regulator respond to disagreement between signals), full municipal override restores commuter inclusion to **100.0% (16/16)** and binds all four parties into a unique whole-system complex `{C, O, A, R}` on **100.0% (16/16)** of positive states (mean clamped `Phi_4 = 1.508465` bits).
- Under **`AND`** (veto/consensus), full municipal override lifts commuter inclusion to only **10.0% (1/10 positive states)** and produces **0.0%** unique 4-node wins (mean clamped `Phi_4 = 0.094279` bits).
- Under **`MAJ`** (majority with institutional inertia), full municipal override lifts commuter inclusion to only **22.22% (2/9 positive states)**, and whole-system `Phi_4` stays at **0.000000 bits** across the entire 5×5 grid.

Across the full 5×5 grid at `eps = 0.05`, mean whole-system integration strictly orders **`XOR (0.110954) > AND (0.012965) > MAJ (0.000000)`** bits, and all 12 noise-sweep curves decay monotonically to `0.0` at `eps = 0.50`.

The practical lesson for transit governance is direct: **adding a municipal override switch is not enough if the underlying decision rule is a veto (`AND`) or an inertial majority (`MAJ`).** Unless the regulator, operator, and algorithm actively respond to mismatches between rider impact and surge triggers, the causal core stays closed around a smaller subset and riders stay on the outside.

## 3. What Our Instrument Audit Caught in PyPhi 4.0

Running this study against unmodified PyPhi (`b78d0e342`) also turned up **9 of 10** tested upstream software issues—including one caught directly by our node-relabeling control (`C2`):
- Reversing the node labels `(C, O, A, R) -> (R, A, O, C)` on `MAJ (p = 1.0, r = 1.0, eps = 0.05)` flipped `Subsystem.sia().phi` on `{A, R}` from **`-0.281769`** to **`+0.387447` bits** (`|Delta Phi| = 0.669216` bits) on two states where PyPhi's cause repertoire had a 2-way tie (`PYPHI-TRANSIT-10`). All 64 `AND`/`XOR` states and 30/32 `MAJ` states were exact.
- Across the full run, `2,759 / 22,185` calls (`12.44%`) returned negative `sia.phi` (min `-4.473492`), omitting `cm` caused a **17.084×** slowdown and `0.394479`-bit drift, `sbn2sbs -> sbs2sbn` round-trip drift (`2.22e-16`) injected **337 false edges** across **75/75** networks in `infer_cm()`, and `maximal_complex()` returned **20/96** 1-node singletons.

Full code, CSVs, and PyPhi audit reproducers: [`org_frontier/studies/algorithmic_dynamic_surge_pricing_transit_n4/`](../../org_frontier/studies/algorithmic_dynamic_surge_pricing_transit_n4/FINDINGS.md).
