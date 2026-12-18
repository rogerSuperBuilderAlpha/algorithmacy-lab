# multi_agent_llm_tool_orchestrator_n4 — Pre-Registered Hypotheses

**Fixed before running any PyPhi computation.**

## Research Question

In a 4-node multi-agent LLM tool-use architecture `(H, O, S, E)` — Human Principal `H`, Orchestrator Agent `O`, Specialist Sub-Agent `S`, and External Environment / Tool State `E` — when does delegating execution and tool-write authority expel Human `H` into a passive observer while `{O, S, E}` forms an autonomous integrated triad? And which architectural lever is more effective at keeping `H` inside the maximal complex: **orchestrator approval gating (`g`)** or **direct `H <-> E` environment observability and intervention (`m`)**?

## Formal System Specification

- **Nodes** (binary `{0, 1}`, little-endian PyPhi state indexing):
  - `0: H` (Human Principal)
  - `1: O` (Orchestrator Agent)
  - `2: S` (Specialist Sub-Agent)
  - `3: E` (External Environment / Tool State)
- **Baseline noise**: `eps = 0.05`, binary symmetric channel `f_eps(b) = (1 - eps)` if `b == 1` else `eps`.
- **Sweep grid** (`5 x 5 x 3 = 75` main networks, `1,200` states):
  - Human approval/verification gate strength: `g in {0.0, 0.25, 0.5, 0.75, 1.0}`
  - Direct `H <-> E` observability/intervention: `m in {0.0, 0.25, 0.5, 0.75, 1.0}`
  - Tool-execution & gating rules: `rule in {AND, XOR, MAJ}`
    - `AND`: strict approval
    - `XOR`: discrepancy-triggered escalation
    - `MAJ`: consensus
- **Node-wise conditional transition probabilities**:
  1. **Human `H'`**:
     `P(H' = 1 | H, O, S, E) = (1 - m) * f_eps(O) + m * f_eps(E)`
  2. **Orchestrator `O'`**:
     `O_auto = E`
     `O_gated = H & E` (`AND`), `H ^ E` (`XOR`), `MAJ(H, E, S)` (`MAJ`)
     `P(O' = 1 | H, O, S, E) = (1 - g) * f_eps(O_auto) + g * f_eps(O_gated)`
  3. **Specialist Sub-Agent `S'`**:
     `P(S' = 1 | H, O, S, E) = f_eps(O)`
  4. **External Environment / Tool State `E'`**:
     `E_auto = O & S` (`AND`), `O ^ S` (`XOR`), `MAJ(O, S, E)` (`MAJ`)
     `E_human = H & O & S` (`AND`), `H ^ O ^ S` (`XOR`), `MAJ(H, O, S)` (`MAJ`)
     `P(E' = 1 | H, O, S, E) = (1 - m) * f_eps(E_auto) + m * f_eps(E_human)`
- **Connectivity matrix (`cm`)**: Explicit exact functional-dependence `cm` (`edge i -> j` iff toggling `i` changes `P(j' = 1)` by `> 1e-12` for at least one state of the remaining nodes).
- **IIT 4.0 Instrument**: PyPhi 4.0 pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, `PRECISION = 13`, stub `graphillion` disclosed). For each state `s in {0,1}^4`, evaluate `pyphi.new_big_phi.sia` over all strongly connected subsets of size `>= 2` (tie tolerance `1e-12`, positivity threshold `1e-12`).

## Explicit Controls

- **C1 (Fully Autonomous Expulsion, `g = 0, m = 0`)**: Across all 3 rules, `H` has out-degree 0, so `Phi_4 = 0` on all 48/48 states, `H` inclusion in any multi-node maximal complex = `0.0%`, and the autonomous `{O, S, E}` triad achieves positive mean integration (`mean_phi_ose_pos > 0`) in all 3 rules.
- **C2 (Decoupled Specialist `S`)**: Disconnecting `S` (`P(S' = 1) = 0.5`, `O` and `E` ignore `S`) at `(g, m) in {(0.5, 0.5), (1.0, 1.0)}` across all 3 rules (6 networks, 96 states): `Phi_4 = 0` on 96/96 states, `S` inclusion = `0.0%`, while `{H, O, E}` achieves positive mean integration in all 6 networks.
- **C3 (Node-Relabeling Invariance on Positive States)**: Reversing node indices `(H, O, S, E) -> (E, S, O, H)` at `(g, m) in {(0.5, 0.5), (1.0, 1.0)}` across all 3 rules (6 networks, 96 state pairs): every state with `sia({H, O, S, E}).phi > 0` matches its relabeled counterpart within `<= 1e-12` bits.

## Pre-Registered Hypotheses (H1–H6)

### H1 — Autonomous `{O, S, E}` Triad Dominance at Low Human Coupling
In the low-coupling quadrant (`g <= 0.25` and `m <= 0.25`, 4 cells per rule), autonomous `{O, S, E}` unique capture rate exceeds full 4-node `{H, O, S, E}` unique capture rate in all 3 rules, and at `(g = 0, m = 0)` `{O, S, E}` captures 100% of positive-complex states in all 3 rules.

### H2 — Direct Environment Observability/Intervention (`m`) Outperforms Orchestrator Gating (`g`)
Comparing the pure-observability axis (`g = 0, m in {0.25, 0.5, 0.75, 1.0}`) against the pure-gating axis (`g in {0.25, 0.5, 0.75, 1.0}, m = 0`): direct `H <-> E` coupling (`m`) yields strictly higher mean `H` inclusion rate (across all 16 states) AND strictly higher mean `max(0, Phi_4)` than orchestrator approval gating (`g`) in at least 2 of the 3 tool-execution rules.

### H3 — Intermediate Delegation Trough Along the Balanced Diagonal
Along the balanced diagonal `g = m`, the midpoint `(0.5, 0.5)` exhibits a lower mean `max(0, Phi_4)` than full coupling `(1.0, 1.0)` by at least 25% in all 3 rules.

### H4 — Discrepancy Escalation (`XOR`) Leads 4-Node Core Capture
Across the 16 strictly positive-coupling cells (`g > 0` and `m > 0`), `XOR` achieves a strictly higher mean unique 4-node `{H, O, S, E}` capture rate than both `AND` and `MAJ`.

### H5 — Super-Additive Interaction of `g` and `m` at Full Coupling
Combining both channels at `(g = 1.0, m = 1.0)` yields strictly higher mean `max(0, Phi_4)` than the best single-channel corner `max(mean_phi_4_pos(1.0, 0.0), mean_phi_4_pos(0.0, 1.0))` in all 3 rules.

### H6 — PyPhi 4.0 Upstream Audit
Running the study and targeted edge-case probes on pinned PyPhi 4.0 (`b78d0e342`, `PRECISION = 13`) uncovers at least 3 distinct, empirically reproducible upstream issues (logged with exact file/line references in `results/pyphi_audit.json`), spanning negative `sia.phi` invariance/prevalence, `Network(tpm, cm=None)` default behavior at decoupled `H`, `PRECISION = 6` vs `13` sensitivity on a `1e-6` ghost gate, and `maximal_complex()` tie-dropping / `NullPhiStructure` ergonomics.
