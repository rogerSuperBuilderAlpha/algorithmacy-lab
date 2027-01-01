# PyPhi 2.0 controls

I re-ran the lab's published PyPhi 2.0 controls on `wmayner/pyphi` `main` at `00b5adaf4f7520ea19333448cc9076f7f73bf366` (version `2.0.0rc5.dev1415+g00b5adaf4`, Python 3.13). Under `pyphi.iit4_2023` the binary conjunctive triad at (1, 1, 1) is φ_s = 2.000000 with structure Φ = 12.000000, and the ternary conjunctive triad at (2, 2, 2) is φ_s = 3.169925 with structure Φ = 16.906267. Every printed figure matches the tables recorded at `4abcfc99` (`2.0.0rc5.dev1400`), at `bffcf18e` (`2.0.0rc5.dev338`), at `0b1f8d5f` (`2.0.0rc5.dev335`), at `a52dde98` (`2.0.0rc5.dev334`), at `f796ecdd` (`2.0.0rc5.dev333`), at `ce6ca31e` (`2.0.0rc5.dev332`), at `edbc1750` (`2.0.0rc5.dev311`), at `07793e66` (`2.0.0rc5.dev246`), at `929093f0` (`2.0.0rc5.dev206`), at `bfaef1f1` (`2.0.0rc5.dev191`), at `e2085e6e` (`2.0.0rc5.dev170`), at `799c4e67` (`2.0.0rc5.dev78`), and at `134a8f31` (tag `v2.0.0rc4`). New studies use this commit. Archived reproduction stays on `b78d0e342`.

## Choice

`requirements-pyphi2.txt` is the install for new studies. `requirements.txt` stays on `feature/iit-4.0` at `b78d0e342`, and the default `ci/reproduce.py` job stays on that pin. I tried to move the corpus onto `e2085e6e` under `iit4_2023`. The published controls and the classifier gate match. The archived numbers do not, because PyPhi 2.0 clamps a negative system φ to 0 on `phi` and because the modules those studies import are gone.

What runs on 2.0:

- `python -m org_frontier.pyphi2.controls` builds `Substrate`s and calls `analyze` under `iit4_2023` and `iit4_2026`. On this commit it prints `recomputed: yes`.
- `python -m org_frontier.pyphi2.run_instrument` installs a shim, then runs the classifier validation. The shim's `sia().phi` is system φ under `formalism="IIT_4_0_2023"`. The decoupled control is dyadic, the OR/AND/XOR control is triadic at Φ_MIP max 0.8301, and the conjunctive mediator is triadic at 2.0000. Those are the same verdicts and the same two magnitudes as `org_frontier/classifier/FINDINGS.md`.
- The GitHub Actions workflow `.github/workflows/pyphi2.yml` installs this pin on Python 3.13 and runs both commands.

## Parity with `b78d0e342`

The control table did not move between `799c4e67` and `e2085e6e` at six decimals. The 92 commits in that range include cause-likelihood, rare-probability, and tie fixes. Those fixes did not change the lines below.

