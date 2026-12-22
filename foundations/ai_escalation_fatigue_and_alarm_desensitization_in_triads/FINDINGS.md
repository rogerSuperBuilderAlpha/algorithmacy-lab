# Findings: AI Escalation Fatigue and Alarm Desensitization in Triads (Wave 215, IIT 4.0 2026)

- PyPhi 2.0 main `929093f0` (2.0.0rc5.dev206+g929093f0); formalism IIT_4_0_2026; eps = 0.05 on all nodes; minimal cm.
- 90 systems (W, S, C), 2 worker processes with per-system checkpoints; 0 errors, 0 warnings, every stationary distribution unique; max stationary residual 1.7e-15.
- At f = 0 the three regimes are identical for every gate: mean P(W = C) 0.752, E[phi_s] 0.1074, alpha_W 32.4%, alpha_S 35.2%, alpha_C 32.4%, alpha_H 64.8%, FULL 59.1%, HUMAN_ONLY 34.8%, MIXED 6.2%.
- Gate convention: AND, OR, XOR and XNOR take (W, C). MAJORITY is MAJ(W, S, C), the lab convention used in the earlier triad studies.
- Run note: the first launch stopped after 108 of 180 checkpoints with no error in the log, during a period when the box OOM killer was active. The rerun resumed from the checkpoints and completed.

## false_alarm_flooding: S fires false alarms, humans discount S and keep their own state
**The AI drops out of the triad. From f = 0.6 the main complex is always a human-only set, and at f = 1 the two humans are two separate single-node complexes.**
- Mean E[phi_s]: 0.1074 -> 0.0926 -> 0.0730 -> 0.0414 -> 0.0174 -> 0.0000.
- Mean FULL: 59.1% -> 20.8% -> 22.8% -> 0% -> 0% -> 0%. Mean HUMAN_ONLY: 34.8% -> 73.4% -> 76.4% -> 100% -> 100% -> 100%.
- Mean alpha_S: 35.2% -> 31.3% -> 26.9% -> 21.7% -> 13.1% -> 0%. Mean alpha_H: 64.8% -> 100%, split evenly (alpha_W = alpha_C = 50.0% at f = 1).
- Mean {W} present = mean {C} present: 0% -> 23.0% -> 29.3% -> 43.6% -> 48.6% -> 100%. Mean {W, C} present: 34.8% -> 53.9% -> 47.9% -> 56.4% -> 51.4% -> 0%.
- Mean P(W = C): 0.752 -> 0.500. The two humans no longer share any information.
- At f = 1 all five gates give the same system.
- XNOR is the exception at low f: its E[phi_s] rises from 0.0872 to 0.1099 at f = 0.4 before falling.

## selective_operator_burnout: W ignores S and follows C, C leans on S
**Share moves from W to C, but the effect on integration depends on the gate. XOR and XNOR become fully integrated; AND, OR and MAJORITY lose their complexes in most states at f = 1.**
- Mean alpha_W: 32.4% -> 27.0%. Mean alpha_C: 32.4% -> 39.9%. Mean alpha_S: 35.2% -> 33.2%. Mean alpha_H: 64.8% -> 66.8%.
- Mean E[phi_s]: 0.1074 -> 0.1267 -> 0.1679 -> 0.1819 (f = 0.6) -> 0.1469 -> 0.0943.
- Mean P(W = C): 0.752 -> 0.671.
- Mean EMPTY: 0% until f = 0.4, then 1.6% (f = 0.6), 1.6% (f = 0.8), 48.9% (f = 1).
- XOR and XNOR (identical results): E[phi_s] 0.0872 -> 0.3548 (f = 0.6) -> 0.2220 (f = 1); FULL 39.3% -> 100% at f = 0.8 and f = 1; P(W = C) 0.691 -> 0.500.
- AND and OR (identical results): E[phi_s] 0.1199 -> 0.0043 at f = 1; EMPTY 84.9% at f = 1; P(W = C) stays about 0.78.
- MAJORITY: E[phi_s] 0.1230 -> 0.0191 at f = 1; EMPTY 74.9% at f = 1.

## calibrated_alert_throttling: S fires only when the humans agree, humans keep 50/50 attention
**Throttling moves every gate to the baseline AND system at f = 1. On average the triad stays integrated and alignment rises.**
- At f = 1 all five gates equal the baseline AND system exactly: P(W = C) 0.789, E[phi_s] 0.1199, alpha_S 31.9%, FULL 71.4%.
- The AND gate is unchanged at every f.
- Mean P(W = C): 0.752 -> 0.789. Mean FULL: 59.1% -> 71.4%. Mean alpha_H: 64.8% -> 68.1%. Mean alpha_S: 35.2% -> 31.9%.
- Mean E[phi_s]: 0.1074 -> 0.1152 -> 0.1129 -> 0.1158 -> 0.1219 -> 0.1199.
- XNOR dips on the way: E[phi_s] 0.0872 -> 0.0556 at f = 0.6, FULL 39.3% -> 17.0% at f = 0.8, then 0.1199 and 71.4% at f = 1.

## Comparison at f = 1 (means over 5 gates)
| Regime | P(W = C) | E[phi_s] | alpha_W | alpha_S | alpha_C | alpha_H | FULL | HUMAN_ONLY | EMPTY |
|---|---|---|---|---|---|---|---|---|---|
| baseline (f = 0) | 0.752 | 0.1074 | 32.4% | 35.2% | 32.4% | 64.8% | 59.1% | 34.8% | 0% |
| false_alarm_flooding | 0.500 | 0.0000 | 50.0% | 0.0% | 50.0% | 100% | 0% | 100% | 0% |
| selective_operator_burnout | 0.671 | 0.0943 | 27.0% | 33.2% | 39.9% | 66.8% | 42.6% | 0% | 48.9% |
| calibrated_alert_throttling | 0.789 | 0.1199 | 34.0% | 31.9% | 34.0% | 68.1% | 71.4% | 28.6% | 0% |

False alarms that make humans stop listening remove the AI from the triad and leave the humans uncoupled. One operator burning out shifts share to the other human, and whether the triad holds together then depends on the AI's gate. Throttling alerts to unanimous cases keeps the triad integrated.

## PyPhi 2.0 audit
- Max stationary residual 1.7e-15; 0 exceptions, 0 warnings, 0 non-unique stationary distributions.
- cm = ones vs minimal cm on all 90 systems: 5 differ, and in each case only E_pi_Phi changes; phi_s, shares, macro results, complex support and dominant complex set are unchanged.
  - false_alarm_flooding XOR f = 0.2: E_pi_Phi 4.601811 (ones) vs 4.387017 (minimal).
  - false_alarm_flooding XOR f = 0.4: 6.401061 vs 6.117195.
  - false_alarm_flooding XNOR f = 0.2: 7.768879 vs 7.977969.
  - false_alarm_flooding XNOR f = 0.4: 16.723764 vs 17.064347.
  - selective_operator_burnout MAJORITY f = 1.0: 7.907360 vs 7.929469.
- This is the known cm over-specification behaviour already saved as `repros/repro_wave107_cm_overspecification_changes_phi.py`. No new bug, no new reproducer.
