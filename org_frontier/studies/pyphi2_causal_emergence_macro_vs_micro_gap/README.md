# PyPhi 2.0 Study: Causal Emergence Gap Between Macro and Micro Grains

This study measures the causal emergence gap Delta_CE = phi_s(Macro) - phi_s(Micro) for pair coarse-grainings of redundant micro substrates. It uses the native macro API of PyPhi PR #187 (404a74b81, version 2.0.0rc5.dev1374+g404a74b81): each macro unit is a `MacroUnit(pair, update_grain=1, mapping=coarse_grain(2, on_counts))`, and the macro system is built with `MacroSystem.from_micro(substrate, units, micro_state)`. The formalism is IIT_4_0_2026 with `mip_search="EXACT"` and `background_conditioning="CAUSAL_MARGINALIZATION"`, which macro units require. All runs are single-process (`pyphi.config.parallel = False`).

## Design

| Item | Setting |
|---|---|
| Micro sizes | n_micro = 4, blocks (0, 1) and (2, 3); n_micro = 6, blocks (0, 1), (2, 3) and (4, 5) |
| Coarse-graining rules | OR: `coarse_grain(2, [1, 2])`; AND: `coarse_grain(2, [2])`; XOR: `coarse_grain(2, [1])` |
| Noise | eps in {0.05, 0.15, 0.25, 0.35}; each micro unit takes its intended bit with probability 1 - eps |
| States | d = 0: all micro units 1; d = 1: block 0 set to (0, 0), all other micro units 1 |

Micro families:

1. `redundant_deliberative_pairs`. Every micro unit reads every micro unit. Its intended bit is the parity, over all macro blocks j, of the block readout OR(2j, 2j+1). The two units of a block are noisy redundant copies of the same macro-level parity rule.
2. `coercive_one_way_micro`. Block 0 is the controller. Every micro unit, including the two controller copies, takes the controller readout OR(0, 1). No unit in blocks 1..M-1 has an outgoing connection, so there are 0 reverse links into block 0.
3. `conformist_ising_micro`. Every micro unit takes the strict majority of all micro units, with ties going to 0. The rule is symmetric, and the two units of a pair are redundant copies.

The full sweep has 2 sizes x 3 families x 3 rules x 4 noise levels x 2 states = 144 rows. Each row records phi_s and partition_score at both grains, delta_ce_phi_s, delta_ce_score, the ratio phi_s(Macro) / phi_s(Micro), and causal_emergence = (phi_s_macro > phi_s_micro + 1e-9).

Two recording conventions matter when reading the results. PyPhi returns `partition_score = None` for a null analysis that has no partition; the row stores null, and delta_ce_score treats that null as 0. The ratio is null whenever phi_s(Micro) = 0.

The XOR rule maps a pair (1, 1) to macro state 0 and a pair (0, 0) to macro state 0. So under XOR, both d = 0 and d = 1 give the all-0 macro state, and the macro states named in the design (all-1, and (0, 1, ...)) apply only to OR and AND. The actual macro state is recorded in every row.

## Results

Micro phi_s is 0 in all 144 rows. For the redundant deliberative and conformist families at d = 0, the micro analysis has a cause but its effect side is reducible (phi_e = 0), with a minimum partition that cuts one micro unit off from the rest. Coarse-graining removes that within-pair redundancy.

Redundant deliberative pairs (48 rows):

| eps | Max Delta_CE | Where |
|---|---|---|
| 0.05 | 0.4440034887 | n_micro = 6, AND, d = 0 |
| 0.15 | 0.5117630792 | n_micro = 6, AND, d = 0 |
| 0.25 | 0.2938750901 | n_micro = 4, OR, d = 0 |
| 0.35 | 0.1577188093 | n_micro = 4, OR, d = 0 |

The overall maximum is Delta_CE = 0.5117630792 at n_micro = 6, AND, eps = 0.15, d = 0. Causal emergence occurs in 16 of 48 rows: all 8 OR rows and all 8 AND rows at d = 0. Because phi_s(Micro) = 0 in every row, the ratio phi_s(Macro) / phi_s(Micro) is undefined (unbounded) in all 16 emergence rows. At d = 1 the macro phi_s is 0 for every rule, so the emergent macro integration does not survive flipping block 0. XOR gives macro phi_s = 0 in all 16 rows.

No-Coercive-Emergence holds. In the coercive family, phi_s(Micro) = 0 and phi_s(Macro) = 0 in all 48 rows, for every rule, noise level, size and state (0 of 48 macro rows positive). The micro systems are not strongly connected, and coarse-graining pairs inside that one-way structure does not create a strongly connected macro system.

Conformist Ising: coarse-graining does rescue conformist herding at the macro grain. Micro phi_s is 0 in all 48 rows, while macro phi_s is positive in 14 rows. The maximum is Delta_CE = 0.637712608 at n_micro = 6, OR, eps = 0.25, d = 0, which is larger than the deliberative maximum. At n_micro = 6 only OR produces positive macro phi_s (4 rows, all at d = 0), and AND stays at 0. At n_micro = 4, AND also gives positive macro phi_s at d = 1 for eps = 0.05 (0.1637002852) and eps = 0.15 (0.093467824). XOR gives 0 in all rows. So a positive macro gap is not specific to deliberative micro rules.

No warnings were raised.

## Reproduction

```
/tmp/venv-pyphi-pr187/bin/python study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_causal_emergence_macro_vs_micro_gap
```
