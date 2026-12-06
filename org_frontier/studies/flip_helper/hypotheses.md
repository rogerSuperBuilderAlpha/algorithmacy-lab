# Hypotheses: flip_helper (written before any run of run.py)

Code under test: the new value-flip option of `org_frontier/tie_aware/numbering.py` (`default_phi_under(..., flip=True)`,
`numbering_flag(..., with_flips=True)`, `form_numbering_flag(..., with_flips=True)`, `complement_rules`) and the new `--flips`
option of `org_frontier/tie_aware/cli.py` (used with `--numbering`). A "value flip" is the same network with every node's 0 and 1
swapped; it sends state index i to 2^n - 1 - i, so the order of tied states reverses and the default pick becomes the HIGHEST index
of the original table (flip_default_pick: 16 of 16 differing profiles, 8 of 8 controls). The helper claims this without any new PyPhi run:
for each of the 2 x n! renamings (each node renaming, with and without the flip) it scores the default verdict from one tie table.

Direct check: for each network and each of the n! renamings p, build `complement_rules(relabel_rules(rules, p))`, run
`classify_rules_ties`, and read `phi_default`. Compared with the helper's number for (p, flip=True). The no-flip half (n! renamings
per network) was already checked 2,190 of 2,190 in flag_beyond_family and is not re-run. Threshold 1e-9; pinned PyPhi b78d0e342.

Networks: exactly the 245 non-relay networks of flag_beyond_family (same seeds): the 5 built-in 3-node forms (30 checks), 200 random
3-node (seed 3101; 1,200 checks) and 40 random 4-node (seed 3102; 960 checks). 2,190 direct checks in all.

Disclosure of peeks: I know from flag_beyond_family that, with node renamings only, 9 of the 200 random 3-node networks and 1 of
the 40 random 4-node networks are flagged sensitive and 0 of the forms; that no network of the 245 has effect-side ties; that the
flip-pair result for five-party count profiles is explained by reversed tie order. I have run no flip helper on any of these networks.
Unit tests (synthetic tables, a PyPhi check on one built-in form, the CLI line) were written with the code and are part of the pushed files.

H1. Forms: helper verdict equals direct verdict in 30 of 30 checks and helper Φ equals direct `phi_default` within 1e-6 in 30 of 30.
H2. Random 3-node: verdict equal in 1,200 of 1,200, Φ equal within 1e-6 in 1,200 of 1,200.
H3. Random 4-node: verdict equal in 960 of 960, Φ equal within 1e-6 in 960 of 960.
H4. Every network flagged sensitive with node renamings only (10 of 245) is also sensitive when flips are included (10 of 10; this is
    logically forced if the helper is right, since the no-flip renamings are a subset).
H5. The number of networks sensitive ONLY when flips are included is between 1 and 12 inclusive (of 235 others).
H6. The helper (flips included) applies to all 245 networks (no effect-side ties).
H7. Wall-clock with 4 workers on this shared machine: tie tables under 5 minutes, direct phase under 30 minutes.

Scoring rule: a prediction either holds or is reported refuted; ranges inclusive; anything else is post hoc. A failed H1-H3 is
reported as a failed control and the study stops there.
