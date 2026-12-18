/-
Lecture II, The Unboundedness of the Conceptual (pp. 24–45).

Experience is passive openness to a layout of reality: that things are thus and so.
The layout one can think and the layout that can obtain are one type, so there is
no outer boundary around the conceptual. An act of thinking is not the content
thought. The content can obtain with no act, fail while an act occurs, and obtain
while an act occurs. Belief stays open to that correction.
-/

import MindAndWorld.Core

namespace MindAndWorld

/-- That things are thus and so. Thinkable content and factual content are this type. -/
abbrev Layout (n : Nat) := Fin n → Bool

abbrev Thinkable (n : Nat) := Layout n

abbrev Factual (n : Nat) := Layout n

theorem thinkable_is_factual (n : Nat) : Thinkable n = Factual n := rfl

/-- No outer boundary: every factual layout is already a thinkable layout. -/
theorem no_outer_boundary {n : Nat} (fact : Factual n) :
    ∃ thinkable : Thinkable n, thinkable = fact :=
  ⟨fact, rfl⟩

theorem layouts_extensional {n : Nat} (a b : Layout n) (h : ∀ i, a i = b i) : a = b :=
  funext h

/-- Passive openness: the experience's layout is the fact's layout. -/
structure Disclosure (n : Nat) where
  experience : Layout n
  fact : Layout n
  passive : Bool
  agreement : experience = fact
  receptivity : passive = true

theorem disclosure_is_openness {n : Nat} (d : Disclosure n) :
    d.experience = d.fact ∧ d.passive = true :=
  ⟨d.agreement, d.receptivity⟩

/-- An act of thinking. Occurrence is not the obtaining of the content. -/
structure Act (n : Nat) where
  content : Layout n
  occurring : Bool

/-- A content, an act directed at it, and whether the content obtains. -/
structure BeliefWorld (n : Nat) where
  act : Act n
  obtains : Bool

/-- The content obtains although no act thinks it. Obtaining is not an act. -/
theorem obtaining_is_not_an_act {n : Nat} (c : Layout n) :
    ∃ w : BeliefWorld n, w.obtains = true ∧ w.act.occurring = false ∧ w.act.content = c :=
  ⟨⟨⟨c, false⟩, true⟩, rfl, rfl, rfl⟩

/-- Idealism, in the charge Lecture II rejects: if the content obtains, an act thinks it. -/
abbrev idealistCharge {n : Nat} (w : BeliefWorld n) : Prop :=
  w.obtains = true → w.act.occurring = true

theorem not_idealism {n : Nat} (c : Layout n) :
    ∃ w : BeliefWorld n, ¬ idealistCharge w := by
  rcases obtaining_is_not_an_act c with ⟨w, hO, hA, _⟩
  refine ⟨w, ?_⟩
  intro h
  have := h hO
  rw [hA] at this
  cases this

/-- Vulnerability: an act can affirm a content the world does not bear out. -/
theorem vulnerability {n : Nat} (c : Layout n) :
    ∃ w : BeliefWorld n, w.act.occurring = true ∧ w.obtains = false ∧ w.act.content = c :=
  ⟨⟨⟨c, true⟩, false⟩, rfl, rfl, rfl⟩

/-- The world can also agree. Independence is not a skeptical gap. -/
theorem world_can_confirm {n : Nat} (c : Layout n) :
    ∃ w : BeliefWorld n, w.act.occurring = true ∧ w.obtains = true ∧ w.act.content = c :=
  ⟨⟨⟨c, true⟩, true⟩, rfl, rfl, rfl⟩

/-- Critical scrutiny flags an occurring act whose content does not obtain. -/
def scrutiny {n : Nat} (w : BeliefWorld n) : Bool :=
  w.act.occurring && !w.obtains

theorem scrutiny_stays_open {n : Nat} (c : Layout n) :
    ∃ w : BeliefWorld n, w.act.content = c ∧ scrutiny w = true := by
  refine ⟨⟨⟨c, true⟩, false⟩, rfl, ?_⟩
  rfl

end MindAndWorld
