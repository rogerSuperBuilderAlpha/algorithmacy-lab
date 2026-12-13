# weighted_cut_predicate_v2 — backlog

- **Six parties.** w_max = 4 adds only 24 new five-party games, and P_v1 and P_v2 flag the same 5 of
  them, so this set cannot separate the two predicates. Six-party weighted rules (7-node networks)
  should contain rules where they disagree; pick those first.
- **Leading-order ties.** P_v2 says nothing when a single voter and a group tie at low noise (3 cases in
  #1445, 4 here). A second-order term would settle them without PyPhi.
- **Other states.** Everything here is the all-off state. The closed form should have an analogue for
  any state (replace "stays off" with "stays in its current value"); test it on all-on, where duality
  q ↔ W+1−q predicts the answer.
- **Other partition schemes.** The failure comes from PyPhi ranking cuts by loss per severed link and
  reporting the raw loss. Rerun a few failing rules under a scheme without that normalization to
  confirm the law then holds.

