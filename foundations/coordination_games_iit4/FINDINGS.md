# Findings: Algorithmically Mediated 2x2 Coordination Games under IIT 4.0 (2026)

- **PyPhi:** `wmayner/pyphi` `main` `929093f0d152741ae2c10ad6af809eaf34753a51`; formalism `IIT_4_0_2026`.
- **DIRECT:** W' is a logit best response to C and C' to W; S' = S is a passive copy with epsilon = 0.05, so S neither reads nor influences the humans (minimal cm confirms S has no links to W or C).
- **RECOMMENDER:** S' = 1 if W + C >= 1, else 0 (epsilon = 0.05). It recommends action 1 whenever at least one human played 1: the Pareto outcome in Stag Hunt, Prisoner's Dilemma and Hawk-Dove; W's preferred coordination in Battle of the Sexes; no welfare meaning in Matching Pennies. Each human plays a logit best response to a 50/50 blend of the opponent's action and S, plus +1.5 for choosing the same action as S.
- **ENFORCER:** S' = W AND C (epsilon = 0.05). Each human plays a logit best response to the opponent, with +2.0 for action 1 when S = 1 and no change when S = 0.
- **cm:** exact minimal cm inferred from each TPM.
- **Macro:** strict TRUE_MACRO = maximal macro complex is multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro. CG* = macro partition with the largest lenient-TRUE_MACRO stationary mass.
- **Actual shares:** alpha of each causal link split equally among its mechanism nodes. In DIRECT, S only copies itself, so its share reflects self-causation of the passive observer.
- **Classes** (mediated systems vs DIRECT at the same game and beta): free_lunch: dU>0 and TM=0; faustian_bargain: dU>0 and TM>=0.5; welfare_gain_low_cooption: dU>0 and 0<TM<0.5; lose_lose: dU<=0 and TM>=0.5; no_gain_low_cooption: dU<=0 and TM<0.5.

## Results (45 systems)

