# Tractatus, in Lean 4

This directory is a machine-checked model of the logical framework of Wittgenstein's *Tractatus Logico-Philosophicus*. Objects, atomic facts, worlds, pictures, names, truth-functions, the N-operator, probability, and the number series are Lean definitions. The claims about them are theorems. The project has no `sorry`, no `admit`, and no `axiom` declarations.

The numbering follows the Ogden/Ramsey translation (1922). The development does not transcribe that text. It builds the notions the numbering groups together, and it proves the structural claims those groups make: independence of atomic facts, bipolar sense, functional completeness of joint negation, probability as a ratio of truth-grounds, numbers as exponents of an operation, and the three-way boundary among significant, senseless, and nonsensical signs.

`lake build` from this directory is the check. The toolchain is Lean 4.36.0.

## Layout

| module | what it defines |
|---|---|
| `Tractatus/Ontology.lean` | Objects, atomic facts as chains, worlds, substance, independence |
| `Tractatus/Picture.lean` | Pictures, coordination, sense, agreement, the refusal of a priori truth |
| `Tractatus/Truth.lean` | Valuations, truth-functions, N-expressions, entailment, truth-ground counts |
| `Tractatus/Language.lean` | Names, propositional signs, thoughts |
| `Tractatus/Number.lean` | Iteration of an operation and the exponent laws |
| `Tractatus/Limits.lean` | Sayability, candidate signs, the trichotomy, the ladder, silence |
| `Tractatus/Model.lean` | A three-object, two-fact model, plus `#guard` checks |
| `Tractatus/AxiomAudit.lean` | `#print axioms` on the theorems named below |

`Tractatus.lean` imports the modules.

## Architecture

An ontology fixes a type of objects and a type of atomic facts. Each atomic fact is a list of at least two objects. A world is a function from atomic facts to `Bool`. Logical space is the type of all such functions, so the independence of atomic facts is the fact that every function is a world.

A picture carries a representing relation from its elements to objects and a presented situation, another `AtomicFact → Bool`. The picture is true in a world when those two functions agree. Sense is the presented situation. Truth is the comparison.

A language with `n` elementary propositions has valuations `Fin n → Bool`. A proposition is a function from valuations to `Bool`. Elementary propositions are the coordinate projections. They are bipolar: true under the constant-true valuation and false under the constant-false one. A tautology is true at every valuation. A contradiction is false at every one. Either is senseless. A significant proposition is bipolar.

Wittgenstein's `N` is joint negation of a finite list of propositions, represented by the mutual inductive types `NExpr` and `NList`. `N` of the empty list is the constant true. Negation is `N` of a singleton. Disjunction is `N` of the joint negation of the two arguments. The function `encode` builds, by induction on `n`, an N-expression whose evaluation is any given truth-function. That is functional completeness, and it is the general form of the proposition: every proposition is the result of successive application of `N` to elementary propositions.

`groundCount n p` counts the valuations at which `p` is true, by splitting on the last coordinate. Wittgenstein's probability of `p` is that count over `2^n`. If `q` entails `p`, the valuations where both hold are exactly the truth-grounds of `q`, so the conditional probability is 1.

`iterate Ω k x` applies `Ω` exactly `k` times. The successor, the sum of exponents, and the product of exponents are theorems about iteration. Iterating `Nat.succ` from `0` returns the exponent, which is how the ordinary numerals sit inside the series.

Sayability, for a proposition, is bipolarity. The object language says a proposition when that proposition is true at some valuation and false at another (4.464). A tautology and a contradiction do not divide the valuations. They are senseless. Wittgenstein's word for that status is *sinnlos* (4.461). They remain inside the symbolism, because each is the value of an N-expression. Proposition 4.4611 says that this membership keeps them from being nonsensical.

A candidate sign is either an N-expression or a sign that denotes no proposition. `CandidateSign.expr e` denotes `some (eval e)`. `CandidateSign.elucidation` tries to say, inside the object language, what only shows itself: logical form, or that a sign is a tautology. `CandidateSign.illFormed` is a sign that is not a truth-function. Both denote `none`. The predicates `sinnvoll`, `sinnlos`, and `unsinnig` classify every candidate sign. `tractarian_trichotomy` proves that the three are exhaustive and pairwise disjoint.

`tautology_is_sinnlos_not_unsinnig` and `contradiction_is_sinnlos_not_unsinnig` are the 4.461 and 4.4611 results: excluded middle and its negation are senseless, they denote propositions, and each is `¬ unsinnig`. `excluded_middle_not_sayable` is the 4.461 result that this tautology is not sayable. `throw_away_the_ladder` is the 6.54 result. The elucidation is `unsinnig`, and it is both `¬ sinnlos` and `¬ sinnvoll`.

