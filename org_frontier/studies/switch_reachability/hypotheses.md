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
G' = R1 network's full-group φ at the states that both networks can reach is the same as the G' = P
network's, and the larger whole Φ comes only from states that only G' = R1 can reach.

## Amendment before any real run (disclosed)

The first draft of this file proposed evaluating the G' = P network at all 32 states, reachable or not.
The first run of `run.py --quick` failed immediately: PyPhi cannot build the cause side for a state with no
predecessor (`StateUnreachableError`; the state's backward TPM does not exist), even with
`VALIDATE_SUBSYSTEM_STATES` off. No φ value was computed or seen. φ at an unreachable state is undefined in
this instrument, so the original H1–H3 are withdrawn and replaced by the versions below, written before any
φ value from this study was computed.

## Model

Exactly the 48 forms of `gate_census` / `gate_census_r1`: five nodes P, R1, R2, C1, G; platform AND, OR or
XOR of R1, R2; R1' = P; R2' = C1; C1' = f(P, G) for all 16 truth tables f (bit 2·P + G); switch G' = P
("from_P") or G' = R1 ("from_R1"). For each form and driver we compute the exact IIT 4.0 φ of the full
five-node group in every reachable state (states with at least one predecessor), and record the state sets
S_P (reachable under from_P) and S_R (reachable under from_R1).

Control: the per-form maximum over reachable states reproduces the published whole Φ of `gate_census` and
`gate_census_r1` on all 96 (form, driver) rows within 1e-6.

## Outcomes (threshold 1e-6)

Let D be the 16 forms whose whole Φ differs between drivers (the published `differences` list).

- H1 (primary): for at least 14 of the 16 forms in D, the from_R1 maximum over the shared states
  S_P ∩ S_R equals the from_P whole Φ (0.415037 or 0.5). That would mean the gain comes only from states
  that from_P cannot reach.
- H2: on all 48 forms, the full-group φ is equal between drivers at every shared state.
- H3: for every form in D, every state at which from_R1 reaches its maximum lies outside S_P.
- H4: S_P is a subset of S_R in all 48 forms.

Predicted exact values if H1 holds: from_R1 shared-state maximum 0.415037 on AND_g04, AND_g11, OR_g02,
OR_g13; 0.5 on the 12 XOR forms in D. My expectation, stated for the record: H4 holds (G = R1 in every
from_P state, and from_R1 can also produce those states); H2 is the claim most likely to fail, because the
two transition tables differ.

Disclosure: the published `results.json` files of `gate_census` and `gate_census_r1` contain per-state
values; the author of these hypotheses had not opened them (only the published whole Φ values and the
`differences` list) when writing the predictions.

Reading rule: H1 refuted means the gain is in the transition table itself (who the switch listens to
changes the group's causal structure), not just in which states are visited.
