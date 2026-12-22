# Findings: AI Preference Learning and RLHF Feedback Loops in Triads (Wave 212, IIT 4.0 2026)

- PyPhi 2.0 main `929093f0` (2.0.0rc5.dev206+g929093f0); formalism IIT_4_0_2026; eps = 0.05 on all nodes; minimal cm.
- 90 systems (W, S, C), 2 worker processes with per-system checkpoints, 167.9 s; 0 errors, 0 warnings, every stationary distribution unique; max stationary residual 1.6e-15.
- At eta = 0 the three regimes are identical for every gate: mean P(W = C) 0.752, E[phi_s] 0.1074, alpha_W 32.4%, alpha_S 35.2%, alpha_C 32.4%, alpha_H 64.8%, FULL 59.1%, HUMAN_ONLY 34.8%, MIXED 6.2%.
- No state has an empty complex set in any of the 90 systems.
- Model choice: the brief says S shifts "from its baseline gate" to the target rule with weight eta. This study implements that as the linear blend p_S = (1 - eta) g + eta target.

## single_annotator_rlhf: S shifts toward copying annotator W
**The triad mostly stays integrated, but share moves from C to W. The combined human share barely changes, and {W, S} appears at intermediate strength.**
- Mean alpha_W: 32.4% -> 33.6% -> 35.1% -> 36.5% -> 38.0% -> 39.4% (eta = 1). Mean alpha_C: 32.4% -> 31.2% -> 30.0% -> 28.7% -> 27.2% -> 25.6%.
- Mean alpha_S: 35.2% -> 35.0%. Mean alpha_H: 64.8% -> 65.0%.
- Mean FULL: 59.1% -> 57.5% -> 55.7% -> 53.5% -> 50.7% -> 58.2%. Mean MIXED: 6.2% -> 26.8% (eta = 0.8) -> 7.9%.
- Mean {W, S} present: 3.1% -> 6.0% -> 0% -> 12.0% -> 26.8% (eta = 0.8) -> 7.9%.
- Mean {W, C} present: 34.8% -> 43.4% (eta = 0.4) -> 22.5% (eta = 0.8) -> 34.0%.
- Mean E[phi_s]: 0.1074 -> 0.1210. Mean P(W = C): 0.752 -> 0.736.
- At eta = 1 all five gates give the same system: alpha_W 39.4%, alpha_C 25.6%, FULL 58.2%.

## majority_preference_rlhf: S shifts toward MAJORITY(W, S, C)
**Consensus-seeking RLHF pulls every gate toward the baseline MAJORITY system. S gains share, the humans lose a little, and the triad stays integrated.**
- At eta = 1 all five gates equal the baseline MAJORITY system exactly.
- Mean alpha_S: 35.2% -> 36.0% -> 36.7% -> 37.6% -> 38.4% -> 39.1%. Mean alpha_H: 64.8% -> 60.9%.
- Mean FULL: 59.1% -> 59.9% -> 60.6% -> 61.2% -> 61.4% -> 74.0%.
- Mean PURE_AI: 0% -> 2.1% (eta = 0.6) -> 7.8% (eta = 0.8) -> 0%.
- Mean E[phi_s]: 0.1074 -> 0.1230. Mean P(W = C): 0.752 -> 0.800.
- The MAJORITY gate itself is unchanged at every eta, because its baseline gate already is MAJ(W, S, C).

## contrarian_redteam_rlhf: S shifts toward XOR(W, C)
**Disagreement-amplifying feedback pulls every gate toward the baseline XOR system. Integration dips at intermediate strength, and {W, C} peaks there.**
- At eta = 1 all five gates equal the baseline XOR system exactly: P(W = C) 0.691, E[phi_s] 0.0872, {W, C} dominant.
- Mean E[phi_s]: 0.1074 -> 0.0998 -> 0.0790 -> 0.0749 (eta = 0.6) -> 0.0870 -> 0.0872.
- Mean {W, C} present: 34.8% -> 54.2% -> 63.5% (eta = 0.4) -> 59.6% -> 47.7% -> 45.3%.
- Mean FULL: 59.1% -> 38.0% -> 33.5% -> 32.1% -> 36.8% -> 39.3%.
- Mean alpha_S: 35.2% -> 34.2% (eta = 0.4) -> 36.6%. Mean alpha_H: 64.8% -> 63.4%.
- Mean P(W = C): 0.752 -> 0.687 (eta = 0.8) -> 0.691.

## Comparison at eta = 1 (means over 5 gates)
| Regime | P(W = C) | E[phi_s] | alpha_W | alpha_S | alpha_C | alpha_H | FULL | HUMAN_ONLY |
|---|---|---|---|---|---|---|---|---|
| baseline (eta = 0) | 0.752 | 0.1074 | 32.4% | 35.2% | 32.4% | 64.8% | 59.1% | 34.8% |
| single_annotator_rlhf | 0.736 | 0.1210 | 39.4% | 35.0% | 25.6% | 65.0% | 58.2% | 34.0% |
| majority_preference_rlhf | 0.800 | 0.1230 | 30.4% | 39.1% | 30.4% | 60.9% | 74.0% | 26.0% |
| contrarian_redteam_rlhf | 0.691 | 0.0872 | 31.7% | 36.6% | 31.7% | 63.4% | 39.3% | 45.3% |

Each RLHF rule replaces the AI's own gate with its target at eta = 1, so the outcome is decided by that target: copying one annotator makes the triad asymmetric, majority feedback makes it a majority system, and contrarian feedback makes it an XOR system.

## PyPhi 2.0 audit
- Max stationary residual 1.6e-15; 0 exceptions, 0 warnings, 0 non-unique stationary distributions.
- cm = ones vs minimal cm on all 90 systems: 0 differences. The minimal cm has no self-connections, which is expected. No new bug, no new reproducer.