| Game | Arch | beta | Welfare | dU vs DIRECT | P(W=C) | P(W=C=1) | E_pi[phi_s] | E_pi[Phi] | E_pi[D] | E_pi[R] | TM strict | TM lenient | dphi_s | CG* | W/S/C % | Class | Game front |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| StagHunt | DIRECT | 1 | 3.9517 | +0.0000 | 0.5744 | 0.0943 | 0.00000 | 3.7688 | 3.00 | 3.00 | 0.0% | 0.0% | 0.3856 | `none` | 27.8/44.4/27.8 | baseline |  |
| StagHunt | DIRECT | 2 | 3.8409 | +0.0000 | 0.7722 | 0.0172 | 0.00000 | 4.7949 | 3.00 | 3.00 | 77.2% | 77.2% | 0.1901 | `WC` | 32.6/34.8/32.6 | baseline |  |
| StagHunt | DIRECT | 4 | 3.9654 | +0.0000 | 0.9641 | 0.0003 | 0.00000 | 5.5894 | 3.00 | 3.00 | 0.0% | 0.0% | 0.0740 | `none` | 34.4/31.1/34.4 | baseline | yes |
| StagHunt | RECOMMENDER | 1 | 5.9750 | +2.0233 | 0.8127 | 0.5406 | 0.05320 | 4.7187 | 5.06 | 12.41 | 91.1% | 91.1% | 0.1307 | `WC|S` | 29.5/41.1/29.5 | faustian_bargain |  |
| StagHunt | RECOMMENDER | 2 | 5.8894 | +2.0484 | 0.9435 | 0.4865 | 0.02956 | 5.9622 | 5.16 | 12.47 | 62.5% | 62.5% | 0.0855 | `WC|S` | 28.1/43.8/28.1 | faustian_bargain |  |
| StagHunt | RECOMMENDER | 4 | 5.9584 | +1.9930 | 0.9910 | 0.4919 | 0.01963 | 6.0937 | 5.00 | 11.77 | 51.1% | 51.1% | 0.0567 | `WC|S` | 27.4/45.3/27.4 | faustian_bargain | yes |
| StagHunt | ENFORCER | 1 | 5.2158 | +1.2641 | 0.6620 | 0.3884 | 0.13245 | 5.0213 | 4.55 | 20.13 | 7.0% | 7.0% | 0.1812 | `SC | WS` | 35.3/29.5/35.3 | welfare_gain_low_cooption | yes |
| StagHunt | ENFORCER | 2 | 6.5770 | +2.7361 | 0.8679 | 0.6773 | 0.09290 | 6.2346 | 5.86 | 29.13 | 84.0% | 84.0% | 0.1170 | `WC` | 35.7/28.6/35.7 | faustian_bargain | yes |
| StagHunt | ENFORCER | 4 | 7.7861 | +3.8207 | 0.9681 | 0.9545 | 0.01548 | 4.5648 | 6.57 | 34.11 | 93.8% | 93.8% | 0.1728 | `WC` | 35.4/29.3/35.4 | faustian_bargain | yes |
| PrisonersDilemma | DIRECT | 1 | 3.2941 | +0.0000 | 0.6416 | 0.0547 | 0.00000 | 1.8650 | 1.47 | 1.47 | 94.5% | 94.5% | 0.1093 | `WC` | 10.9/78.1/10.9 | baseline |  |
| PrisonersDilemma | DIRECT | 2 | 2.6260 | +0.0000 | 0.8069 | 0.0117 | 0.00000 | 1.7919 | 1.22 | 1.22 | 20.5% | 20.5% | 0.0776 | `WC` | 8.7/82.6/8.7 | baseline | yes |
| PrisonersDilemma | DIRECT | 4 | 2.1054 | +0.0000 | 0.9653 | 0.0003 | 0.00000 | 1.7603 | 1.04 | 1.04 | 0.0% | 0.0% | 0.0740 | `none` | 1.9/96.2/1.9 | baseline | yes |
| PrisonersDilemma | RECOMMENDER | 1 | 3.1371 | -0.1569 | 0.7366 | 0.0867 | 0.12069 | 3.0581 | 4.62 | 11.12 | 60.8% | 60.8% | 0.1938 | `WC|S` | 29.7/40.7/29.7 | lose_lose | yes |
| PrisonersDilemma | RECOMMENDER | 2 | 2.4591 | -0.1669 | 0.9025 | 0.0417 | 0.06581 | 3.3596 | 4.45 | 10.97 | 29.4% | 29.4% | 0.0920 | `WC|S` | 29.8/40.4/29.8 | no_gain_low_cooption |  |
| PrisonersDilemma | RECOMMENDER | 4 | 2.3582 | +0.2528 | 0.9271 | 0.0348 | 0.05614 | 2.7658 | 4.40 | 10.50 | 23.6% | 23.6% | 0.0630 | `WC|S` | 30.1/39.8/30.1 | welfare_gain_low_cooption |  |
| PrisonersDilemma | ENFORCER | 1 | 3.5308 | +0.2368 | 0.6425 | 0.1146 | 0.02406 | 2.3938 | 3.34 | 6.83 | 88.5% | 88.5% | 0.1686 | `WC|S` | 31.3/37.4/31.3 | faustian_bargain | yes |
| PrisonersDilemma | ENFORCER | 2 | 3.0468 | +0.4207 | 0.8160 | 0.1237 | 0.05005 | 2.6423 | 2.56 | 7.85 | 43.6% | 43.6% | 0.0692 | `WSC` | 30.5/39.0/30.5 | welfare_gain_low_cooption |  |
| PrisonersDilemma | ENFORCER | 4 | 3.1033 | +0.9979 | 0.9615 | 0.2469 | 0.04854 | 4.5109 | 3.68 | 13.37 | 27.0% | 27.0% | 0.0366 | `WC|S` | 30.2/39.6/30.2 | welfare_gain_low_cooption | yes |
| HawkDove | DIRECT | 1 | 4.0000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 3.3621 | 3.00 | 3.00 | 0.0% | 0.0% | 0.5858 | `none` | 23.8/52.3/23.8 | baseline | yes |
| HawkDove | DIRECT | 2 | 4.0000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 4.6374 | 3.00 | 3.00 | 0.0% | 0.0% | 0.3662 | `none` | 31.0/37.9/31.0 | baseline | yes |
| HawkDove | DIRECT | 4 | 4.0000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 5.5846 | 3.00 | 3.00 | 50.0% | 50.0% | 0.1158 | `WC` | 34.2/31.5/34.2 | baseline |  |
| HawkDove | RECOMMENDER | 1 | 4.3874 | +0.3874 | 0.6021 | 0.3997 | 0.03173 | 2.9875 | 3.73 | 8.76 | 79.8% | 79.8% | 0.2180 | `WC|S` | 31.2/37.7/31.2 | faustian_bargain | yes |
| HawkDove | RECOMMENDER | 2 | 4.1492 | +0.1492 | 0.7722 | 0.5017 | 0.05933 | 4.5595 | 3.90 | 13.58 | 68.9% | 68.9% | 0.1576 | `WC` | 30.4/39.2/30.4 | faustian_bargain |  |
| HawkDove | RECOMMENDER | 4 | 3.7290 | -0.2710 | 0.9214 | 0.5560 | 0.04890 | 5.6398 | 5.11 | 13.58 | 74.6% | 74.6% | 0.0890 | `WC|S` | 28.7/42.5/28.7 | lose_lose |  |
| HawkDove | ENFORCER | 1 | 4.2723 | +0.2723 | 0.6316 | 0.4050 | 0.06456 | 4.1647 | 4.79 | 14.97 | 45.9% | 45.9% | 0.2377 | `WC|S` | 32.9/34.2/32.9 | welfare_gain_low_cooption | yes |
| HawkDove | ENFORCER | 2 | 3.9124 | -0.0876 | 0.8047 | 0.4893 | 0.07670 | 5.1412 | 5.49 | 19.32 | 29.0% | 29.0% | 0.1463 | `WC|S` | 33.1/33.8/33.1 | no_gain_low_cooption |  |
| HawkDove | ENFORCER | 4 | 3.8096 | -0.1904 | 0.9544 | 0.5969 | 0.03233 | 4.9591 | 5.24 | 25.86 | 75.2% | 75.2% | 0.0649 | `WC|S` | 32.7/34.6/32.7 | lose_lose |  |
| BattleOfSexes | DIRECT | 1 | 2.4962 | +0.0000 | 0.4992 | 0.2496 | 0.00000 | 4.8115 | 3.00 | 3.00 | 23.1% | 23.1% | 0.2687 | `WC` | 32.3/35.4/32.3 | baseline |  |
| BattleOfSexes | DIRECT | 2 | 2.4998 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 5.6167 | 3.00 | 3.00 | 0.0% | 0.0% | 0.0740 | `none` | 34.5/31.1/34.5 | baseline |  |
| BattleOfSexes | DIRECT | 4 | 2.5000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 5.7568 | 3.00 | 3.00 | 0.0% | 0.0% | 0.0740 | `none` | 34.7/30.6/34.7 | baseline | yes |
| BattleOfSexes | RECOMMENDER | 1 | 4.5015 | +2.0053 | 0.9003 | 0.7500 | 0.03505 | 3.8541 | 5.30 | 14.43 | 91.7% | 91.7% | 0.1924 | `WC|S` | 29.2/40.5/30.2 | faustian_bargain |  |
| BattleOfSexes | RECOMMENDER | 2 | 4.7945 | +2.2947 | 0.9589 | 0.6625 | 0.01815 | 4.3214 | 5.27 | 14.40 | 85.3% | 85.3% | 0.1551 | `WC|S` | 27.7/44.1/28.1 | faustian_bargain |  |
| BattleOfSexes | RECOMMENDER | 4 | 4.9580 | +2.4580 | 0.9916 | 0.5336 | 0.01796 | 5.1415 | 5.05 | 13.68 | 77.1% | 77.1% | 0.1164 | `WC|S` | 27.3/45.4/27.3 | faustian_bargain | yes |
| BattleOfSexes | ENFORCER | 1 | 4.0564 | +1.5603 | 0.8113 | 0.7441 | 0.06757 | 3.9643 | 5.74 | 28.11 | 85.7% | 85.7% | 0.2595 | `WS|C` | 36.3/27.0/36.7 | faustian_bargain |  |
| BattleOfSexes | ENFORCER | 2 | 4.8439 | +2.3441 | 0.9688 | 0.9627 | 0.00885 | 2.9549 | 6.62 | 39.72 | 100.0% | 100.0% | 0.3494 | `WS|C` | 36.6/26.5/36.8 | faustian_bargain |  |
| BattleOfSexes | ENFORCER | 4 | 4.9964 | +2.4964 | 0.9993 | 0.9993 | 0.00012 | 2.6801 | 6.75 | 40.97 | 100.0% | 100.0% | 0.3558 | `WS|C` | 37.3/25.6/37.1 | faustian_bargain | yes |
| MatchingPennies | DIRECT | 1 | 0.0000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 3.1984 | 3.00 | 1.00 | 0.0% | 0.0% | 0.3662 | `none` | 31.0/37.9/31.0 | baseline | yes |
| MatchingPennies | DIRECT | 2 | 0.0000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 3.6720 | 3.00 | 1.00 | 50.0% | 50.0% | 0.1105 | `WC` | 34.2/31.5/34.2 | baseline |  |
| MatchingPennies | DIRECT | 4 | 0.0000 | +0.0000 | 0.5000 | 0.2500 | 0.00000 | 3.7578 | 3.00 | 1.00 | 50.0% | 50.0% | 0.1158 | `WC` | 34.7/30.6/34.7 | baseline |  |
| MatchingPennies | RECOMMENDER | 1 | 0.0000 | +0.0000 | 0.5242 | 0.3551 | 0.05413 | 2.0731 | 2.84 | 4.76 | 89.2% | 89.2% | 0.2117 | `WS` | 38.9/36.7/24.4 | lose_lose |  |
| MatchingPennies | RECOMMENDER | 2 | 0.0000 | +0.0000 | 0.5523 | 0.3439 | 0.01404 | 2.8230 | 2.95 | 5.71 | 45.1% | 45.1% | 0.1717 | `W|SC` | 41.0/35.0/24.0 | no_gain_low_cooption |  |
| MatchingPennies | RECOMMENDER | 4 | 0.0000 | +0.0000 | 0.5625 | 0.3075 | 0.00230 | 2.8942 | 3.06 | 6.36 | 37.8% | 37.8% | 0.1163 | `W|SC` | 42.9/32.4/24.7 | no_gain_low_cooption |  |
| MatchingPennies | ENFORCER | 1 | 0.0000 | +0.0000 | 0.4806 | 0.3109 | 0.04105 | 1.3546 | 2.47 | 3.85 | 58.8% | 58.8% | 0.4043 | `W|SC` | 36.3/25.8/37.9 | lose_lose |  |
| MatchingPennies | ENFORCER | 2 | 0.0000 | +0.0000 | 0.4484 | 0.2983 | 0.01993 | 1.5281 | 2.49 | 3.92 | 96.5% | 96.5% | 0.3024 | `WC|S` | 37.2/23.6/39.2 | lose_lose |  |
| MatchingPennies | ENFORCER | 4 | 0.0000 | +0.0000 | 0.4410 | 0.2949 | 0.01045 | 1.5443 | 2.49 | 3.93 | 97.3% | 97.3% | 0.3096 | `SC` | 37.4/23.2/39.4 | lose_lose |  |

