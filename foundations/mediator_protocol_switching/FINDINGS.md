# Findings: Regime-Switching Algorithmic Mediation on (W, S, C, R)

Wave 118, IIT 4.0 (2026), PyPhi 2.0 `929093f0`, `eps = 0.05`. All numbers below come from `results/summary.json`.

## Main results

1. **The regime switch never fuses the substrate into a four-node complex.** Across all 20 switching systems and all 16 states, the stationary mass of an n=4 main complex is 0. The main complex has size 0, 1, 2, or 3.
2. **The whole four-node substrate is reducible in every state.** Whole-substrate `E_π[φ_s] = 0.0000` for every switching system and every frozen system. Integration sits in proper subcomplexes, so the main-complex `φ` (`E_π[φ_main]`) is reported alongside.
3. **At intermediate persistence the switch alone is the main complex.** At `p_stay = 0.70` and `0.85`, for all four regime pairs, the main complex is `R` alone in every state: `P(R ∈ MC) = 1.0000`. Its `φ` depends only on persistence, not on the pair: `E_π[φ_main] = 0.3398` at 0.70 and `0.2345` at 0.85.
4. **At fast switching the regime node drops out of the main complex.** At `p_stay = 0.50`, `P(R ∈ MC) = 0.0000` for all four pairs. The rotating-veto system has no complex at all in any state (mass 1.0000 on "none").
5. **At slow switching the outcome depends on the pair.** At `p_stay = 0.99`: hybrid `P(R ∈ MC) = 0.0483`, consensus/parity `0.4684`, rotating veto `0.0475`, permissive/strict `0.8091`. In the permissive-vs-strict pair the switch stays the main complex in most states even when it rarely changes.
6. **Causal responsibility moves onto the switch as it becomes more persistent.** The actual-causation share of `R` rises monotonically with `p_stay` in every pair: hybrid 0.0957 → 0.2921, consensus/parity 0.0583 → 0.3101, rotating veto 0.0519 → 0.3301, permissive/strict 0.0739 → 0.3042 (0.50 → 0.99). In the frozen limit it reaches 0.2944, 0.3142, 0.3346, and 0.3094, even though `R` is then never in the main complex (`P(R ∈ MC) = 0`). A frozen policy selector still carries about 30% of causal responsibility because it determines which rule applies.
7. **Rotating veto restores symmetry but does not build a stronger complex.** The static `W∧¬C` triad is asymmetric: W share 0.2827 vs C share 0.2304 (difference 0.0523); `C∧¬W` mirrors it. In the switching system the W and C shares are equal at every `p_stay` (for example 0.1682/0.1682 at 0.99). But the rotating-veto system never forms an n=4 complex, and its `E_π[Φ]` (0.9600 to 2.9292) stays below the other pairs. At `p_stay ≥ 0.95` its main complexes are the dyads `WS` and `SC` (0.4763 each), the same dyadic veto structure as the static baselines, split evenly between the two regimes.
8. **Full-CES `Φ` rises with persistence in every pair**, for example hybrid 3.9195 → 18.3868 and rotating veto 0.9600 → 2.9292 from 0.50 to 0.99. Because the whole substrate is reducible, this `Φ` describes the cause-effect structure of a reducible system and should not be read as integration of all four nodes.
9. **`macro.complexes` runs cleanly on n=4.** Every system finished within the 20 s budget, with the slowest at 2.03 s, and no errors or timeouts.

## Switching systems

