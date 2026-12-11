# Replication audit: pre-registered predictions (committed before any audit script)

Dec 7 2026 sprint, replication-audit lane. We re-run five headline findings that the README's thread list
leans on, under settings changed on purpose, and say in advance whether each claim should hold or break.

Headline claims audited (source in brackets):
- C1 [threads/phi_ladder] About 90% of random triadic three-party forms sit on one of four Phi values (0.415, 0.830, 1.000, 2.000).
- C2 [threads/momentary] A triad is irreducible at a minority of its reachable states (mean fraction 0.36).
- C3 [threads/momentary] About half of triads are irreducible at exactly one state.
- C4 [threads/fragility] AND mediator: removing the mediator loses all Phi (1.000), removing a party loses none (0.000). XOR mediator: removing any node loses all.
- C5 [threads/mediation_boundary] With parties that copy the mediator, a mediator that depends on both parties in the same monotone direction (AND, OR, NAND, NOR) gives Phi = 2 at three nodes; mixed-direction and parity mediators give less.

Changed settings ("variants"):
- V0 base: the original settings (PyPhi PRECISION 13, SYSTEM_PARTITION_TYPE SET_UNI/BI, PARTITION_TYPE ALL).
- V1 PRECISION 4.
- V2 SYSTEM_PARTITION_TYPE DIRECTED_BI (a different system-cut scheme).
- V3 PARTITION_TYPE BI (mechanism partitions restricted to bipartitions).
- V4 different seeds (12, 13) for the random-form claims C1-C3.
- V5 nearby parameters: irreducibility threshold 1e-6 instead of 1e-9, ladder tolerance 1e-2 instead of 1e-3.

Because the box is heavily loaded, C1-C3 use small samples (tens of forms per variant, not 3000); results are
read against a band, not the exact headline figure.

Predictions (holds = the claim's direction and band survive):
- H1 C1 holds under V0, V1, V4, V5 (>= 80% on the four rungs). Breaks under V2 (a different cut scheme changes the Phi values, so the rungs move).
- H2 C2 holds under every variant (mean fraction < 0.5).
- H3 C3 holds under V0, V1, V4, V5 (single-state share 35-65%). No prediction under V2/V3.
- H4 C4 holds under V0, V1, V3, V5. Breaks under V2.
- H5 C5 holds under V0, V1, V3 (the four same-direction monotone mediators give exactly Phi = 2, all others < 2). Breaks under V2.
