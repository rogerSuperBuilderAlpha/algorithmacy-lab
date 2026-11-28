# Tie-aware classification

PyPhi breaks ties between equally maximal cause/effect states arbitrarily ("for now"). For forms with several
interchangeable parties that choice can decide the verdict (`org_frontier/studies/five_party_ties`); for
three-node forms and the lab's random four- and five-node panels it almost never does
(`org_frontier/studies/tie_audit`, `org_frontier/studies/tie_aware_panels`).

`classify_rules_ties(rules)` / `classify_ties(tpm, cm)` return a `TieVerdict`:

| field | meaning |
|---|---|
| `phi_default` | the ordinary classifier's number (PyPhi's tie-break) |
| `phi_every` | max over reachable states of the **min** over tie choices |
| `phi_some` | max over reachable states of the **max** over tie choices |
| `binds_some`, `binds_every`, `tie_dependent` | `phi_some > 1e-9`, `phi_every > 1e-9`, and the two differ |

```bash
python -m org_frontier.tie_aware.cli --form ats_triad_mediator
```

```python
from org_frontier.tie_aware import classify_rules_ties
v = classify_rules_ties([lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]])
```

Report ranges (some / every), not one number, for new forms with interchangeable parties. This package sits
beside `org_frontier/classifier/` rather than inside it because a change under `classifier/` triggers the
full CI reproduce set; it can be folded in later with one full run.
