# Study 35: Ternary (3-State) Cooptation and Triadic Deliberation (n = 4, 81 States)

**Pre-registered:** 2026-12-29 03:04 EST (written before execution)
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Formalisms:** `IIT_4_0_2023` and `IIT_4_0_2026`

## Design
A 4-unit ternary (3-state: `{0, 1, 2}`, 81 joint states) mediated organization under 4 coordination regimes:
1. `threat_clamp`: coercive clamp toward state 0 with weak neighbor coupling.
2. `blackmail_gate`: asymmetric conditional lock (unit transitions to state 2 only when both neighbors are non-zero).
3. `inspiration_broadcast`: modal/max broadcast alignment across neighbors.
4. `reason_mod3`: irreducible mod-3 cyclic sum `(b[(u-1)%4] + b[(u+1)%4] + (b[2] if u==0 else 0)) % 3`.
Evaluated across 2 noise levels (`eps in {0.06, 0.15}`), 4 stratified ternary states (`(0,0,0,0)`, `(0,1,2,0)`, `(1,2,1,2)`, `(2,2,2,2)`), and both formalisms (64 SIA evaluations + 4 cyclic 3-state relabeling invariance checks).

## Pre-Registered Hypotheses
- **H1:** Under `IIT_4_0_2026`, `reason_mod3` achieves the highest mean `phi_s`, while `threat_clamp` has the lowest mean `phi_s`.
- **H2:** Under `IIT_4_0_2026`, `reason_mod3` shows a smaller low-noise differentiation penalty at `eps=0.06` than binary XOR rings because each ternary unit distributes noise across two alternative states (`eps/2` each).
- **H3:** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-12` across all 64 ternary SIA evaluations with 0/4 cyclic-relabeling invariance failures, and PR #185 runs faster with lower peak memory.