| Pair | p_stay | E_π[φ_s] (whole) | E_π[φ_main] | E_π[Φ] | Main-complex size mass | Main-complex identity (mass) | P(R∈MC) | Actual share W/S/C/R | Macro E_π[φ] | π(TRUE_MACRO) | Macro s |
|---|---:|---:|---:|---:|---|---|---:|---|---:|---:|---:|
| hybrid_literacy_xor | 0.50 | 0.0000 | 0.0893 | 3.9195 | 0:0.0393, 1:0.4111, 2:0.0889, 3:0.4607 | WSC:0.4607, S:0.4111, WC:0.0889, none:0.0393 | 0.0000 | 0.2395/0.4252/0.2395/0.0957 | 0.2180 | 0.4607 | 0.96 |
| hybrid_literacy_xor | 0.70 | 0.0000 | 0.3398 | 13.3287 | 1:1.0000 | R:1.0000 | 1.0000 | 0.2152/0.3744/0.2152/0.1952 | 0.3616 | 0.4472 | 1.31 |
| hybrid_literacy_xor | 0.85 | 0.0000 | 0.2345 | 14.9979 | 1:1.0000 | R:1.0000 | 1.0000 | 0.2020/0.3470/0.2020/0.2490 | 0.3035 | 0.4480 | 0.91 |
| hybrid_literacy_xor | 0.95 | 0.0000 | 0.1545 | 16.8535 | 1:0.3622, 2:0.1880, 3:0.4498 | WSC:0.4498, R:0.3622, WC:0.1880 | 0.3622 | 0.1951/0.3284/0.1951/0.2814 | 0.2294 | 0.4498 | 0.86 |
| hybrid_literacy_xor | 0.99 | 0.0000 | 0.1553 | 18.3868 | 1:0.3149, 2:0.2333, 3:0.4517 | WSC:0.4517, S:0.2667, WC:0.2333, R:0.0483 | 0.0483 | 0.1935/0.3208/0.1935/0.2921 | 0.2305 | 0.4517 | 0.83 |
| consensus_parity_ab | 0.50 | 0.0000 | 0.1251 | 2.5890 | 0:0.3803, 2:0.0950, 3:0.5247 | WSC:0.5247, none:0.3803, SC:0.0475, WS:0.0475 | 0.0000 | 0.2507/0.4403/0.2507/0.0583 | 0.2098 | 0.5400 | 1.33 |
| consensus_parity_ab | 0.70 | 0.0000 | 0.3398 | 3.6034 | 1:1.0000 | R:1.0000 | 1.0000 | 0.2170/0.3956/0.2170/0.1705 | 0.3426 | 0.0572 | 2.03 |
| consensus_parity_ab | 0.85 | 0.0000 | 0.2345 | 3.8854 | 1:1.0000 | R:1.0000 | 1.0000 | 0.1952/0.3631/0.1952/0.2464 | 0.2462 | 0.0750 | 1.73 |
| consensus_parity_ab | 0.95 | 0.0000 | 0.1479 | 4.3272 | 1:0.4756, 2:0.0475, 3:0.4769 | WSC:0.4769, R:0.4756, SC:0.0238, WS:0.0238 | 0.4756 | 0.1815/0.3440/0.1815/0.2929 | 0.1784 | 0.2155 | 1.64 |
| consensus_parity_ab | 0.99 | 0.0000 | 0.1212 | 4.5043 | 1:0.4684, 2:0.0475, 3:0.4841 | WSC:0.4841, R:0.4684, SC:0.0238, WS:0.0238 | 0.4684 | 0.1762/0.3375/0.1762/0.3101 | 0.1531 | 0.2115 | 1.43 |
| rotating_veto | 0.50 | 0.0000 | 0.0000 | 0.9600 | 0:1.0000 | none:1.0000 | 0.0000 | 0.2489/0.4502/0.2489/0.0519 | 0.0000 | 0.0000 | 0.46 |
| rotating_veto | 0.70 | 0.0000 | 0.3398 | 1.6575 | 1:1.0000 | R:1.0000 | 1.0000 | 0.2087/0.4009/0.2087/0.1818 | 0.3398 | 0.0000 | 1.01 |
| rotating_veto | 0.85 | 0.0000 | 0.2345 | 2.2793 | 1:1.0000 | R:1.0000 | 1.0000 | 0.1865/0.3644/0.1865/0.2625 | 0.2514 | 0.1663 | 1.06 |
| rotating_veto | 0.95 | 0.0000 | 0.1293 | 2.7373 | 1:0.0475, 2:0.9525 | WS:0.4763, SC:0.4763, R:0.0475 | 0.0475 | 0.1732/0.3421/0.1732/0.3116 | 0.2159 | 0.9525 | 1.06 |
| rotating_veto | 0.99 | 0.0000 | 0.1373 | 2.9292 | 1:0.0475, 2:0.9525 | WS:0.4763, SC:0.4763, R:0.0475 | 0.0475 | 0.1682/0.3335/0.1682/0.3301 | 0.2256 | 0.9525 | 1.09 |
| permissive_strict | 0.50 | 0.0000 | 0.0500 | 4.2049 | 0:0.4525, 2:0.0950, 3:0.4525 | WSC:0.4525, none:0.4525, WS:0.0475, SC:0.0475 | 0.0000 | 0.2572/0.4117/0.2572/0.0739 | 0.0643 | 0.0950 | 1.11 |
| permissive_strict | 0.70 | 0.0000 | 0.3398 | 5.1340 | 1:1.0000 | R:1.0000 | 1.0000 | 0.2269/0.3751/0.2269/0.1711 | 0.3406 | 0.0456 | 1.12 |
| permissive_strict | 0.85 | 0.0000 | 0.2345 | 5.9770 | 1:1.0000 | R:1.0000 | 1.0000 | 0.2070/0.3458/0.2070/0.2403 | 0.2430 | 0.0950 | 1.28 |
| permissive_strict | 0.95 | 0.0000 | 0.1037 | 6.5898 | 1:0.7520, 2:0.0950, 3:0.1530 | R:0.7520, WSC:0.1530, WS:0.0475, SC:0.0475 | 0.7520 | 0.1950/0.3247/0.1950/0.2852 | 0.1158 | 0.0950 | 1.18 |
| permissive_strict | 0.99 | 0.0000 | 0.0470 | 6.9889 | 1:0.8091, 2:0.0950, 3:0.0959 | R:0.8091, WSC:0.0959, WS:0.0475, SC:0.0475 | 0.8091 | 0.1913/0.3133/0.1913/0.3042 | 0.0560 | 0.0950 | 1.15 |

