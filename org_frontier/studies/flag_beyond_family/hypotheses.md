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

---

## Addendum (written after the first run, before any run of run_ring.py)

First-run results (results/score.json): H1, H3, H6, H7 held; H2 refuted on its second clause (9 of 200 flagged sensitive, not at most 4;
all 1,200 verdict checks matched); H4 refuted (0 of 80 relay classes flagged sensitive); H5 untestable because no relay class binds
under any tie choice (phi_some = 0 for all 80), so no direct checks were picked. My reading, not yet tested: the relay node R only
listens, nothing reads it, so any such network can be split off at R and has zero Φ. The follow-up tests the flag on a relay that closes
the loop.

Ring-relay family (5 nodes): nodes [P1,P2,P3,S1,R]; R copies S1; each P copies R; S1 = h(P1,P2,P3). Same 80 classes of h, same
selection rule for direct checks (sensitive classes if at most 6 else 6 with seed 3103, plus 4 non-sensitive binders with seed 3103),
all 120 renamings per picked class. Peeks: none of this family has been run.

H8. All 80 ring-relay classes have no effect-side tie (the flag applies to 80 of 80).
H9. Between 8 and 40 (inclusive) of the 80 classes bind under some tie choice.
H10. Between 1 and 15 (inclusive) of the 80 classes are flagged numbering-sensitive.
H11. In every direct check of the picked classes (picked classes x 120), the flag verdict equals the direct verdict and the flag Φ
     equals the direct `phi_default` within 1e-6.
H12. The direct phase (at most 10 classes x 120 runs) takes under 30 minutes on 5 cores.
