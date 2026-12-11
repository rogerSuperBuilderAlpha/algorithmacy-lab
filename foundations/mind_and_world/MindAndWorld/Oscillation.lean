/-
Lecture I, Concepts and Intuitions (pp. 3–23).

Coherentism lets the world impinge only causally, so thought has no external
rational constraint. The Myth of the Given puts a non-conceptual impact inside
the space of reasons, and that impact can only exculpate. Under bare nature
the two horns exhaust the options, and minimal empiricism is impossible.
Passive actualization of conceptual capacities is the way off the seesaw.
-/

import MindAndWorld.Core

namespace MindAndWorld

/-- Davidson: the world's bearing on belief is causal, never justificatory. -/
abbrev coherentism {E J : Type} (F : Framework E J) : Prop :=
  ∀ e j, F.external e = true → F.justifies e j = false

/-- The Myth of the Given: a non-conceptual item is asked to justify. -/
abbrev mythOfTheGiven {E J : Type} (F : Framework E J) : Prop :=
  ∃ e j, inRealmOfLaw (F.experience e) ∧ F.justifies e j = true

/-- Where a pair sits. Openness is available only if receptivity is conceptual. -/
inductive Position where
  | coherentist
  | given
  | conceptualOpenness
  deriving DecidableEq, Repr

def position {E J : Type} (F : Framework E J) (e : E) (j : J) : Position :=
  cond (F.justifies e j)
    (cond (F.experience e).conceptual .conceptualOpenness .given)
    .coherentist

theorem openness_is_conceptual {E J : Type} (F : Framework E J) (e : E) (j : J)
    (hJ : F.justifies e j = true) (hC : (F.experience e).conceptual = true) :
    position F e j = .conceptualOpenness := by
  unfold position
  rw [hJ, hC]
  rfl

/-- Under bare nature an external pair is coherentist or Given. There is no third. -/
theorem oscillation_dichotomy {E J : Type} (F : Framework E J) (hB : bareNature F)
    (e : E) (j : J) (he : F.external e = true) :
    F.justifies e j = false ∨
      (inRealmOfLaw (F.experience e) ∧ F.justifies e j = true) := by
  cases hj : F.justifies e j
  · exact Or.inl rfl
  · exact Or.inr ⟨hB e he, rfl⟩

theorem bare_nature_excludes_openness {E J : Type} (F : Framework E J) (hB : bareNature F)
    (e : E) (j : J) (he : F.external e = true) :
    position F e j ≠ .conceptualOpenness := by
  intro h
  cases hj : F.justifies e j
  · have : position F e j = .coherentist := by
      unfold position
      rw [hj]
      rfl
    rw [this] at h
    cases h
  · have hLaw := hB e he
    have : position F e j = .given := by
      unfold position
      rw [hj, hLaw]
      rfl
    rw [this] at h
    cases h

/-- Keep Sellars and bare nature together, and the Given horn closes.
External experience does not justify. -/
theorem only_coherentist_horn {E J : Type} (F : Framework E J)
    (hB : bareNature F) (hS : sellars F) (e : E) (j : J) (he : F.external e = true) :
    F.justifies e j = false := by
  cases hj : F.justifies e j
  · rfl
  · have hc := hS e j hj
    have hl := hB e he
    unfold inSpaceOfReasons at hc
    unfold inRealmOfLaw at hl
    rw [hc] at hl
    cases hl

theorem myth_contradicts_sellars {E J : Type} (F : Framework E J)
    (hS : sellars F) (hM : mythOfTheGiven F) : False := by
  rcases hM with ⟨e, j, hLaw, hJ⟩
  have hR := hS e j hJ
  unfold inSpaceOfReasons at hR
  unfold inRealmOfLaw at hLaw
  rw [hR] at hLaw
  cases hLaw

/-- A non-conceptual impact, under Sellars, is an exculpation. It is not a reason. -/
theorem given_only_exculpates {E J : Type} (F : Framework E J)
    (hS : sellars F) (e : E) (j : J)
    (hLaw : inRealmOfLaw (F.experience e))
    (hImp : F.impacts e j = true) :
    mereExculpation F e j := by
  refine ⟨hImp, ?_⟩
  cases hj : F.justifies e j
  · rfl
  · have hc := hS e j hj
    unfold inSpaceOfReasons at hc
    unfold inRealmOfLaw at hLaw
    rw [hc] at hLaw
    cases hLaw

theorem coherentism_blocks_empiricism {E J : Type} (F : Framework E J)
    (hC : coherentism F)
    (hW : ∃ j, (F.judgment j).worldDirected = true) :
    ¬ minimalEmpiricism F := by
  intro hE
  rcases hW with ⟨j, hj⟩
  rcases hE j hj with ⟨e, hext, hR⟩
  have hF := hC e j hext
  unfold rationalConstraint at hR
  rw [hR] at hF
  cases hF

/-- Coherentism leaves world-directed thought without external rational constraint. -/
theorem frictionless_spinning {E J : Type} (F : Framework E J)
    (hC : coherentism F)
    (hW : ∃ j, (F.judgment j).worldDirected = true) :
    ¬ minimalEmpiricism F :=
  coherentism_blocks_empiricism F hC hW

/-- The intolerable oscillation. Bare nature plus Sellars makes minimal
empiricism impossible: the Given horn contradicts Sellars, and the coherentist
horn supplies no external rational constraint. -/
theorem intolerable_oscillation {E J : Type} (F : Framework E J)
    (hB : bareNature F) (hS : sellars F)
    (hW : ∃ j, (F.judgment j).worldDirected = true) :
    ¬ minimalEmpiricism F := by
  intro hE
  rcases hW with ⟨j, hj⟩
  rcases hE j hj with ⟨e, hext, hR⟩
  have hConc := hS e j hR
  have hLaw := hB e hext
  unfold inSpaceOfReasons at hConc
  unfold inRealmOfLaw at hLaw
  rw [hConc] at hLaw
  cases hLaw

/-- Passive actualization: external experiences are conceptual and passive,
and they rationally constrain world-directed judgment. -/
structure KantianReceptivity {E J : Type} (F : Framework E J) : Prop where
  passiveConceptual : ∀ e, F.external e = true → passiveActualization (F.experience e)
  constraint : minimalEmpiricism F

theorem dissolution_not_bare {E J : Type} (F : Framework E J)
    (k : KantianReceptivity F) (e : E) (he : F.external e = true) :
    ¬ bareNature F := by
  intro hB
  have hP := k.passiveConceptual e he
  have hL := hB e he
  unfold passiveActualization at hP
  unfold inRealmOfLaw at hL
  rw [hP.1] at hL
  cases hL

/-- McDowell's dissolution. Conceptual receptivity satisfies minimal empiricism,
disagrees with the Myth, and disagrees with coherentism. -/
theorem mcdowell_dissolution {E J : Type} (F : Framework E J)
    (k : KantianReceptivity F) (hS : sellars F)
    (hW : ∃ j, (F.judgment j).worldDirected = true) :
    minimalEmpiricism F ∧ ¬ mythOfTheGiven F ∧ ¬ coherentism F := by
  refine ⟨k.constraint, ?_, ?_⟩
  · intro hM
    exact myth_contradicts_sellars F hS hM
  · intro hC
    exact coherentism_blocks_empiricism F hC hW k.constraint

end MindAndWorld
