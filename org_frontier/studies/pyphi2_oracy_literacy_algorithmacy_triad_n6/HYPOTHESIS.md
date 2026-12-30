# Study 31: Oracy, Literacy, and Algorithmacy Triadic Coordination Architectures (n = 6)

**Pre-registered:** 2026-12-29 02:55 EST (written before execution)
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)
**Formalisms:** `IIT_4_0_2023` and `IIT_4_0_2026`

## Design
Four 6-unit coordination architectures evaluated across 3 noise levels (`eps in {0.04, 0.10, 0.18}`), 4 stratified states (`0, 21, 42, 63`), and both IIT 4.0 formalisms (96 SIA evaluations + 8 bit-flip/permutation invariance checks):
1. `oracy_dyadic`: Three parochial dyads `(0,1)`, `(2,3)`, `(4,5)` with strong intra-dyad copy/parity coupling and weak (`0.15`) cross-dyad drift.
2. `literacy_moderated`: Four participants `(0..3)` coupled via two representational mediator units `(4,5)` using transparent majority/copy aggregation.
3. `algorithmacy_cooptive`: Four participants `(0..3)` mediated by two opaque cooptive units `(4,5)` blending threat (clamp), blackmail (asymmetric gate), inspiration (broadcast), and reason (parity).
4. `algorithmacy_reason`: Four participants `(0..3)` mediated by two irreducible triadic parity/XOR deliberation units `(4,5)`.

## Pre-Registered Hypotheses
- **H1:** Under `IIT_4_0_2026`, `oracy_dyadic` yields the lowest mean `phi_s` across all noise levels (parochial dyadic decomposability), while `algorithmacy_reason` yields the highest mean `phi_s`.
- **H2:** Under `IIT_4_0_2026` at moderate noise (`eps = 0.10`), `algorithmacy_cooptive` exceeds `literacy_moderated` in mean `phi_s`.
- **H3:** `main` (`bffcf18e`) and PR #185 (`20f48af6`) agree to within `1e-12` across all 96 SIA evaluations with 0/8 invariance failures, and PR #185 runs faster with lower peak memory.
