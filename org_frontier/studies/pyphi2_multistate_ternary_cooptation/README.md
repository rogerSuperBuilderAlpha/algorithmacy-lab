# Multistate Ternary Cooptation (q = 3)

**Target:** PyPhi PR #187 `404a74b81` (`2.0.0rc5.dev1374+g404a74b81`), `IIT_4_0_2026`, `mip_search = "EXACT"`.

## Question

Do the Cooptation Four-Mode Decomposition (Threat, Blackmail, Inspiration, Reason) and the separation between Mobius deliberative reason and coercive modes carry over from binary units to ternary units `{0, 1, 2}` = (Oppose, Abstain, Support)?

PR #187 has no `pyphi.Network` or `pyphi.tpm` module. Non-binary units are native through `pyphi.Substrate.from_factors(..., alphabet=3)`.

## Modes

Noise `eps = 0.05` is taken off the target state and split `0.025` to each of the two other states. The controller is `u_0`.

1. `threat`: one-way dictation. The controller copies itself and every subordinate copies the controller.
2. `blackmail`: asymmetric sanction. The controller copies itself. A subordinate keeps the controller's state when it agrees and is driven to Oppose (0) when it diverges.
3. `inspiration`: symmetric plurality. Each unit adopts the mode of {self, left, right}; a tie keeps its own state.
4. `reason`: reciprocal GF(3) modular sum on the 3-parent Mobius heterarchy `{u, (u + 1) % n, (u + n // 2) % n}` (all three units at `n = 3`).

States: `consensus` `(2,) * n`, `abstention_dissent` `(1, 2, ..., 2)`, `polarized_dissent` `(0, 2, ..., 2)`. Diagnostic state: `oppose_consensus` `(0,) * n`.

## Results (phi_s)

| n | mode | consensus | abstention_dissent | polarized_dissent | oppose_consensus (diagnostic) | states with phi_s > 0 |
|---|---|---:|---:|---:|---:|---:|
| 3 | threat | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/27 |
| 3 | blackmail | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/27 |
| 3 | inspiration | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 6/27 (max 0.02383295) |
| 3 | reason | 0.17609468 | 0.00000000 | 0.00000000 | 0.17609468 | 3/27 (max 0.17609468) |
| 4 | threat | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/81 |
| 4 | blackmail | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/81 |
| 4 | inspiration | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 6/81 (max 0.04372538) |
| 4 | reason | 0.00000000 | 0.00000000 | 0.29600233 | 0.29600233 | 27/81 (max 0.29600233) |
| 5 | threat | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/243 |
| 5 | blackmail | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/243 |
| 5 | inspiration | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0/243 |
| 5 | reason | 0.00000000 | 0.00000000 | 0.00000000 | 0.37000291 | 61/243 (max 0.37000291) |

## Findings

- Coercive collapse generalizes. `threat` and `blackmail` give `phi_s = 0` in every one of the 27 + 81 + 243 ternary states, and both are reported as not strongly connected. Under `threat` the maximal complex is the controller `[0]` in every tested state.
- Reason stays the strongest mode at every size: its maximum `phi_s` is 0.17609468, 0.29600233 and 0.37000291 at `n = 3, 4, 5`, against 0.02383295, 0.04372538 and 0.00000000 for inspiration.
- The unanimous Support state does not carry the binary result. A window of three GF(3) parents sums to a multiple of 3, so a constant state `c` is reachable only when `c = 0`. At `n = 4` and `n = 5`, `(2,) * n` lies outside the image of the reason map and gives `phi_s = 0`, while the unanimous Oppose state `(0,) * n` gives the maximum.
- At `n = 5`, `abstention_dissent` `(1, 2, 2, 2, 2)` is in the image of the reason map and has pre-specificity `phi_s = 0.370003`, but the returned `phi_s` is 0 because its tied specified states give different phi-structures. This is the documented tie rule, not an integration failure of the map.
- Inspiration is weak in ternary. It is positive only on heterogeneous states (6 states at `n = 3` and at `n = 4`) and on no state at `n = 5`.
- `pyphi.macro.complexes` is documented as binary-only and rejects ternary histories with `ValueError: each history entry must be a binary universe state`, so no macro results are reported.

## Reproduction

```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_multistate_ternary_cooptation/study.py
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_multistate_ternary_cooptation
```
