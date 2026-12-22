# Asynchronous vs. Synchronous Update Schedules & Human–Algorithm Clock Speeds

**Study:** Wave 106 (PR #29)  
**Formalism:** IIT 4.0 (2026) via PyPhi 2.0 (`929093f0`, `IIT_4_0_2026`), base noise `eps = 0.05`.

## Question

Standard IIT models update every node synchronously. Real algorithmic organizations update asynchronously and at mismatched clock speeds: a fast real-time algorithm with slow human deliberation, or a slow batch algorithm with fast human chatter. How do asynchrony and clock-speed mismatch change internal integration and macro causal emergence in the six canonical triads?

## Model

Canonical triads (`W` = node 0, `S` = node 1, `C` = node 2):

- `oracy_ring`: `W'=C`, `S'=S`, `C'=W`
- `literacy_moderator`: `W'=C&S`, `S'=S`, `C'=W&S`
- `AND`: `W'=S`, `S'=W&C`, `C'=S`
- `MAJ`: `W'=S`, `S'=MAJ(W,S,C)`, `C'=S`
- `XOR`: `W'=S`, `S'=W^C`, `C'=S`
- `W_AND_NOT_C`: `W'=S`, `S'=W&~C`, `C'=S`

Each mechanism is noised at `eps = 0.05`, giving `P_sync`. A node with update probability `p_i` then follows the exact lazy rule

`P_async(x_i' = 1 | x) = p_i * P_sync(x_i' = 1 | x) + (1 - p_i) * x_i`.

Because a lazy node depends on its own previous state, the self-edges are added to the connectivity matrix (PyPhi 2.0 rejects a connectivity matrix that omits them).

- **Part A:** symmetric dial `p_update ∈ {0.20, 0.333, 0.50, 0.70, 0.85, 1.00}` on all six triads (36 cells).
- **Part B:** clock grid `(p_H, p_S) ∈ {0.25, 0.50, 1.00}²`, humans `W, C` at `p_H`, mediator `S` at `p_S`, on `AND`, `MAJ`, `XOR`, `W_AND_NOT_C` (36 cells).

Per cell: exact stationary `π` (power iteration, residuals ≤ 1e-15, unique stationary distribution), `E_π[φ_s]`, full-CES `E_π[Φ]`, `E_π[|D|]`, `E_π[relations]`, and `pyphi.macro.complexes` (`TRUE_MACRO` count and mass `π_TM`, `E_π[φ_s^macro]`, dominant macro unit).

## Files

- `FINDINGS.md`: tables and takeaways.
- `study.py`: summary loader.
- `test_study.py`: pytest checks.
- `results/summary.json`: all 72 cells.
