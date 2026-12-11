/-
Lecture IV, Reason and Nature (pp. 66–86).

Bald naturalism reduces the space of reasons to the realm of law and loses sui
generis normativity. Rampant platonism keeps the normativity and loses any
intelligible human access to it. Naturalized platonism, second nature, keeps both
by refusing to equate nature with the disenchanted realm. Bildung is the
acquisition of that responsiveness. The equation bald naturalism insists on is
the root of the Lecture I oscillation.
-/

import MindAndWorld.Core

namespace MindAndWorld

inductive Stance where
  | bald
  | rampant
  | secondNature
  deriving DecidableEq, Repr

/-- Reasons are not identical with lawful regularities. -/
def suiGeneris : Stance → Bool
  | .bald => false
  | .rampant => true
  | .secondNature => true

/-- A human animal can be responsive to reasons. -/
def humanAccess : Stance → Bool
  | .bald => true
  | .rampant => false
  | .secondNature => true

/-- Nature is nothing beyond the realm of law. -/
def disenchanted : Stance → Bool
  | .bald => true
  | .rampant => true
  | .secondNature => false

abbrev losesNormativity (s : Stance) : Prop := suiGeneris s = false

abbrev losesAccess (s : Stance) : Prop := humanAccess s = false

abbrev preservesBoth (s : Stance) : Prop :=
  suiGeneris s = true ∧ humanAccess s = true

theorem bald_loses_normativity : losesNormativity .bald := rfl

theorem rampant_loses_access : losesAccess .rampant := rfl

/-- Inside disenchanted nature the two desiderata cannot hold together. -/
theorem disenchanted_cannot_have_both (s : Stance) (h : disenchanted s = true) :
    ¬ preservesBoth s := by
  intro p
  cases s with
  | bald => cases p.1
  | rampant => cases p.2
  | secondNature => cases h

theorem second_nature_preserves :
    preservesBoth .secondNature ∧ disenchanted .secondNature = false :=
  ⟨⟨rfl, rfl⟩, rfl⟩

/-- The resolution: second nature is exactly the stance that keeps both. -/
theorem trilemma_resolution (s : Stance) :
    preservesBoth s ↔ s = .secondNature := by
  cases s with
  | bald =>
    constructor
    · intro h
      cases h.1
    · intro h
      cases h
  | rampant =>
    constructor
    · intro h
      cases h.2
    · intro h
      cases h
  | secondNature =>
    constructor
    · intro _
      rfl
    · intro _
      exact ⟨rfl, rfl⟩

/-- Initiation into language and tradition, and the responsiveness it forms.
Phronesis, generalized past ethics to responsiveness to reasons as such. -/
structure Bildung where
  initiated : Bool
  phronesis : Bool
  deriving DecidableEq, Repr

abbrev acquired (b : Bildung) : Prop :=
  b.initiated = true → b.phronesis = true

abbrev responsive (b : Bildung) : Prop :=
  b.initiated = true ∧ b.phronesis = true

theorem bildung_when_linked (b : Bildung) (hI : b.initiated = true) (hA : acquired b) :
    responsive b :=
  ⟨hI, hA hI⟩

inductive NatureScope where
  | realmOfLaw
  | withSecondNature
  deriving DecidableEq, Repr

/-- Whether receptivity actualizes conceptual capacities, given how wide nature is. -/
def receptivityIsConceptual : NatureScope → Bool
  | .realmOfLaw => false
  | .withSecondNature => true

theorem scope_of_second_nature :
    receptivityIsConceptual .withSecondNature = true ∧
      receptivityIsConceptual .realmOfLaw = false :=
  ⟨rfl, rfl⟩

theorem scope_bare_nature {E J : Type} (F : Framework E J) (scope : NatureScope)
    (h : ∀ e, F.external e = true →
      (F.experience e).conceptual = receptivityIsConceptual scope) :
    scope = .realmOfLaw → bareNature F := by
  intro hs
  subst hs
  intro e he
  exact h e he

theorem scope_not_bare {E J : Type} (F : Framework E J)
    (h : ∀ e, F.external e = true →
      (F.experience e).conceptual = receptivityIsConceptual .withSecondNature)
    (e : E) (he : F.external e = true) :
    ¬ bareNature F := by
  intro hB
  have hc := h e he
  have hl := hB e he
  unfold inRealmOfLaw at hl
  rw [hc] at hl
  cases hl

/-- Second nature drops the disenchantment that made the oscillation compulsory,
and it keeps sui generis reasons inside human reach. -/
theorem second_nature_dissolves_the_root :
    disenchanted .secondNature = false ∧
      suiGeneris .secondNature = true ∧
      humanAccess .secondNature = true ∧
      receptivityIsConceptual .withSecondNature = true :=
  ⟨rfl, rfl, rfl, rfl⟩

end MindAndWorld
