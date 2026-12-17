# Mind and World, in Lean 4

This directory is a machine-checked model of the framework of John McDowell's *Mind and World* (Harvard University Press, 1996 paperback: Preface, Introduction, Lectures I–VI, and Afterword Parts I–IV). Experiences, judgments, conceptual capacities, the space of reasons, the realm of law, and the stances that relate them are Lean definitions. The claims about them are theorems. The project has no `sorry`, no `admit`, and no `axiom` declarations.

The development does not transcribe the book. It builds the notions the lectures group together, and it proves the structural claims those groups make: the oscillation under bare nature, the dissolution by passive actualization of conceptual capacities, the identity of thinkable and factual content, the demonstrative answer to fineness of grain, the naturalism trilemma, the parallel of perception and action, the animal's environment against the rational animal's world, and the three-way contrast of Quine, Davidson, and McDowell.

`lake build` from this directory is the check. The toolchain is Lean 4.36.0.

The Preface (pp. vii–x) records the occasion of the 1991 John Locke Lectures. It is not a separate theory module.

## Layout

| module | what it defines |
|---|---|
| `MindAndWorld/Core.lean` | Episodes, orders, modes, justification, exculpation, minimal empiricism, bare nature |
| `MindAndWorld/Oscillation.lean` | Coherentism, the Myth of the Given, the oscillation, the dissolution |
| `MindAndWorld/Unboundedness.lean` | Layouts, disclosure, the act/content distinction, scrutiny |
| `MindAndWorld/NonConceptual.lean` | Evans's gap, demonstrative concepts, the lapse in Afterword Part II |
| `MindAndWorld/SecondNature.lean` | Bald naturalism, rampant platonism, second nature, Bildung |
| `MindAndWorld/ActionAndSelf.lean` | Agency, rule-following, the formal "I think", Afterword Part III |
| `MindAndWorld/Animals.lean` | Environment and world, mechanism, factoring, Afterword Part IV |
| `MindAndWorld/Afterword.lean` | Quine, Davidson, and McDowell (Afterword Part I) |
| `MindAndWorld/Model.lean` | A two-scene model, the countermodels, and `#guard` checks |
| `MindAndWorld/AxiomAudit.lean` | `#print axioms` on the theorems named below |

`MindAndWorld.lean` imports the modules.

## Architecture

An episode is conceptual or it is not, and its mode is active or passive. `orderOf` sends a conceptual episode to the space of reasons and any other episode to the realm of law. Those two orders partition the episodes. A capacity is one item that can be exercised in either mode. A perceptual experience is passive. An empirical judgment is an active conceptual exercise with objective purport.

A framework assigns episodes to experiences and to judgments, and it records two relations: `justifies` and `impacts`. Rational constraint is justification. Mere exculpation is an impact that does not justify. Sellars's constraint is that a justification places its ground in the space of reasons. Minimal empiricism, from the Introduction, says that every world-directed judgment is justified by some external experience. Bare nature says that every external experience lies in the realm of law.

`position` classifies a pair. External justification from a non-conceptual experience is the Given. Absence of justification is the coherentist horn. Justification from a conceptual experience is openness. Under bare nature the third classification is impossible (`bare_nature_excludes_openness`). With Sellars added, external experience does not justify at all (`only_coherentist_horn`), so minimal empiricism fails (`intolerable_oscillation`).

Kantian receptivity is the dissolution. External experiences passively actualize conceptual capacities, and they constrain world-directed judgment. That package satisfies minimal empiricism, contradicts the Myth, contradicts coherentism, and is not bare nature (`mcdowell_dissolution`, `dissolution_not_bare`).

A layout is a function `Fin n → Bool`. Thinkable content and factual content are that one type (`thinkable_is_factual`, `no_outer_boundary`). A disclosure is a passive experience whose layout is the fact's layout. An act's occurrence is a separate Boolean from whether its content obtains. The content can obtain with no act, fail during an act, and obtain during an act (`not_idealism`, `vulnerability`, `world_can_confirm`). `scrutiny` flags the disagreement.

A standing vocabulary of size `k` misses a shade on a palette of size `k + 1` (`repertoire_misses_a_shade`). Evans's percept presents the shade and leaves it outside the repertoire, so it cannot justify (`evans_cannot_justify`). Asking it to justify builds a framework that is the Myth (`given_percept_is_myth`). The demonstrative concept "that shade" is the shade itself, in the repertoire, while the sample is present (`demonstrative_resolution`, `demonstrative_covers_the_missed`). Afterword Part II: when the sample is gone the capacity lapses, and the lapsed concept does not justify (`demonstrative_lapses`). The present-tense concept still does.