The control table also did not move between `e2085e6e` (`2.0.0rc5.dev170`) and `bfaef1f1` (`2.0.0rc5.dev191`). The 21 commits in that range add the Campaign API and the `pyphi-campaign` CLI, preserve unreachable-state errors under pickle and deepcopy (pull request #152, closing issue #151), preserve `NotAComplex`, `BoundViolationError`, and `_Underflow` under pickle, and skip pyright on pre-commit.ci. Those changes did not move the lines below.

The control table also did not move between `bfaef1f1` (`2.0.0rc5.dev191`) and `929093f0` (`2.0.0rc5.dev206`). The 15 commits in that range include a Sterbenz-exact `log1p` fix for near-unity `log2` ratios, a certified single-sender effect-perturbation bound, and workflow, cache, and visualization changes. Those changes did not move the lines below.

The control table also did not move between `929093f0` (`2.0.0rc5.dev206`) and `07793e66` (`2.0.0rc5.dev246+g07793e66`). The 40 commits in that range include the Node-to-Unit rename (`Unit`, `UnitState`, `macro_units`), v1 to v3 serializer compatibility, MCP 2.0 tools, and folding 162 changelog fragments into `2.0.0 CHANGELOG.md`. `Substrate` now takes `unit_labels` in place of `node_labels`, and `pyphi.convert.state_by_node2state_by_state` is now `state_by_unit2state_by_state`. The controls pass `unit_labels`. The classifier shim still accepts `node_labels`, passes it to `Substrate` as `unit_labels`, and restores the legacy convert name. Those changes did not move the lines below.

The control table also did not move between `07793e66` (`2.0.0rc5.dev246+g07793e66`) and `edbc1750` (`2.0.0rc5.dev311+gedbc1750`). The 65 commits in that range include exact purview-extension bounds that keep ties and runner-up margins, binary mask MIP search, a distinction between zero and positive IIT 4.0 partition losses, and 2.0.0 release-note preparation. `Substrate` still takes `unit_labels`, and `pyphi.convert.state_by_unit2state_by_state` is still the converter name. Those changes did not move the lines below.

The control table also did not move between `edbc1750` (`2.0.0rc5.dev311+gedbc1750`) and `ce6ca31e` (`2.0.0rc5.dev332+gce6ca31e`). The 21 commits in that range include grain-search reporting of omitted candidates, diagnostic state choice from the system's own dynamics, relation-sum and Composition-tie preservation of small terms, and CI coverage and interpreter changes from pull requests #167 through #174. `Substrate` still takes `unit_labels`, and `pyphi.convert.state_by_unit2state_by_state` is still the converter name. Those changes did not move the lines below.

The control table also did not move between `ce6ca31e` (`2.0.0rc5.dev332+gce6ca31e`) and `f796ecdd` (`2.0.0rc5.dev333+gf796ecdd`). The one commit in that range is pull request #175, which preserves cause ties and final-cut margins in Lagrangian MIP search. `Substrate` still takes `unit_labels`, and `pyphi.convert.state_by_unit2state_by_state` is still the converter name. That change did not move the lines below.

The control table also did not move between `f796ecdd` (`2.0.0rc5.dev333+gf796ecdd`) and `a52dde98` (`2.0.0rc5.dev334+ga52dde98`). The one commit in that range is pull request #176, which refreshes locked tooling and optional dependencies for 2.0. `Substrate` still takes `unit_labels`, and `pyphi.convert.state_by_unit2state_by_state` is still the converter name. That change did not move the lines below.

The control table also did not move between `a52dde98` (`2.0.0rc5.dev334+ga52dde98`) and `0b1f8d5f` (`2.0.0rc5.dev335+g0b1f8d5f`). The one commit in that range is pull request #177, which adds mutation testing across PyPhi and fixes numerical comparison masks. `Substrate` still takes `unit_labels`, and `pyphi.convert.state_by_unit2state_by_state` is still the converter name. That change did not move the lines below.

The control table also did not move between `0b1f8d5f` (`2.0.0rc5.dev335+g0b1f8d5f`) and `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`). The three commits in that range are pull request #178, which expands scientific mutation checks and tracks survey regressions, pull request #179, which verifies preview installs, package provenance and release approvals, and pull request #181, which consolidates contributor guidance and retires the 2.0 roadmap. `Substrate` still takes `unit_labels`, and `pyphi.convert.state_by_unit2state_by_state` is still the converter name. Those changes did not move the lines below.

