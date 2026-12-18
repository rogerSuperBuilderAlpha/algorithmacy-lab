# Two Competing Algorithms Can Lock Out Both Their Human Referee and Their Own Environment

*Experiment log — `multi_agent_competing_algorithms_n4` (2026-12-18)*

Most discussions of algorithmic governance picture a single model sitting between people and an outcome. In practice, high-stakes systems increasingly run **two or more competing algorithms** at once—automated repricing bots watching each other's prices, competing routing or trading engines, or dual ranking models reacting to the same market—while a human principal holds nominal tie-break authority on paper.

We tested what happens to organizational coordination in that setup using exact Integrated Information Theory (IIT 4.0, via PyPhi `b78d0e342`).

## The Setup

We built a 4-node system `(H, A1, A2, E)`:
- **`H`** is a Human Principal / Arbitrator.
- **`A1`** and **`A2`** are two symmetrically competing algorithms.
- **`E`** is the Shared Environment / Outcome they both read and act on.

Two knobs control the structure:
- **Inter-algorithm coupling `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`**: how strongly `A1` and `A2` react directly to each other (not just through `E`).
- **Human tie-break authority `h ∈ {0.0, 0.50, 1.0}`**: how much weight `H` has over `A1`, `A2`, and `E` (and how actively `H` monitors both algorithms).

We swept all 45 main-grid combinations across three aggregation rules (`AND`, `XOR`, `MAJ`) at noise `eps = 0.05`, plus 60 additional noise-sweep networks (`105` unique 4-node networks, `23,270` exact `sia()` calls).

## Three Findings That Matter

### 1. Tightly coupled algorithms don't just expel the human—they can expel the environment too
We pre-registered a prediction (`H1`) that at `(c = 1.0, h = 0.0)`, the three-node algorithmic triad `{A1, A2, E}` would win `16/16` states under `XOR` while expelling `H` to `0%`.

`H` *was* expelled to **`0.0%`** across all three rules (`AND`, `XOR`, `MAJ`). Yet our strict `H1` prediction was **refuted** for a more striking reason: under `XOR`, the **2-node competing-algorithm dyad `{A1, A2}`** uniquely won **`16/16` (100%) states** (`mean Φ = 1.402154` bits), beating `{A1, A2, E}` (`0.688776` bits).

As direct coupling `c` increases at `h = 0.0`, the system undergoes a clean phase transition at `c = 0.50`:
- At `c = 0.00`, the algorithms coordinate *through* the environment (`{A1, A2, E}` wins `8/8` positive states).
- By `c = 0.50`, `{A1, A2}` overtakes `{A1, A2, E}` (`11/16` states).
- At `c = 1.00`, `{A1, A2}` captures `16/16` states, locking into a self-referential algorithmic loop that treats even the shared outcome `E` as background noise.

### 2. Nominal 50% human tie-break authority fails completely under `AND` and `MAJ`
Organizations often assume that putting a human "in the loop" with 50% tie-break authority (`h = 0.50`) and formal lines into every system component is enough to keep the human inside the governing complex.

Our run confirmed **`H2`**: at `h = 0.50`, **`H` had `0.0%` complex inclusion across every single coupling level `c ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` under both `AND` and `MAJ`**. At `(c = 1.0, h = 0.50)`, the 4-node system had `mean Φ_4 = 0.059553` bits under `AND` (vs `0.325518` bits for `{A1, A2, E}`) and `0.046245` bits under `MAJ` (vs `0.279639` bits for `{A1, A2}`). Having formal causal edges on an org chart does not prevent causal expulsion when the internal algorithmic loop is tighter than the diluted human oversight channel. Only `XOR` brought `H` back into the winning complex (`75.0%`).

### 3. Full authority (`h = 1.0`) only unifies all four nodes under `XOR`
At full human tie-break authority `(c = 1.0, h = 1.0, eps = 0.05)`, **`XOR` locked the entire 4-node system `{H, A1, A2, E}` together on `16/16` (100%) states** at `mean Φ_4 = 3.016929` bits—a **26.14×** jump over uncoupled `(c = 0.0, h = 1.0, XOR)` (`0.115397` bits). Under `AND` (`6.25%` unique 4-node, `0.518736` bits) and `MAJ` (`0.00%` unique 4-node, `0.476421` bits), even full authority still fractured into competing 2-node pairs.

Across the noise sweep, all `12/12` corner curves decayed monotonically to `0.0` from `eps = 0.01` to `0.50`, though `H5` was technically refuted on `3/12` curves at `eps = 0.0` because deterministic dynamics made `151` states unreachable.

## Upstream PyPhi 4.0 Audit

Running this experiment also reproduced **`8/9`** pre-registered PyPhi 4.0 (`b78d0e342`) software defects without touching `site-packages/pyphi/`: `1,395/16,934` negative raw `sia.phi` values (min `-4.193459` bits), `102/3,168` raw relabeling asymmetries up to `0.828206` bits (even under the exact symmetric `A1 ↔ A2` twin swap; `0` clamped asymmetries), a `14.61×` slowdown when `cm=None`, a `58.82×` slowdown plus `0.086043`-bit `Φ` drift from a `1e-9` ghost edge in `infer_cm()`, `24/64` `maximal_complex()` relabeling flips and `9/64` `NullPhiStructure` returns that raise `AttributeError` on `.node_indices`, live `StateUnreachableError` message doubling across `ProcessPoolExecutor`, and `32/63` asymmetric matrices from `_cut_matrices(4, symmetric=True)`.

Full code, pre-registration, and exact JSON artifacts live in [`org_frontier/studies/multi_agent_competing_algorithms_n4/`](../../org_frontier/studies/multi_agent_competing_algorithms_n4/).
