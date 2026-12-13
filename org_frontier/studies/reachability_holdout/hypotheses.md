# reachability_holdout — hypotheses (fixed before any script exists)

**Question.** In `fixed_point_states` (PR #1436), a triad was integrated (Φ > 0) only at states some other state
leads to. That rule was found after the fact. Does it hold on forms the first study never ran?

**Disclosure.** Before writing this I knew the #1436 results: 0 of 1,468 cells with no state leading to them had Φ > 0;
all 180 positive cells were reachable and specified a real predecessor as their cause; the share of positive cells among
cells in binding forms was 0 / 32 of 64 / 64 of 64 / 0 of 64 for 0 / 1 / 2 / 3 predecessors (3-node Part A), and 0/180,
48/180, 32/76, 4/28, 0/16 for 0-4 predecessors (Part B); specified effect = noiseless next state in 3,048 of 3,072 cells.
I have not computed Φ on any form below. One throwaway timing probe (not scored, no Φ values used) was run on two 4-node
forms and a few 3-node cells only to size the panels.

**Model (fixed).** Binary nodes, flip noise η = 0.1 on every node's output: on with probability `(1 − 2η)·rule + η`.
Exact IIT 4.0 system Φ from PyPhi `new_big_phi.sia` (pin `b78d0e342`), sequential, at **every** present state.
"Positive" means Φ > 1e-9; a cell where PyPhi raises (reducible, unreachable) counts as 0. The connectivity matrix lists
only the inputs a rule depends on. Specified cause and effect states are PyPhi's (`new_big_phi.system_intrinsic_information`).
Under the noiseless rule, the **predecessors** of a state s are the states whose next state is s; **unreachable** means no
predecessors. Two-input rule k: `r_k(x, y) = (k >> (2x + y)) & 1` (AND = 8, XOR = 6).

- **Part A: asymmetric parties, 3 nodes (W = 0, S = 1, C = 2).** `S' = f(W, C)` for f among the 16 two-input rules;
  `W' = h1(S, W)`, `C' = h2(S, C)` with h1, h2 among the 16 two-input rules and **h1 ≠ h2**. This is the family the symmetric
  Part B of #1436 left out (3,840 forms). A fixed random panel of **1,024 forms** (Python `random.Random(20261213).sample` of the
  forms listed f-major, then h1, then h2) × 8 states = 8,192 cells.
- **Part B: four nodes (W = 0, S = 1, C = 2, D = 3), one mediator and three parties.** `S' = g(W, C, D)` for g among the 256
  three-input rules, `g_k(x, y, z) = (k >> (4x + 2y + z)) & 1`; each party reads S straight or negated: `W' = S xor pw`,
  `C' = S xor pc`, `D' = S xor pd`. 2,048 forms. A fixed random panel of **512 forms** (`random.Random(20261213).sample` of the forms
  listed g-major, then (pw, pc, pd) as a binary number with pw highest) × 16 states = 8,192 cells.

**Control.** C1: 3-node AND mediator, straight readouts, η = 0.1: largest Φ over the 8 states = 1.155438 (±1e-6), the #1407 value.

## Hypotheses

Each holds only if it holds in **both** parts; the write-up reports each part separately. "Binder cell" = a cell in a form that has
at least one positive state.

- **H1 (unreachable never integrates).** No cell with zero predecessors has Φ > 0.
- **H2 (cause is a real predecessor).** In every positive cell, PyPhi's specified cause state is one of the cell's predecessors.
- **H3 (reachable is not sufficient).** Among binder cells with exactly one predecessor, the positive share is strictly between
  0 and 1 (some are positive, some are not).
- **H4 (crowding).** No positive cell has 4 or more predecessors.
- **H5 (rise then fall).** Among binder cells, the positive share at exactly 2 predecessors is larger than at exactly 1, and
  larger than the pooled share at 3 or more.
- **H6 (effect is the next state).** PyPhi's specified effect state equals the noiseless next state in at least 98% of all cells.

Every number in the write-up will come from `run.py` output in this folder. Refutations will be stated plainly.