The control table also did not move between `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`) and `4abcfc99e` (`2.0.0rc5.dev1400+g4abcfc99e`). On December 31, 2026, at 1:52 PM ET, Will Mayner merged [PyPhi #185](https://github.com/wmayner/pyphi/pull/185), [#186](https://github.com/wmayner/pyphi/pull/186), and [#187](https://github.com/wmayner/pyphi/pull/187) into upstream `main`, at `4abcfc99e42f031baabc8cd5a02ba70f744b9402` (`2.0.0rc5.dev1400+g4abcfc99e`). Roger Hunt's upstream changes [#190](https://github.com/wmayner/pyphi/pull/190), [#191](https://github.com/wmayner/pyphi/pull/191), [#192](https://github.com/wmayner/pyphi/pull/192), and [#193](https://github.com/wmayner/pyphi/pull/193) landed on `main` through #187. The same merge includes his input-validation fixes, prepared for #187 to replace [#189](https://github.com/wmayner/pyphi/pull/189), with the additional macro-level validation and further checks added by Will Mayner. `pyphi.analyze(substrate, state)` takes a `Substrate` and the current state of every unit. Configuration is flat: use `pyphi.config.iit_version`, `pyphi.config.progress_bars`, and `pyphi.config.parallel`. The presets `pyphi.iit4_2023` and `pyphi.iit4_2026` still work with `pyphi.config.override`. See the [migration notes](../../../docs/pyphi2-campaign/LAB-MIGRATION-PR187.md).

After this merge, upstream `main` advanced to `00b5adaf4f7520ea19333448cc9076f7f73bf366` (`2.0.0rc5.dev1415+g00b5adaf4`), which is the current pin for new studies. The controls on this commit match the earlier values. See the [current migration notes](../../../docs/pyphi2-campaign/LAB-MIGRATION-PR187.md#current-pin-upstream-main-00b5adaf4-december-31-2026).

These calls fail on `e2085e6e` before a study can recompute an archived number. On `bfaef1f1`, on `929093f0`, on `07793e66`, on `edbc1750`, on `ce6ca31e`, on `f796ecdd`, on `a52dde98`, on `0b1f8d5f`, on `bffcf18e`, on `4abcfc99`, and again on `00b5adaf` the imports of `pyphi.tpm`, `pyphi.network`, `pyphi.new_big_phi`, `pyphi.metrics`, and `pyphi.models.cuts` still raise `ModuleNotFoundError`:

| Call the corpus makes | Result on `e2085e6e` |
|---|---|
| `import pyphi.tpm` / `ExplicitTPM` | `ModuleNotFoundError: No module named 'pyphi.tpm'` |
| `from pyphi.network import Network` | `ModuleNotFoundError: No module named 'pyphi.network'` |
| `from pyphi.new_big_phi import SystemIrreducibilityAnalysis, NullPhiStructure` | `ModuleNotFoundError: No module named 'pyphi.new_big_phi'` |
| `from pyphi.metrics import hamming_emd` | `ModuleNotFoundError: No module named 'pyphi.metrics'` |
| `from pyphi.models.cuts import GeneralSetPartition` | `ModuleNotFoundError: No module named 'pyphi.models.cuts'` |
| `from pyphi.parallel import MapReduce` | `ImportError: cannot import name 'MapReduce'` |
| `pyphi.config.SYSTEM_PARTITION_TYPE`, `REPERTOIRE_DISTANCE`, `IIT_VERSION` | attribute absent (`PROGRESS_BARS` and `PARALLEL` remain as deprecated aliases of `progress_bars` and `parallel`) |
| `import pyphi_iit4_mv` | `ModuleNotFoundError: No module named 'pyphi.network'` |
| `python -m org_frontier.classifier.validate` without the shim | `ImportError: cannot import name 'new_big_phi'` |
| `new_big_phi.system_intrinsic_information` | `AttributeError` on the shim |
| `pyphi.tpm.simulate` | `NotImplementedError` on the shim |

One archived number that does import through the shim still changes. `org_frontier/studies/negative_phi_formula` records the all-off state of a 2-of-4 hub at η = 0.47 as Φ = −0.064486657, with cause-side φ = 0.014301357. On `e2085e6e` under `iit4_2023`, `sia().phi` is 0.0 and `effect.phi` is 0.0. `cause.phi` is 0.014301357 and `signed_phi` is −0.064486657. The study reads `sia.phi`, so the registered line would move from −0.064486657 to 0.

## Old table versus this re-run

No figure in the published control table changed at six decimals. Binary conjunctive triad, `iit4_2023`, p = 0, 0.01, 0.05, 0.10, 0.20, 0.30, 0.40: φ_s = 2.000000, 1.898808, 1.533412, 1.155438, 0.610634, 0.276923, 0.089648. Structure Φ at p = 0 is 12.000000 (4 distinctions, Σφ_d = 5.0; 8 relations, Σφ_r = 7.0), at p = 0.01 is 11.559196, and at p = 0.05 is 9.937348. `iit4_2026` at those rates: φ_s = 0, 0.043216, 0.215495, 0.432740, 0.610634 (ii(s) = 0.894818), 0.276923, 0.089648. Three-voter majority at (1, 1, 1): φ_s = 0 and `len(sia.ties) == 4` under both presets. Voter A's cause-purview ties are the three pairs (0, 1), (0, 2), and (1, 2), each at 0.5. Ternary conjunctive triad, `iit4_2023`, ε = 0: (2, 2, 2) is φ_s = 3.169925 and structure Φ = 16.906267; (1, 1, 1) is φ_s = 0.194988 (φ_c = 0.194988, φ_e = 0.584963, 3 ties, structure Φ = 7.258146) and each of {W, S} and {S, C} is φ_s = 0.508798. `iit4_2026` at (2, 2, 2): φ_s = 0 at ε = 0, 0.043499 at ε = 0.01 (φ_c = 2.991744, φ_e = 3.020328), 0.222002 at ε = 0.05 (φ_c = 2.387629, φ_e = 2.481492). At (1, 1, 1): φ_s = 0, 0.043499, and φ_s = φ_c = 0.179018.

Binary noise is an independent output bit-flip. Ternary noise keeps the intended state with probability 1−ε and puts probability ε/2 on each other state. These are the noise models that reproduce the recorded table.

## Reproduce

```bash
python -m org_frontier.pyphi2.controls
python -m org_frontier.pyphi2.run_instrument
```

On the legacy pin the control script prints the recorded lines and `recomputed: no`. On PyPhi 2.0 at `00b5adaf` it recomputes them and prints `recomputed: yes`. A different 2.0 commit exits non-zero before the comparison.
