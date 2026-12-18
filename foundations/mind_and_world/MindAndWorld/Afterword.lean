/-
Afterword Part I, Davidson in Context (pp. 129–161).

Quine keeps a dualism of scheme and content: sensory stimulations sit outside the
scheme and are asked to supply empirical content. Davidson rejects that dualism
and leaves sensory impact merely causal. McDowell rejects the dualism and still
lets experience rationally constrain judgment, because receptivity is conceptual.
-/

import MindAndWorld.Core
import MindAndWorld.Oscillation

namespace MindAndWorld

inductive Empiricist where
  | quine
  | davidson
  | mcdowell
  deriving DecidableEq, Repr

/-- A conceptual scheme set over an extra-conceptual content. -/
def schemeContent : Empiricist → Bool
  | .quine => true
  | .davidson => false
  | .mcdowell => false

/-- Sensory impact is merely causal. -/
def causalOnly : Empiricist → Bool
  | .quine => true
  | .davidson => true
  | .mcdowell => false

/-- Experience rationally constrains empirical judgment. -/
def restoresConstraint : Empiricist → Bool
  | .quine => false
  | .davidson => false
  | .mcdowell => true

theorem quine_dualism :
    schemeContent .quine = true ∧ causalOnly .quine = true ∧
      restoresConstraint .quine = false :=
  ⟨rfl, rfl, rfl⟩

theorem davidson_rejects_dogma_keeps_causal :
    schemeContent .davidson = false ∧ causalOnly .davidson = true ∧
      restoresConstraint .davidson = false :=
  ⟨rfl, rfl, rfl⟩

theorem mcdowell_rejects_dualism_and_restores :
    schemeContent .mcdowell = false ∧ causalOnly .mcdowell = false ∧
      restoresConstraint .mcdowell = true :=
  ⟨rfl, rfl, rfl⟩

/-- Of the three, only McDowell refuses the dualism and keeps rational constraint. -/
theorem only_mcdowell (e : Empiricist) :
    (schemeContent e = false ∧ restoresConstraint e = true) ↔ e = .mcdowell := by
  cases e with
  | quine =>
    constructor
    · intro h
      cases h.2
    · intro h
      cases h
  | davidson =>
    constructor
    · intro h
      cases h.2
    · intro h
      cases h
  | mcdowell =>
    constructor
    · intro _
      rfl
    · intro _
      exact ⟨rfl, rfl⟩

/-- Davidson's causal-only sensory impact is the coherentist horn. -/
theorem davidson_is_coherentist {E J : Type} (F : Framework E J)
    (h : ∀ e j, F.external e = true → F.justifies e j = false) :
    coherentism F ∧ causalOnly .davidson = true :=
  ⟨h, rfl⟩

/-- Extra-conceptual content, asked to justify, is the Myth of the Given.
That is the dualism Quine does not leave behind. -/
theorem quine_content_is_given {E J : Type} (F : Framework E J)
    (e : E) (j : J)
    (hLaw : inRealmOfLaw (F.experience e))
    (hJ : F.justifies e j = true) :
    mythOfTheGiven F ∧ schemeContent .quine = true :=
  ⟨⟨e, j, hLaw, hJ⟩, rfl⟩

end MindAndWorld
