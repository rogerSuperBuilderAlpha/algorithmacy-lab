# A machine-checked model of the Tractatus

A finite Tractarian ontology compiles in Lean 4 with no stubs. Joint negation is functionally complete, each elementary proposition in the model has probability 1/2, and the sayable propositions are exactly the bipolar ones.

This is a formal model of the framework in Wittgenstein's *Tractatus Logico-Philosophicus* (numbering of the Ogden/Ramsey translation, 1922). It is evidence about that model. It is not a measurement of a firm, and it does not claim that the historical text has only this reading.

## What was proved

- **Ontology.** Objects are simple. An atomic fact is a chain of at least two objects. A world is a total determination of which atomic facts obtain. Distinct atomic facts are independent: either value of one can be set while the others stay fixed (`atomic_facts_independent`, `no_inference_from_atomic_fact`).
- **Pictures.** A picture presents a situation in the same logical space. It agrees with the world that is that situation, and it disagrees with the world obtained by flipping any atomic fact (`no_picture_a_priori_true`).
- **Propositions.** An elementary proposition is a coordinate of a valuation. A proposition is a truth-function of those coordinates. Tautology and contradiction are the senseless limiting cases. Entailment is inclusion of truth-grounds.
- **The N-operator.** `N` of a list is joint negation. From `N` the development defines negation, conjunction, disjunction, implication, and the biconditional, and `encode` builds an N-expression for an arbitrary truth-function (`n_operator_complete`, `general_form`).
- **Probability.** Wittgenstein's probability is the number of truth-grounds over `2^n`. A tautology has all `2^n` grounds. An elementary proposition has half of them. In the two-atom language, the joint count of the two elementary propositions is 1, so `P(p ∧ q) = P(p) P(q)`.
- **Numbers.** `iterate Ω k x` is the operation Ω applied k times. Addition and multiplication of exponents are proved, and iterating the successor from zero returns the exponent.
- **Limits.** A sayable proposition is a bipolar truth-function. A senseless proposition is not sayable. Tautologies and contradictions are senseless and still part of the symbolism, so they are not nonsensical (4.461, 4.4611). An elucidation that tries to say what shows itself denotes no proposition, and that sign is nonsensical (6.54). An expressible question has a bipolar answer. Excluded middle is a tautology and is not an elementary proposition.

## The finite model

Three objects, `a`, `b`, and `c`. Two atomic facts, the chain `(a, b)` and the chain `(b, c)`. Logical space has four worlds. In that model:

| check | result |
|---|---|
| truth-possibilities on 2 elementary propositions | 4 |
| truth-grounds of one elementary proposition | 2 |
| truth-grounds of their conjunction | 1 |
| successor iterated 6 times from 0 | 6 |
| `N`-encoding of negation, at `false` and at `true` | `true`, `false` |

`Model.model_nonvacuous` packages the instance: a world in which one atomic fact obtains and the other does not, a picture true in one world and false in another, a contingent law, and a tautology that is not sayable. `Model.model_three_classes` names a significant sign, a senseless tautology, a senseless contradiction, and a nonsensical elucidation. The rows above are `#guard` checks in `Tractatus/Model.lean`. `lake build` fails if any of them fails.

## Reproduce

From `foundations/tractatus`, with Lean 4.36.0 (the `lean-toolchain` file):

```bash
lake build
python foundations/tractatus/check_surface.py
```

`lake build` is the check of the theorems and the guards. The Python script only rejects a return to `sorry`, `admit`, or `axiom` declarations. Kernel axioms used by the theorems are `propext` and `Quot.sound`. `Tractatus/AxiomAudit.lean` prints them during the build.

The module map and the proposition cross-reference are in `README.md`.
