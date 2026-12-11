/-
Picture theory (2.1–2.225).

A picture coordinates elements with objects and presents a situation: a
determination of which atomic facts obtain. Agreement with a world is truth.
Sense is that determination, fixed before any comparison with the actual world.
No picture is true in every world.
-/

import Tractatus.Ontology

namespace Tractatus

/-- A picture is itself a fact: elements combined, each coordinated with an
object, presenting a possible situation (2.14, 2.141, 2.1514, 2.201). -/
structure Picture (O : Ontology) where
  Element : Type
  coordination : Element → O.Object
  elements : List Element
  combined : 2 ≤ elements.length
  presented : O.AtomicFact → Bool
  /-- Each element stands for an object that can occur in an atomic fact (2.13). -/
  coordinated : ∀ e ∈ elements, ∃ s, coordination e ∈ O.chain s

/-- The picture agrees with a world when the situation it presents is that world
(2.21, 2.222). -/
def agrees {O : Ontology} (presented : O.AtomicFact → Bool) (w : World O) : Prop :=
  ∀ s, presented s = w s

def Picture.trueIn {O : Ontology} (p : Picture O) (w : World O) : Prop :=
  agrees p.presented w

/-- 2.221. What the picture represents is its sense: the presented situation,
not the verdict of a comparison. -/
def Picture.sense {O : Ontology} (p : Picture O) : O.AtomicFact → Bool :=
  p.presented

theorem truth_is_agreement {O : Ontology} (p : Picture O) (w : World O) :
    p.trueIn w ↔ agrees p.presented w :=
  Iff.rfl

/-- 2.22, 2.221. Sense does not take the actual world as a parameter. -/
theorem sense_independent_of_truth {O : Ontology} (p : Picture O) :
    p.sense = p.presented := rfl

/-- 2.1511. The picture reaches a possible reality: the situation it presents
is a world, and the picture agrees with that world. -/
theorem picture_reaches_reality {O : Ontology} (presented : O.AtomicFact → Bool) :
    agrees presented presented :=
  fun _ => rfl

/-- 2.18. Picture and world share logical form: both are determinations of the
same atomic facts. Agreement is well-typed only because of that identity. -/
theorem common_logical_form (O : Ontology) (p : Picture O) (w : World O) (s : O.AtomicFact) :
    (p.presented s = true ∨ p.presented s = false) ∧
      (w s = true ∨ w s = false) := by
  cases p.presented s <;> cases w s <;> simp

/-- 2.17, 2.172. Truth compares the presented situation with the world.
Two pictures that present the same situation agree with the same worlds,
whatever their coordinations are. The representing relation is not what is said. -/
theorem truth_depends_on_presented_situation {O : Ontology} (p₁ p₂ : Picture O)
    (w : World O) (h : ∀ s, p₁.presented s = p₂.presented s) :
    p₁.trueIn w ↔ p₂.trueIn w := by
  constructor <;> intro hw s
  · rw [← h s]; exact hw s
  · rw [h s]; exact hw s

/-- 2.224, 2.225. No picture is a priori true. Flipping any atomic fact in the
presented situation produces a world the picture disagrees with. -/
theorem no_picture_a_priori_true (O : Ontology) (presented : O.AtomicFact → Bool) :
    ¬ ∀ w : World O, agrees presented w := by
  intro h
  let s := O.witnessFact
  let w := setFact presented s (!(presented s))
  have hs : presented s = w s := h w s
  have hw : w s = !(presented s) := by simp [w]
  rw [hw] at hs
  cases hp : presented s <;> simp [hp] at hs

theorem picture_not_a_priori_true (O : Ontology) (p : Picture O) :
    ¬ ∀ w : World O, p.trueIn w :=
  no_picture_a_priori_true O p.presented

/-- 2.201, 2.202. The presented situation is a point of logical space. -/
theorem picture_presents_a_possible_situation (O : Ontology) (p : Picture O) :
    ∃ w : LogicalSpace O, agrees p.presented w :=
  ⟨p.presented, picture_reaches_reality p.presented⟩

/-- 2.141. The pictorial combination is a fact: at least two elements. -/
theorem picture_is_a_fact {O : Ontology} (p : Picture O) : 2 ≤ p.elements.length :=
  p.combined

/-- 2.1514. The representing relation coordinates elements with objects. -/
theorem representing_relation {O : Ontology} (p : Picture O) (e : p.Element)
    (he : e ∈ p.elements) : ∃ s, p.coordination e ∈ O.chain s :=
  p.coordinated e he

end Tractatus
