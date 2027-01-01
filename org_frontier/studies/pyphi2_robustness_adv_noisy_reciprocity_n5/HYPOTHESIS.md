# Study 115 (Adversarial Robustness B): Degenerate Reciprocal Channels (Pure Noise, Clamped Bias, Redundant Copy) (n=5)

## Claim Under Attack
"Adding reciprocal return channels restores positive phi_s."

## Pre-Registered Hypotheses
1. H1 (Falsification of naive structural claim): A bidirectional graph whose return channel (users -> platform) is (a) pure independent noise (p=0.5), (b) clamped constant ON (p=0.999 regardless of user state), or (c) a redundant copy of platform's own state fails to restore positive phi_s (phi_s = 0.0 or ~0.0), under BOTH IIT_4_0_2023 and IIT_4_0_2026.
2. H2 (Effective causation requirement): Only an informative, state-differentiating return channel (effective reciprocity) produces substantial positive phi_s under both formalisms.
3. H3 (Parity): PR #185 matches main (bffcf18e) within 1e-12 across all 40 evaluations.
