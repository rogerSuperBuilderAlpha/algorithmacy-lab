# PyPhi 2.0 controls

I re-ran the lab's published PyPhi 2.0 controls on `wmayner/pyphi` `main` at `799c4e67a3a2b468611e5aa2d47e1ed5b6fb694f` (version `2.0.0rc5.dev78`, Python 3.13). Under `pyphi.iit4_2023` the binary conjunctive triad at (1, 1, 1) is φ_s = 2.000000 with structure Φ = 12.000000, and the ternary conjunctive triad at (2, 2, 2) is φ_s = 3.169925 with structure Φ = 16.906267. Every printed figure matches the table previously recorded at `134a8f31` (tag `v2.0.0rc4`). The legacy pin `b78d0e342` remains the reference build.

## Choice

The study corpus and the multivalued overlay call `pyphi.Network`, `Subsystem`, and `new_big_phi`, and the overlay subclasses `Network` and reads modules PyPhi 2.0 removed (`pyphi.tpm`, parts of `conf`, `metrics`). PyPhi 2.0 also requires Python ≥ 3.13, while the benchmark installs on 3.10–3.12. Switching `requirements.txt` onto `main` would break that suite. I kept the legacy pin and added a second path.

What runs on 2.0:

- `python -m org_frontier.pyphi2.controls` builds `Substrate`s and calls `analyze` under `iit4_2023` and `iit4_2026`.
- `python -m org_frontier.pyphi2.run_instrument` installs a shim, then runs the classifier validation. The shim's `sia().phi` is system φ under `formalism="IIT_4_0_2023"`. On this commit the validation passed: the decoupled control is dyadic, the OR/AND/XOR control is triadic at Φ_MIP max 0.8301, and the conjunctive mediator is triadic at 2.0000. Those are the same verdicts and the same two magnitudes as `org_frontier/classifier/FINDINGS.md`.

What still needs the legacy pin:

- `third_party/pyphi_iit4_mv` (`smoke_m1.py`, `smoke_m2.py`) and every study that reads cause or effect repertoires, partition tables, tie enumeration beyond `sia.ties`, or `pyphi.conf` knobs.
- `pyphi.tpm.simulate`. The shim raises `NotImplementedError` for that call.
- The default `ci/reproduce.py` job, which imports `pyphi.Network` on the `b78d0e342` pin.

## Old table versus this re-run

No figure changed at six decimals. Binary conjunctive triad, `iit4_2023`, p = 0, 0.01, 0.05, 0.10, 0.20, 0.30, 0.40: φ_s = 2.000000, 1.898808, 1.533412, 1.155438, 0.610634, 0.276923, 0.089648. Structure Φ at p = 0 is 12.000000 (4 distinctions, Σφ_d = 5.0; 8 relations, Σφ_r = 7.0), at p = 0.01 is 11.559196, and at p = 0.05 is 9.937348. `iit4_2026` at those rates: φ_s = 0, 0.043216, 0.215495, 0.432740, 0.610634 (ii(s) = 0.894818), 0.276923, 0.089648. Three-voter majority at (1, 1, 1): φ_s = 0 and `len(sia.ties) == 4` under both presets. Voter A's cause-purview ties are the three pairs (0, 1), (0, 2), and (1, 2), each at 0.5. Ternary conjunctive triad, `iit4_2023`, ε = 0: (2, 2, 2) is φ_s = 3.169925 and structure Φ = 16.906267; (1, 1, 1) is φ_s = 0.194988 (φ_c = 0.194988, φ_e = 0.584963, 3 ties, structure Φ = 7.258146) and each of {W, S} and {S, C} is φ_s = 0.508798. `iit4_2026` at (2, 2, 2): φ_s = 0 at ε = 0, 0.043499 at ε = 0.01 (φ_c = 2.991744, φ_e = 3.020328), 0.222002 at ε = 0.05 (φ_c = 2.387629, φ_e = 2.481492). At (1, 1, 1): φ_s = 0, 0.043499, and φ_s = φ_c = 0.179018.

Binary noise is an independent output bit-flip. Ternary noise keeps the intended state with probability 1−ε and puts probability ε/2 on each other state. These are the noise models that reproduce the recorded table.

## Reproduce

```bash
python -m org_frontier.pyphi2.controls
```

On the legacy pin the script prints the recorded lines and `recomputed: no`. On PyPhi 2.0 it recomputes them and prints `recomputed: yes`.
