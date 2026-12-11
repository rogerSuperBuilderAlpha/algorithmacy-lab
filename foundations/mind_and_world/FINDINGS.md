# A machine-checked model of Mind and World

A finite McDowellian framework compiles in Lean 4 with no stubs. Under bare nature, minimal empiricism is impossible, and passive actualization of conceptual capacities restores external rational constraint.

This is a formal model of the framework in John McDowell's *Mind and World* (Harvard University Press, 1996 paperback). It is evidence about that model. It is not a measurement of a firm, and it does not claim that the historical text has only this reading.

## What was proved

- **Orders.** Conceptual episodes stand in the space of reasons. The others stand in the realm of law. The two orders partition episodes (`orders_partition`). A capacity exercised in judgment is the same capacity actualized in receptivity (`one_capacity_two_modes`).
- **Oscillation.** Under bare nature an external pair is coherentist or Given (`oscillation_dichotomy`). With Sellars's constraint the Given horn closes, external experience does not justify (`only_coherentist_horn`, `given_only_exculpates`), and minimal empiricism fails (`intolerable_oscillation`, `frictionless_spinning`).
- **Dissolution.** Passive conceptual receptivity satisfies minimal empiricism, contradicts the Myth, contradicts coherentism, and is not bare nature (`mcdowell_dissolution`, `dissolution_not_bare`).
- **Unboundedness.** Thinkable content and factual content are one type (`no_outer_boundary`). Obtaining is not an act (`not_idealism`). An act can miss the world and can meet it (`vulnerability`, `world_can_confirm`).
- **Fineness of grain.** Any standing vocabulary of size `k` misses a shade among `k + 1` (`repertoire_misses_a_shade`). Evans's percept cannot justify (`evans_cannot_justify`). The demonstrative "that shade" can, while the sample is present (`demonstrative_resolution`), and it lapses when the sample is gone (`demonstrative_lapses`).
- **Second nature.** Bald naturalism loses sui generis normativity. Rampant platonism loses human access. Second nature keeps both and is the only stance that does (`trilemma_resolution`, `second_nature_preserves`).
- **Action and the self.** Perception is passive actualization and movement is active actualization. Interpretation regresses; practice-mastery does not, and it stays in the space of reasons (`mastery_dissolves`). The formal "I think" is not an inner object (`formal_i_is_not_substance`).
- **Animals.** A mere animal is sentient without world-openness. A Cartesian machine is not sentient. Human sensibility in the model is conceptual rather than a non-conceptual stratum plus an overlay (`animals_theorem`).
- **Davidson in context.** Quine keeps scheme-content dualism. Davidson rejects it and keeps causal-only impact. McDowell rejects it and restores rational constraint, and he is the only one of the three who does both (`only_mcdowell`).

## The finite model

Two scenes, `look` and `glance`. Two judgments, color and shape. In that model:

| check | result |
|---|---|
| position of the McDowellian look on the color judgment | `conceptualOpenness` |
| position of the coherentist look on the color judgment | `coherentist` |
| position of the Given look on the color judgment | `given` |
| bald `suiGeneris`, rampant `humanAccess`, second-nature `disenchanted` | `false`, `false`, `false` |
| demonstrative repertoire, present and absent | `true`, `false` |
| depth of practice, and of one interpretation of it | `0`, `1` |
| mere animal sentient, world-open; Cartesian machine sentient | `true`, `false`; `false` |

`Model.model_nonvacuous` packages the instance: the McDowellian framework satisfies Sellars and minimal empiricism and is not bare nature; the coherentist framework is the oscillation's antecedent; the Given framework buys empiricism by dropping Sellars; and the three failed stances and the Cartesian machine are inhabited. The rows above are `#guard` checks in `MindAndWorld/Model.lean`. `lake build` fails if any of them fails.

## Reproduce

From `foundations/mind_and_world`, with Lean 4.36.0 (the `lean-toolchain` file):

```bash
lake build
python foundations/mind_and_world/check_surface.py
```

`lake build` is the check of the theorems and the guards. The Python script only rejects a return to `sorry`, `admit`, or `axiom` declarations. Kernel axioms used by the theorems are `propext` and `Quot.sound`. `MindAndWorld/AxiomAudit.lean` prints them during the build.

The module map and the lecture cross-reference are in `README.md`.
