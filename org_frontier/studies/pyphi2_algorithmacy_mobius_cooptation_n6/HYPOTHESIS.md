# Study 42: Six-Unit Mobius Cooptation Spectrum Across Noise Temperatures

## Motivation

Roger Hunt frames algorithmacy around David Stark's Mobius form and cooptation as a coordination structure combining threat, blackmail, inspiration, and reason. This study models a 6-unit Mobius-folded network (two 3-unit rings coupled with a twist) across four coordination regimes and four Ising temperatures, evaluating system-level integrated information (phi_s) on both PyPhi 2.0 main (bffcf18e) and PR #185 (20f48af6).

## Pre-Registered Hypotheses

- H1: The reason regime (symmetric bidirectional Mobius parity/antiferromagnetic coupling) achieves strictly higher mean phi_s than the threat regime (unidirectional coercive drive) at every tested temperature (T in {0.4, 0.7, 1.0, 1.4}).
- H2: The blackmail regime (asymmetric conditional coercion with partial feedback) yields intermediate mean phi_s strictly above threat and strictly below reason at T = 0.7 and T = 1.0.
- H3: PR #185 (20f48af6) matches main (bffcf18e) to within 1e-12 on all 96 grid evaluations, passes all 4 unit-permutation invariance checks, and runs faster with lower peak memory.
