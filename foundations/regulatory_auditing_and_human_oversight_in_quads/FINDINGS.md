# Findings: Regulatory Auditing and Human Oversight in Quads (Wave 201, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- Nodes: W = 0, S = 1, C = 2, R = 3. P(W = C) compares nodes 0 and 2.
- 60 systems, 2 worker processes, per-system checkpoints, 687.47 s under heavy parallel load; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 2.5e-15.
- At r = 0 the three architectures are identical for every gate: mean P(W = C) 0.767, E[phi_s] 0, alpha_H 51.8%, alpha_S 37.3%, alpha_R 10.9%, {W, S, C} 64.0%, {W, C} 28.3%. The whole 4-node system has phi_s = 0 because R only logs S and nothing reads R.
- AND and OR give nearly the same results in every architecture.
- No state has an empty complex set in any of the 60 systems.
- "present" means the stationary mass of states in which the named complex appears.

## audit_the_ai_only: R checks human norms and constrains S
**Partly. At moderate coupling the system splits into {S, R} and {W, C}; at full coupling R is absorbed into the whole system {W, S, C, R}. The human share stays about 52%.**
- Mean {S, R} present: 0% (r = 0) -> 75.8% -> 84.6% (r = 0.5) -> 46.4% -> 0% (r = 1).
- Mean {W, C} present: 28.3% -> 81.5% -> 84.6% -> 53.3% -> 28.3%.
- Mean {W, S, C, R} present: 0% through r = 0.5, 46.7% (r = 0.75), 42.0% (r = 1). At r = 1 it is dominant for all four gates (42.0%).
- Mean {W, C, R}: 0% at every r.
- Mean alpha_H: 51.8% -> 51.7% -> 51.5% -> 52.2% -> 52.8%. Mean alpha_S: 37.3% -> 24.8%. Mean alpha_R: 10.9% -> 22.4%.
- Mean E[phi_s]: 0 -> 0.0302 -> 0.0676 -> 0.1315 (r = 0.75) -> 0.1242.
- Mean P(W = C): 0.767 -> 0.702.
- At r = 1 all four gates give the same system.

## human_governance_board: R checks human norms and advises W and C
**Yes, the board joins the humans. At r = 1, {W, C, R} is present in 57.1% of states, S drops out, and the human share rises modestly.**
- Mean {W, C} present: 28.3% -> 83.8% (r = 0.25) -> 81.3% -> 12.2% -> 12.9%.
- Mean {W, C, R} present: 0% through r = 0.5, 49.2% (r = 0.75), 57.1% (r = 1). At r = 1, {W, C, R} is dominant for AND (59.1%), OR (59.1%), XOR (48.9%) and MAJORITY (61.3%).
- Mean {S, R}: 0% at every r.
- Mean alpha_H: 51.8% -> 52.0% -> 51.9% -> 52.5% -> 54.5%. Mean alpha_S: 37.3% -> 21.8%. Mean alpha_R: 10.9% -> 23.7%.
- Mean E[phi_s]: 0 -> 0.0303 -> 0.0643 -> 0.0798 (r = 0.75) -> 0.0719.
- Mean P(W = C): 0.767 -> 0.745 (r = 0.75) -> 0.751.

## full_triadic_audit_loop: R monitors MAJ(W, S, C) and feeds back to S and the humans
**It keeps {W, C} free, but it does not raise the human share. R gains share while the humans lose a little.**
- Mean {W, C} present: 28.3% -> 81.3% -> 82.0% -> 81.0% -> 80.4% (r = 1). MAJORITY has {W, C} present in 100% of states from r = 0.25.
- Mean {S, R} present: 0% -> 62.8% -> 72.4% -> 76.5% -> 19.4%.
- Mean {W, C, R}: 0% at every r. Mean {W, S, C, R}: 8.2% at r = 1.
- Mean alpha_H: 51.8% -> 50.9% -> 50.0% -> 49.7% -> 49.6%. Mean alpha_S: 37.3% -> 26.3%. Mean alpha_R: 10.9% -> 24.1%.
- Mean E[phi_s]: 0 -> 0.0285 -> 0.0574 -> 0.0666 -> 0.0677.
- Mean P(W = C): 0.767 -> 0.763.

## Comparison at r = 1 (means over 4 gates)
| Architecture | {W, C} present | {W, C, R} present | {W, S, C, R} present | {S, R} present | alpha_H | alpha_S | alpha_R | E[phi_s] |
|---|---|---|---|---|---|---|---|---|
| baseline (r = 0) | 28.3% | 0% | 0% | 0% | 51.8% | 37.3% | 10.9% | 0 |
| audit_the_ai_only | 28.3% | 0% | 42.0% | 0% | 52.8% | 24.8% | 22.4% | 0.1242 |
| human_governance_board | 12.9% | 57.1% | 3.1% | 0% | 54.5% | 21.8% | 23.7% | 0.0719 |
| full_triadic_audit_loop | 80.4% | 0% | 8.2% | 19.4% | 49.6% | 26.3% | 24.1% | 0.0677 |

Only the governance board puts the regulator inside a human complex, and it is the only architecture that raises the human share. Auditing the AI alone ends with the regulator inside the full four-node complex. The full audit loop frees {W, C} but moves share from humans and the AI to the regulator.

## PyPhi 2.0 audit
- Max stationary residual 2.5e-15; 0 exceptions, 0 warnings, 0 non-finite values.
- cm = ones vs minimal cm on all 60 systems: 10 differences, all with |d phi_s| < 1e-12 (largest 4.9e-17) and only Phi changed. Largest: human_governance_board / XOR / r = 0.5, d Phi 3.812. cm = None gives the same 10 differences. This is the known cm over-specification pattern (Bug #28). No new bug, no new reproducer.
- Run note: the first launches were lost when the box exec daemon restarted under heavy parallel load. The sweep was rerun with 2 workers and per-system checkpoints in results/wave201/ckpt/. During that interruption the Wave 201 script file was briefly overwritten by a copy of the Wave 192 script; one short relaunch then wrote two checkpoint files into results/wave192/ckpt/. That run was stopped, the Wave 201 script was rebuilt, and all 60 checkpoints used here are Wave 201 systems. The stray results/wave192/ckpt/ folder was left in place and is not part of this study.
