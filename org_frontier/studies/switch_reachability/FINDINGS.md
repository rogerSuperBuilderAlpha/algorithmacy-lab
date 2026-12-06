# Findings: switch reachability

Hypotheses fixed in [hypotheses.md](hypotheses.md) before computing (the first draft was amended before any
φ value was computed; see the amendment there). All numbers from `run.py --write` (results/results.json),
PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: per-form maxima over reachable states
reproduce all 96 published whole Φ values of `gate_census` and `gate_census_r1`.

## Why the original design changed

φ at a state with no predecessor is undefined in this instrument: PyPhi raises `StateUnreachableError` even
with `VALIDATE_SUBSYSTEM_STATES` off. So the G' = P network cannot be evaluated at the states only G' = R1
reaches, and the question became: do the two networks differ on the states they share?

## D, the 16 forms whose whole Φ differs (from_P → from_R1)

| forms | from_P whole Φ | from_R1 whole Φ | from_R1 max on shared states | from_P max on shared states |
|---|---:|---:|---:|---:|
| AND_g04, AND_g11, OR_g02, OR_g13 | 0.415037 | 0.830075 | 0.830075 | 0.415037 |
| XOR_g01, g05, g06, g07, g08, g09, g10, g14 | 0.5 | 2.0 | 2.0 | 0.5 |
| XOR_g02, g04, g11, g13 | 0.5 | 2.0 | 0.415037 | 0.5 |

State counts: for the AND and OR forms in D, 12 states under from_P, 18 under from_R1, 10 shared. For the
XOR forms in D, 12 → 24 (shared 12) or 16 → 32 (shared 16): from_P's states are a subset of from_R1's.

## Hypotheses

- H1 (≥ 14 of 16 forms in D: from_R1 shared-state max equals the from_P whole Φ): **REFUTED**, 0 of 16. In 12
  of 16 the shared-state max already equals the full from_R1 whole Φ; in the other 4 it is 0.415037, which
  is not the from_P value 0.5 either.
- H2 (full-group φ equal between drivers at every shared state, all 48 forms): **REFUTED**. 160 of 480 shared
  (form, state) pairs differ; 28 of 48 forms have at least one differing state, including 12 forms outside D
  whose whole Φ does not change.
- H3 (every from_R1 argmax state is outside from_P's reachable set, forms in D): **REFUTED**, holds in 4 of
  16 (XOR_g02, g04, g11, g13), fails in 12.
- H4 (from_P's state set inside from_R1's, all 48 forms): **REFUTED**, holds in 16 of 48 (all XOR forms), fails in
  the 32 AND and OR forms, where from_P reaches 2 or 4 states that from_R1 cannot.

The author's stated expectation, written before the run, was that H4 would hold and H2 would fail. H4 also
failed.

## Reading

The fourth candidate fails, with the cleanest evidence in the 8 XOR forms where from_P's whole state set
sits inside from_R1's, the two drivers share every from_P state, and φ at those same states is 0.5 under
from_P and 2.0 under from_R1. So who drives the switch changes the causal structure, not just the visited
states. Four candidates have now been pre-registered and refuted for the R1 gain (delay, loop membership,
echo the platform reads, reachable states); the effect is still unexplained.

## Post hoc (not pre-registered)

- In the 4 XOR forms where the shared-state max is 0.415037, that is lower than the 0.5 from_P reaches on its
  own states, so on shared states from_R1 is sometimes lower. The 2.0 there is at states only from_R1 can
  reach, which is the only place H3 held.
- The AND and OR forms lose 2 or 4 states when the switch moves from P to R1 (their reachable set shifts, not
  just grows).

## Limits

Binary, deterministic, synchronous; five nodes; drivers P and R1 only; full-group φ only (no subset φ). Ties at
1e-9.

## Reproduce

```sh
python org_frontier/studies/switch_reachability/run.py --quick
python org_frontier/studies/switch_reachability/run.py --write   # ~12 min; rewrites results/results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