## Static n=3 baselines

| Static n=3 baseline | E_π[φ_s] | E_π[φ_main] | E_π[Φ] | Size mass | Identity (mass) | Actual share W/S/C | π(TRUE_MACRO) |
|---|---:|---:|---:|---|---|---|---:|
| LITERACY | 0.0000 | 0.1110 | 4.5863 | 1:0.5000, 2:0.5000 | S:0.5000, WC:0.5000 | 0.2474/0.5052/0.2474 | 0.0000 |
| AND | 0.0148 | 0.0287 | 4.1230 | 0:0.8363, 2:0.0950, 3:0.0688 | none:0.8363, WSC:0.0688, SC:0.0475, WS:0.0475 | 0.2735/0.4531/0.2735 | 0.1638 |
| OR | 0.0148 | 0.0287 | 4.0526 | 0:0.8363, 2:0.0950, 3:0.0688 | none:0.8363, WSC:0.0688, WS:0.0475, SC:0.0475 | 0.2735/0.4531/0.2735 | 0.1638 |
| XOR | 0.2009 | 0.2009 | 2.3227 | 0:0.0950, 3:0.9050 | WSC:0.9050, none:0.0950 | 0.2530/0.4941/0.2530 | 0.9050 |
| W_AND_NOT_C | 0.0000 | 0.1393 | 1.2330 | 0:0.0475, 2:0.9525 | WS:0.8665, SC:0.0860, none:0.0475 | 0.2827/0.4869/0.2304 | 0.9525 |
| C_AND_NOT_W | 0.0000 | 0.1393 | 1.2330 | 0:0.0475, 2:0.9525 | SC:0.8665, WS:0.0860, none:0.0475 | 0.2304/0.4869/0.2827 | 0.9525 |