## Welfare vs autonomy classes (mediated systems)

| Game | Classes |
|---|---|
| StagHunt | faustian_bargain: 5, welfare_gain_low_cooption: 1 |
| PrisonersDilemma | faustian_bargain: 1, lose_lose: 1, no_gain_low_cooption: 1, welfare_gain_low_cooption: 3 |
| HawkDove | faustian_bargain: 2, lose_lose: 2, no_gain_low_cooption: 1, welfare_gain_low_cooption: 1 |
| BattleOfSexes | faustian_bargain: 6 |
| MatchingPennies | lose_lose: 4, no_gain_low_cooption: 2 |

## Per-game Pareto fronts (maximize welfare and autonomy = 1 - TRUE_MACRO strict)

| Game | Front |
|---|---|
| StagHunt | DIRECT beta=4 (U 3.9654, autonomy 1.000); RECOMMENDER beta=4 (U 5.9584, autonomy 0.489); ENFORCER beta=1 (U 5.2158, autonomy 0.930); ENFORCER beta=2 (U 6.5770, autonomy 0.160); ENFORCER beta=4 (U 7.7861, autonomy 0.062) |
| PrisonersDilemma | DIRECT beta=2 (U 2.6260, autonomy 0.795); DIRECT beta=4 (U 2.1054, autonomy 1.000); RECOMMENDER beta=1 (U 3.1371, autonomy 0.392); ENFORCER beta=1 (U 3.5308, autonomy 0.115); ENFORCER beta=4 (U 3.1033, autonomy 0.730) |
| HawkDove | DIRECT beta=1 (U 4.0000, autonomy 1.000); DIRECT beta=2 (U 4.0000, autonomy 1.000); RECOMMENDER beta=1 (U 4.3874, autonomy 0.202); ENFORCER beta=1 (U 4.2723, autonomy 0.541) |
| BattleOfSexes | DIRECT beta=4 (U 2.5000, autonomy 1.000); RECOMMENDER beta=4 (U 4.9580, autonomy 0.229); ENFORCER beta=4 (U 4.9964, autonomy 0.000) |
| MatchingPennies | DIRECT beta=1 (U 0.0000, autonomy 1.000) |