`Stance` has three constructors. Bald naturalism sets `suiGeneris` false. Rampant platonism sets `humanAccess` false. Second nature sets both true and `disenchanted` false. Under disenchantment the two desiderata cannot hold together (`disenchanted_cannot_have_both`). Second nature is the unique stance that keeps both (`trilemma_resolution`). Bildung is initiation plus phronesis. A scope of nature that includes second nature makes receptivity conceptual, and that scope is not bare nature (`scope_not_bare`).

Perception actualizes capacities passively. Bodily movement actualizes them actively (`perception_action_parallel`). An interpretation of a rule has a deeper interpretation (`no_final_interpretation`). A depth-zero reading is bedrock or practice (`depth_zero_base`). Practice is mastery: a base inside the space of reasons (`mastery_dissolves`). The formal "I think" accompanies a judgment and carries no inner object (`formal_i_is_not_substance`, `i_think_accompanies`).

A mere animal is sentient and not world-open. A human animal is both. A Cartesian machine is not sentient. Factoring human sensibility into a non-conceptual stratum plus an overlay is the Given again. The unfactored sensibility is conceptual (`animals_theorem`, `sensitivity_is_not_the_given`).

`Empiricist` has three constructors. Quine keeps scheme-content dualism. Davidson rejects it and keeps causal-only sensory impact, which is coherentism (`davidson_is_coherentist`). McDowell rejects the dualism and restores rational constraint. He is the only one of the three who does both (`only_mcdowell`).

## The model

`MindAndWorld/Model.lean` uses scenes `look` and `glance` and judgments `colorJudgment` and `shapeJudgment`.

In `mcdowellFW` both experiences are passive and conceptual, and each justifies one world-directed judgment. Sellars holds, minimal empiricism holds, bare nature fails, and the position of `look` on the color judgment is `conceptualOpenness`.

In `coherentistFW` the experiences are non-conceptual, every impact is present, and nothing justifies. Sellars and bare nature hold, and minimal empiricism fails by `intolerable_oscillation`. The position is `coherentist`.

In `givenFW` the same non-conceptual experiences are asked to justify. Minimal empiricism holds and Sellars fails. The position is `given`.

Bald naturalism loses sui generis normativity. Rampant platonism loses human access. The Cartesian machine is not sentient. `Model.model_nonvacuous` records the positive package and each of these countermodels.

## Lecture cross-reference

| text | formal component |
|---|---|
| Preface, pp. vii–x | occasion of the lectures; no theory module |
| Introduction, pp. xi–xxiv | `minimalEmpiricism`, `sellars`, `rationalConstraint`, `mereExculpation` |
| Lecture I, pp. 3–23 | `activeExercise`, `passiveActualization`, `one_capacity_two_modes`, `coherentism`, `mythOfTheGiven`, `frictionless_spinning`, `given_only_exculpates`, `intolerable_oscillation`, `mcdowell_dissolution` |
| Lecture II, pp. 24–45 | `Layout`, `thinkable_is_factual`, `no_outer_boundary`, `Disclosure`, `not_idealism`, `vulnerability`, `scrutiny_stays_open` |
| Lecture III, pp. 46–65 | `repertoire_misses_a_shade`, `evans`, `evans_cannot_justify`, `demonstrative`, `demonstrative_resolution` |
| Lecture IV, pp. 66–86 | `Stance`, `disenchanted_cannot_have_both`, `trilemma_resolution`, `Bildung`, `second_nature_dissolves_the_root` |
| Lecture V, pp. 87–107 | `actualization`, `perception_action_parallel`, `rule_following_dilemma`, `mastery_dissolves`, `formal_i_is_not_substance` |
| Lecture VI, pp. 108–128 | `inEnvironment`, `inWorld`, `proto_subjectivity`, `animals_theorem` |
| Afterword Part I, pp. 129–161 | `Empiricist`, `only_mcdowell`, `davidson_is_coherentist`, `quine_content_is_given` |
| Afterword Part II, pp. 162–174 | `demonstrative_lapses`, `present_demonstrative_is_conceptual` |
| Afterword Part III, pp. 175–180 | `i_think_accompanies` |
| Afterword Part IV, pp. 181–188 | `sensitivity_is_not_the_given` |

## Axioms

`MindAndWorld/AxiomAudit.lean` prints the kernel axioms of the main theorems during `lake build`. `layouts_extensional` depends on `Quot.sound`, the axiom behind function extensionality. `depth_zero_base` and `Model.model_nonvacuous` depend on `propext`. The others depend on no axioms. Both `propext` and `Quot.sound` are part of Lean's kernel.