## Frozen limit p_stay = 1.0 (n=4)

| Frozen p_stay=1.0 (n=4) | E_π[Φ] | E_π[φ_main] | Size mass | Identity (mass) | P(R∈MC) | Actual share W/S/C/R (mixture) |
|---|---:|---:|---|---|---:|---|
| mixture hybrid_literacy_xor | 19.1782 | 0.1560 | 0:0.0475, 1:0.2500, 2:0.2500, 3:0.4525 | WSC:0.4525, S:0.2500, WC:0.2500, none:0.0475 | 0.0000 | 0.1934/0.3188/0.1934/0.2944 |
| hybrid_literacy_xor , R=0:LITERACY | 34.6754 | 0.1110 | 1:0.5000, 2:0.5000 | S:0.5000, WC:0.5000 | 0.0000 | — |
| hybrid_literacy_xor , R=1:XOR | 3.6811 | 0.2009 | 0:0.0950, 3:0.9050 | WSC:0.9050, none:0.0950 | 0.0000 | — |
| mixture consensus_parity_ab | 4.5476 | 0.1148 | 0:0.4656, 2:0.0475, 3:0.4869 | WSC:0.4869, none:0.4656, SC:0.0238, WS:0.0238 | 0.0000 | 0.1749/0.3360/0.1749/0.3142 |
| consensus_parity_ab , R=0:AND | 4.5496 | 0.0287 | 0:0.8363, 2:0.0950, 3:0.0688 | none:0.8363, WSC:0.0688, SC:0.0475, WS:0.0475 | 0.0000 | — |
| consensus_parity_ab , R=1:XOR | 4.5455 | 0.2009 | 0:0.0950, 3:0.9050 | WSC:0.9050, none:0.0950 | 0.0000 | — |
| mixture rotating_veto | 2.9779 | 0.1393 | 0:0.0475, 2:0.9525 | SC:0.4763, WS:0.4763, none:0.0475 | 0.0000 | 0.1670/0.3314/0.1670/0.3346 |
| rotating_veto , R=0:W_AND_NOT_C | 2.9779 | 0.1393 | 0:0.0475, 2:0.9525 | WS:0.8665, SC:0.0860, none:0.0475 | 0.0000 | — |
| rotating_veto , R=1:C_AND_NOT_W | 2.9779 | 0.1393 | 0:0.0475, 2:0.9525 | SC:0.8665, WS:0.0860, none:0.0475 | 0.0000 | — |
| mixture permissive_strict | 7.1628 | 0.0287 | 0:0.8363, 2:0.0950, 3:0.0688 | none:0.8363, WSC:0.0688, WS:0.0475, SC:0.0475 | 0.0000 | 0.1906/0.3094/0.1906/0.3094 |
| permissive_strict , R=0:OR | 7.0410 | 0.0287 | 0:0.8363, 2:0.0950, 3:0.0688 | none:0.8363, WSC:0.0688, WS:0.0475, SC:0.0475 | 0.0000 | — |
| permissive_strict , R=1:AND | 7.2846 | 0.0287 | 0:0.8363, 2:0.0950, 3:0.0688 | none:0.8363, WSC:0.0688, SC:0.0475, WS:0.0475 | 0.0000 | — |

Size 0 means no complex with `φ > 0`. `TRUE_MACRO` counts a state when the top macro complex has a coarse-grained unit and `φ > φ_micro + 1e-6`.

## PyPhi 2.0 notes

No new PyPhi 2.0 bug was found. The first run logged 368 `macro.complexes` errors (`AttributeError: 'dict' object has no attribute 'complexes'`); the cause was a local dict named `macro` in the wave script that shadowed the imported `pyphi.macro` module. After renaming it, every macro call succeeded.

One observation worth knowing: at `p_stay = 1.0`, `R` is deterministic and the chain is reducible into two closed classes (2 unit eigenvalues). PyPhi accepts these substrates without error.
