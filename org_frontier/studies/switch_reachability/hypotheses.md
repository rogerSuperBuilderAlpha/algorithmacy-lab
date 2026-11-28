# Switch reachability: is the R1 gain just a different set of reachable states? (fourth candidate)

Fixed before this study's computation.

## Gap

`gate_census_r1` found that moving the switch's driver from the platform (G' = P) to the reader R1
(G' = R1) leaves the same 28 of 48 forms with non-zero whole Φ but changes 16 values: 4 single-odd AND/OR
forms rise from 0.415037 to 0.830075 and 12 XOR-platform forms rise from 0.5 to 2.0. Three explanations
were pre-registered and failed (`switch_delay`: extra delay; `switch_loop_member`: loop membership;
`echo_switch`: copying an echo the platform reads, in a three-reader platform).

## Fourth candidate (label: CANDIDATE, pre-registered here, not yet tested anywhere)

Whole Φ in this lab is the largest full-group φ over *reachable* states. A different driver changes the
transition table and therefore which states are reachable (8–16 states with G' = P, 12–32 with G' = R1,
per `gate_census_r1`). Candidate: the "gain" is only a change in which states are allowed. If so, the
G' = P network, evaluated at all 32 states (reachable or not), reaches the same maximum full-group φ as the
G' = R1 network does on its reachable states.

## Model

Exactly the 48 forms of `gate_census` / `gate_census_r1`: five nodes P, R1, R2, C1, G; platform AND, OR or
XOR of R1, R2; R1' = P; R2' = C1; C1' = f(P, G) for all 16 truth tables f (bit 2·P + G); switch G' = P
("from_P") or G' = R1 ("from_R1"). For each form and driver we compute the exact IIT 4.0 φ of the full
five-node group in all 32 states with PyPhi's reachability check switched off, and record:
reach_max = maximum over reachable states (must reproduce the published whole Φ values) and
all_max = maximum over all 32 states.

Control: reach_max reproduces the published whole Φ of `gate_census` and `gate_census_r1` on all 96
(form, driver) rows within 1e-6.

## Outcomes (threshold 1e-6)

Let D be the 16 forms whose whole Φ differs between drivers (the published `differences` list).

- H1 (primary): for at least 14 of the 16 forms in D, all_max(from_P) equals reach_max(from_R1). That
  would mean the gain is explained by reachability.
- H2: on all 48 forms, all_max(from_P) equals all_max(from_R1) (the two networks have the same ceiling
  over all states).
- H3: for every form in D, the state that gives all_max(from_P) is unreachable under the from_P table.

Predicted exact values if H1 holds: AND_g04 and AND_g11, OR_g02 and OR_g13: all_max(from_P) = 0.830075;
the 12 XOR forms in D: all_max(from_P) = 2.0.

Reading rule: H1 refuted means the gain is in the transition table itself (who the switch listens to
changes the group's causal structure), not just in which states are visited.
