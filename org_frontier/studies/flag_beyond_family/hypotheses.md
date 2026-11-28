# Hypotheses: flag_beyond_family (written before any PyPhi run of run.py)

Code under test: `form_numbering_flag` in `org_frontier/tie_aware/numbering.py` and the new `--numbering` option of
`org_frontier/tie_aware/cli.py`. The numbering flag was built and validated on the four-party "everyone copies the mediator"
family (default_flag: 288 of 288 on held-out classes). This study asks whether it still matches direct PyPhi runs on networks
of other sizes and shapes. For each network, ALL n! renamings of its n nodes are scored two ways: by the flag (one tie-aware run,
no further PyPhi) and directly (relabel the rules, run `classify_rules_ties`, read `phi_default`). Threshold 1e-9. Pinned PyPhi b78d0e342.

Networks (all deterministic):
- Forms: the 5 built-in 3-node forms in `org_frontier/classifier/forms.py` (6 renamings each = 30 checks).
- Random 3-node: 200 networks, each node's rule a random 8-entry truth table over all 3 nodes (seed 3101; 1,200 checks).
- Random 4-node: 40 networks, each node a random 16-entry truth table (seed 3102; 960 checks).
- Relay family (5 nodes, out of the four-party family): nodes [P1,P2,P3,S1,R]; each P copies S1; S1 = h(P1,P2,P3); R copies S1.
  One network per class of h under permuting its three inputs (80 classes). All 80 get the flag. Direct checks (120 renamings each)
  on: every flagged-sensitive class if there are at most 6 (otherwise 6 chosen with seed 3103), plus 4 classes chosen with seed 3103
  among those that bind under some tie choice and are not flagged sensitive (all of them if fewer than 4).

Disclosure of earlier peeks: I checked without PyPhi that `relabel_rules` produces the same transition table as moving the bits of the
state, for the ats_triad_mediator form (6 renamings). I know from earlier studies that tie-dependent verdicts are rare in random
3-node networks (tie_audit) and that 104 of 676 four-party lockstep classes are numbering-sensitive. I have not run the flag
or any direct check on any network of this study.

H1. Forms: flag verdict equals direct verdict in 30 of 30 checks, flag Φ equals direct `phi_default` within 1e-6 in 30 of 30,
    and 0 of the 5 forms are flagged numbering-sensitive.
H2. Random 3-node: flag verdict equals direct verdict in 1,200 of 1,200 checks; at most 4 of the 200 networks are flagged sensitive.
H3. Random 4-node: flag verdict equals direct verdict in 960 of 960 checks; at most 4 of the 40 networks are flagged sensitive.
H4. Relay family: between 3 and 20 (inclusive) of the 80 classes are flagged numbering-sensitive.
H5. Relay direct checks: flag verdict and flag Φ (within 1e-6) equal the direct values in every one of the checks (all picked classes x 120).
H6. No network in the study (5 + 200 + 40 + 80 = 325) has an effect-side tie, so the flag applies to all 325.
H7. Wall-clock on 5 cores: the flag phase (325 tie tables) takes under 15 minutes and the direct phase under 40 minutes.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these seven is post hoc.
