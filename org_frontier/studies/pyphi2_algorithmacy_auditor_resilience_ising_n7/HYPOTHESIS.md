# Study 46: Auditor Resilience Against Platform Capture in a 7-Unit Ising System (n=7)

## Pre-Registered Hypotheses
1. H1 (Oversight coupling threshold): On a 7-unit Ising governance network (1 platform hub, 4 user nodes, 2 independent auditor nodes), increasing symmetric auditor-platform coupling J_aud from 0.0 to 0.8 increases mean phi_s monotonically across temperatures T in {1.0, 1.5}.
2. H2 (Capture suppression): Replacing symmetric auditor coupling with one-way platform-to-auditor capture (J_aud_to_plat = 0) reduces mean phi_s by more than 50% relative to symmetric oversight.
3. H3 (PyPhi 2.0 parity and invariance): PR #185 matches main (bffcf18e) within 1e-12 on all 24 n=7 Ising SIA evaluations and passes 2/2 unit-permutation invariance checks.