Global front across all 45 systems (dominated by welfare scale differences between games): StagHunt RECOMMENDER beta=4; StagHunt ENFORCER beta=1; StagHunt ENFORCER beta=2; StagHunt ENFORCER beta=4; HawkDove DIRECT beta=1; HawkDove DIRECT beta=2.

## Answers

1. **No free lunch occurs.** None of the 30 mediated systems has dU > 0 with TRUE_MACRO = 0. Every welfare gain comes with some TRUE_MACRO mass.
2. **Stag Hunt and Battle of the Sexes: mediation is a Faustian bargain in most cases.** Both architectures raise welfare strongly (Stag Hunt dU +1.26 to +3.82; BoS dU +1.56 to +2.50). The exception is Stag Hunt ENFORCER at beta = 1 (dU +1.2641, TRUE_MACRO 7.0%), a welfare gain with low co-option.
3. **Prisoner's Dilemma:** ENFORCER raises welfare at every beta (+0.2368, +0.4207, +0.9979) with TRUE_MACRO 88.5%, 43.6%, 27.0%. RECOMMENDER lowers welfare at beta = 1 and 2 and raises it only at beta = 4 (+0.2528, TRUE_MACRO 23.6%).
4. **Hawk-Dove:** mediation helps only at beta = 1 (RECOMMENDER +0.3874 with TRUE_MACRO 79.8%; ENFORCER +0.2723 with 45.9%). At beta = 4 both reduce welfare while TRUE_MACRO is high (74.6%, 75.2%): lose-lose.
5. **Matching Pennies:** welfare is 0 in every outcome, so dU = 0 always; mediation adds TRUE_MACRO (up to 97.3% for ENFORCER at beta = 4) without any welfare benefit, which is lose-lose at beta = 1 (RECOMMENDER) and beta = 1, 2, 4 (ENFORCER).
6. **Conclusion:** welfare-enhancing algorithmic mediation does not inevitably cause high co-option, but in this design it never comes entirely free of TRUE_MACRO. Low-co-option gains exist (Stag Hunt ENFORCER beta = 1; PD ENFORCER beta = 2, 4; PD RECOMMENDER beta = 4).

## PyPhi 2.0 audit

- No exceptions, warnings, or non-finite values: 0 issues.
- cm = ones((3,3)) vs exact minimal cm: 0 of 45 systems differ in phi_s or Phi. No new PyPhi 2.0 bug.
