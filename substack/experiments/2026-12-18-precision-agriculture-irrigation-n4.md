# When Autonomous Irrigation Pushes the Farmer Out of the Loop

**Study:** [`org_frontier/studies/algorithmic_precision_agriculture_irrigation_n4/`](../../org_frontier/studies/algorithmic_precision_agriculture_irrigation_n4/)  
**Date:** 2026-12-18

Precision agriculture promises a clean division of labor: soil-moisture sensors and automated valves handle routine watering, while the farmer, the agronomist, and the local water cooperative stay in charge of the bigger picture. We tested that promise with exact Integrated Information Theory (IIT 4.0) on a four-node coordination model: Farmer (`F`), Agronomist (`G`), Autonomous Sensor/Irrigation AI (`A`), and Water Cooperative (`W`).

Across **90 unique sweep networks** (**15,088** exact `sia()` evaluations, **16,848** including controls), we varied two levers: how much irrigation is handed to the autonomous system (`a` from `0.0` to `1.0`) and how strongly the farmer and agronomist can override it (`o` from `0.0` to `1.0`), under three coordination rules (`AND`, `XOR`, and `MAJ`).

## 1. Automation expels human operators before it reaches 100%

When autonomous irrigation runs without manual override (`a = 1.0, o = 0.0, eps = 0.05`), the AI and Water Cooperative form a closed two-node loop `{A, W}` that uniquely wins **100.00% (16/16)** of states across all three rules (`mean max Phi = 1.671429` bits, `mean Phi_4 = 0.000000` bits). Both the Farmer and the Agronomist drop to **0.00%** inclusion in the winning complex.

Crucially, human expulsion does not wait for full automation. By **`a = 0.75`** with `o = 0.0`, `{A, W}` already wins **16/16** states across `AND`, `XOR`, and `MAJ`, reducing `F` and `G` to `0.00%`.

## 2. Partial override is not enough, and the decision rule decides who integrates

Turning manual override back on at `a = 1.0` does not immediately restore the human operators:

- At `o = 0.25`, `{A, W}` still wins **16/16** states across all three rules (`F = G = 0.00%`).
- At `o = 0.50`, `AND` still locks out the farmer and agronomist completely (`0.00%`), `MAJ` recovers only `12.50%`, and `XOR` reaches `25.00%`.
- At `o = 0.75`, `XOR` snaps to **100.00%** unique four-node `{F, G, A, W}` integration (`mean Phi_4 = 1.073028` bits), while `AND` (`21.88%`) and `MAJ` (`31.25%`) still leave `{A, W}` in control.

Even at full override (`a = 1.0, o = 1.0, eps = 0.05`), the three rules separate sharply:
- **`XOR`** forms a unique four-node complex `{F, G, A, W}` on **100.00% (16/16)** of states (`mean Phi_4 = 3.016929` bits; `4.000000` bits at `eps = 0.0`).
- **`AND`** recovers `F` and `G` to `54.55%` across its 11 positive-`Phi` states, but uniquely integrates all four nodes on only **9.09% (1/11)** of them (`mean Phi_4 = 0.518736` bits).
- **`MAJ`** recovers `F` and `G` to `50.00%` across its 14 positive-`Phi` states, yet forms **0.00% (0/14)** unique four-node complexes — every positive state ties across smaller dyads (`mean Phi_4 = 0.476421` bits).

Across the full 75-cell main grid (`eps = 0.05`), mean four-node `Phi_4` orders **`XOR (0.211425) > AND (0.047125) > MAJ (0.030069)` bits**.

## 3. One pre-registered hypothesis failed: noise breaks majority lock-in

We pre-registered that adding noise would reduce `Phi` monotonically on every anchor curve (`H5`). Eight of nine curves obeyed that rule. The ninth — the manual human-cooperative consensus triad `(0.0, 0.0) MAJ` — broke it. At `eps = 0.0`, majority voting locks into consensus with `0.000000` bits across all 4 reachable states. Adding noise unlocks causal leverage: `mean max Phi` rises to `0.137861` at `eps = 0.01`, `0.144067` at `0.05`, and peaks at **`0.147779` bits at `eps = 0.15`**, before decaying to `0.110633` (`0.30`) and `0.000000` (`0.50`).

## 4. What the run caught in PyPhi 4.0

Running the study without touching `site-packages/pyphi/` on disk (all 77 `.py` files verified unchanged by SHA-256) also reproduced **9 of 10** upstream PyPhi 4.0 defects with exact `file:line` locations, including **2,549 / 15,088** negative raw `sia.phi` calls (down to `-3.376189` bits), **56 / 1,584** raw node-relabeling asymmetries up to `0.584115` bits, **75 / 75** `sbn2sbs -> sbs2sbn` round-trip mutations in `ExplicitTPM.infer_cm()` (264 false edges), a **`14.67x`** slowdown with `0.749510`-bit raw drift under `cm=None`, live `StateUnreachableError` message doubling across `ProcessPoolExecutor`, `NullPhiStructure` missing `.node_indices`, and `maximal_complex()` relabeling flips on 4/16 states of `AND (1.0, 1.0)`.