## The model

`Tractatus/Model.lean` instantiates the ontology with objects `a`, `b`, `c` and atomic facts `ab` and `bc`. There are four worlds. A picture of `ab` is true in the world where `ab` obtains and `bc` does not, and false in the world where nothing obtains. The same two names, under two projections, express different senses. One elementary proposition has 2 truth-grounds out of 4. Their conjunction has 1. In that language the elementary proposition is `sinnvoll`, excluded middle and its negation are `sinnlos`, and the elucidation and the ill-formed sign are `unsinnig`. `Model.model_three_classes` records the three classes. `Model.model_nonvacuous` records that this instance exists.

## Proposition cross-reference

| propositions | formal component |
|---|---|
| 1, 1.1–1.13, 1.2 | `World`, `worlds_extensional`, `totality_is_the_world`, `world_is_what_is_the_case` |
| 1.21, 2.061–2.062 | `atomic_facts_independent`, `no_inference_from_atomic_fact`, `setFact` |
| 2, 2.04–2.063 | `ObtainedFact`, `fact_is_obtaining`, `Reality`, `reality_is_partition` |
| 2.01–2.0141, 2.03–2.033 | `Ontology.chain`, `objectForm`, `structureOf`, `formOf`, `every_object_can_occur` |
| 2.02, 2.021–2.0272 | `object_simple`, `Substance`, `substance_independent_of_facts`, `object_fixed_configuration_variable` |
| 2.1–2.19 | `Picture`, `representing_relation`, `picture_is_a_fact`, `common_logical_form` |
| 2.2–2.225 | `agrees`, `Picture.sense`, `sense_independent_of_truth`, `no_picture_a_priori_true` |
| 3–3.05 | `Thought`, `thinkable_is_possible`, `no_unlogical_thought`, `no_a_priori_true_thought` |
| 3.1–3.3 | `Name`, `PropSign`, `name_means_object`, `same_names_different_sense` in the model |
| 3.25, 3.318 | `canonical_analysis`, `proposition_is_a_function` |
| 4.2–4.28, 4.26 | `elem`, `number_of_truth_possibilities` |
| 4.4–4.46 | `Proposition`, `tautology`, `contradiction`, `limiting_cases`, `senseless` |
| 4.121–4.125 | `entailment_is_internal`, `shown_not_said`, `elucidation_transcends` |
| 4.461 | `senseless`, `excluded_middle_not_sayable`, `tautology_not_sayable` |
| 4.4611 | `CandidateSign.expr`, `denote`, `tautology_is_sinnlos_not_unsinnig`, `contradiction_is_sinnlos_not_unsinnig` |
| 4.464 | `significant`, `sinnvoll`, `atom_is_sinnvoll` |
| 5, 5.1–5.12 | `entails`, `same_truth_conditions`, `entails_bounds_truth_grounds` |
| 5.15–5.152 | `groundCount`, `conditional_certainty`, `elem_half`, `elementary_independence_two` |
| 5.5–5.51, 6 | `NExpr`, `jointNeg`, `connectives_from_N`, `n_operator_complete`, `general_form` |
| 5.6–5.61 | `language_limits_world`, `world_of_the_language` |
| 6.02–6.03 | `iterate`, `iterate_add`, `iterate_mul`, `exponent_is_number` |
| 6.1–6.13 | `excludedMiddle`, `logic_is_tautology`, `isTautologyExpr`, `logical_proposition_says_nothing` |
| 6.3 | `NaturalLaw`, `natural_law_is_not_logic`, `facts_are_contingent` |
| 6.4–6.45 | `sayable_supervenes_on_facts`, `ethics_outside_the_facts`, `how_the_world_is` |
| 6.5 | `Question`, `riddle_not_a_question` |
| 6.54 | `CandidateSign.elucidation`, `throw_away_the_ladder`, `tractarian_trichotomy`, `ill_formed_is_unsinnig` |
| 7 | `Sayable`, `limits_of_speech`, `whereof_one_must_be_silent`, `speech_and_silence_partition` |

## Axioms

`Tractatus/AxiomAudit.lean` prints the kernel axioms of the main theorems during `lake build`. The dependency is `propext`, `Quot.sound`, or neither. `Quot.sound` is the axiom behind function extensionality, which the development uses when two worlds, or two valuations, agree at every index.
