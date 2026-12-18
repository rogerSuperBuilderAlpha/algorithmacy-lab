# When the Tractor Listens Only to the Platform: Measuring Precision-Agriculture Lock-In

When a farm adopts an AI prescription platform tied directly to a seed and chemical supplier, who is still part of the decision?

We modeled a four-party precision-agriculture system—a **Farmer (`F`)**, an **Agronomist (`G`)**, a **Field Sensor & AI Prescription Platform (`S`)**, and an **Input/Seed Supplier (`I`)**—using exact Integrated Information Theory (IIT 4.0) in PyPhi. Across `150` network configurations and `24,818` exact subsystem integration (`sia`) evaluations, we varied two knobs:

- **Closed-loop prescription lock-in (`p` from `0.0` to `1.0`):** as `p` rises, the platform and supplier tighten into a closed loop and the farmer's equipment executes prescriptions automatically.
- **Open-data farmer–agronomist override (`o` from `0.0` to `1.0`):** as `o` rises, the farmer and agronomist share open sensor exports directly and feed override signals back into the platform.

We tested all combinations across three coordination rules (`AND`, `XOR`, and `MAJ`) at `5%` noise (`eps = 0.05`), along with noise sweeps from `1%` to `50%`, deterministic zero-noise anchors, and three sanity controls (decoupling the farmer, relabeling all four nodes, and collapsing to maximum noise). All three controls passed cleanly.

## What Happened

### 1. Full lock-in expels both the farmer and the agronomist—every time
At full prescription lock-in with no override (`p = 1.0, o = 0.0, eps = 0.05`), the platform–supplier pair `{S, I}` captured **100.0%** of every positive state as the unique winning complex under all three rules (`4/4` in `AND`, `8/8` in `XOR`, `4/4` in `MAJ`). Both the Farmer (`F`) and the Agronomist (`G`) dropped to **0.0% inclusion**, and whole-system integration `Φ_4` fell to `0.000000`. The zero-noise deterministic anchors showed the exact same complete capture (`2/2` positive reachable states in every rule).

### 2. Adding an open-data override does not re-integrate the four-party system—and under `XOR`, it fails to bring the farmer back at all
We predicted that turning on full open-data override (`p = 1.0, o = 1.0`) would restore farmer inclusion to at least `50%` across all three rules while failing to re-integrate the full four-party system. Only half of that prediction held:

- **No four-party re-integration:** unique 4-node wins stayed at **0.0%** in all three rules. Even with open-data feedback back into the platform, the farm never re-formed a single integrated four-party whole.
- **Farmer recovery depended heavily on the coordination rule:** under `MAJ`, farmer inclusion rose to **55.6%** (`5/9` positive states, with the human `{F, G}` pair winning `4/9` vs `{S, I}` `3/9`). Under `AND`, farmer inclusion reached only **40.0%** (`2/5`, with `{S, I}` still winning `3/5`). And under `XOR`, farmer inclusion stayed at **0.0%** (`0/4`): the vendor–platform loop `{S, I}` still won `100%` of positive states. Surprisingly, under `XOR`, a *partial* override (`o = 0.50`) gave higher farmer inclusion (`27.3%`, `3/11`) than a full override (`o = 1.00`, `0.0%`).

### 3. Whole-system integration ordered `XOR > AND > MAJ`, and noise decayed it smoothly
Across the 75-cell main grid, mean whole-system `Φ_4` ordered **`XOR` (`0.236860`) > `AND` (`0.084528`) > `MAJ` (`0.030971`)**, refuting our pre-registered `XOR > MAJ > AND` guess. Across all 25 `MAJ` cells at `eps = 0.05`, the four-party system never once won outright (`0/330` positive states), compared to `5/214` in `AND` and `64/323` in `XOR`. At the open baseline `(p = 0.0, o = 0.0)`, increasing noise from `1%` to `50%` reduced mean `Φ_4` strictly monotonically in every rule down to `0.000000`.

## What We Found Inside PyPhi 4.0

Following our standing rule to audit the solver after every experiment, we logged and empirically reproduced **10 upstream PyPhi 4.0 issues** in `results/pyphi_audit.json`, including:
- `maximal_complex()` returning a `NullPhiStructure` object with no `.node_indices` attribute on `32` zero-phi states (raising `AttributeError` on polymorphic callers—a bug we hit organically during this run),
- `maximal_complex()` returning 1-node singletons on `48` states and flipping tied winners under cyclic node relabeling on `19/112` positive states,
- `sbn2sbs -> sbs2sbn` floating-point round-trip drift (`2.22e-16`) causing `ExplicitTPM.infer_cm()` to mutate `46/75` main-grid networks and inject `127` false edges,
- `5,584` negative raw `sia.phi` values (down to `-3.408413` bits), and a `12.81×` slowdown when `cm=None` is passed instead of the exact connectivity matrix.

## Study Files

Every number in this post comes directly from [`org_frontier/studies/algorithmic_crop_precision_agriculture_n4/`](../../org_frontier/studies/algorithmic_crop_precision_agriculture_n4/) (`hypotheses.md`, `study.py`, `FINDINGS.md`, `results/grid_results.csv`, `results/summary.json`, and `results/pyphi_audit.json`).
