# General-Graph GF(2) Invertibility Law & Creeping Cooptation (n = 12, 16, 20)

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`pyphi.iit4_2026`, `FactoredTPM`, `EXACT` at `n = 12`, `UPPER_BOUND` at `n = 16, 20`).

## Main Results (All 3 Pre-Registered Hypotheses Confirmed)
1. **64 sparse organizational graphs** (16 Watts-Strogatz, 16 Erdős-Rényi, 16 hierarchical multi-tier with feedback, 16 random 3-regular; `n in {12, 16, 20}`, noisy-XOR `eps = 0.15`):
   - **Non-strongly-connected graphs (19/64):** `max(mean_phi) = 0.0` (strong connectivity is a hard topological prerequisite).
   - **H1 confirmed — Full-rank strongly connected graphs (14/45):** **1.0000 (100%)** mean random-state positive `phi_s` coverage and **1.0000 (100%)** `d = 1` survival (`mean_phi = 0.1748`), even when asymmetric and non-regular.
   - **H2 confirmed — Exact `2^{-nullity}` scaling law across strongly connected graphs (45/64):**
     - `nullity = 0` (14 graphs): predicted `1.0000` vs observed **`1.0000`**
     - `nullity = 1` (26 graphs): predicted `0.5000` vs observed **`0.4880`**
     - `nullity = 2` (4 graphs): predicted `0.2500` vs observed **`0.2344`**
     - `nullity = 3` (1 graph): predicted `0.1250` vs observed **`0.1250`**
     - **Pearson `r = 0.9484`, `R^2 = 0.8982`, `MAE = 0.0583`.**
2. **H3 confirmed — Creeping Cooptation (`n = 16` 3-tier hierarchical governance graph, severing 8 return edges one by one):**
   - **Stage 1 (Algebraic rank drop, step 0 → 1, `rank: 16 → 15`, still strongly connected):** random coverage halves (`24/24 → 13/24`), `d = 1` halves (`8/8 → 4/8`), `mean_phi` halves (`0.3048 → 0.1494`), and stays on the ~50% plateau through step 5 (`3` return edges left).
   - **Stage 2 (Topological strong-connectivity loss, step 6, `sccs: 1 → 2` while `rank` is still 15):** instant total collapse to `rand = 0/24`, `d1 = 0/8`, `mean_phi = 0.0000`, `partition_score = 0.0000`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
