/-
Primitives from the 1996 Introduction (pp. xi–xxiv) and Lecture I (pp. 3–23).

An episode is conceptual or it is not, and the capacities in it are exercised
actively or actualized passively. The logical space of reasons and the realm of
law are those two statuses. Justification is a standing in the space of reasons.
A mere causal impact exculpates and does not justify. Minimal empiricism says
that a world-directed judgment needs rational constraint from experience.
-/

namespace MindAndWorld

/-- Sellars's two orders: the logical space of reasons, and the realm of law. -/
inductive Order where
  | reasons
  | law
  deriving DecidableEq, Repr

/-- Kant's two modes, as McDowell recruits them. -/
inductive Mode where
  | active
  | passive
  deriving DecidableEq, Repr

/-- The bearing of an experience on a judgment. -/
inductive Bearing where
  | justification
  | exculpation
  deriving DecidableEq, Repr

/-- One episode in the life of a subject: experience or judgment. -/
structure Episode where
  conceptual : Bool
  mode : Mode
  worldDirected : Bool
  deriving DecidableEq, Repr

/-- In the logical space of reasons: the episode is conceptually articulated. -/
abbrev inSpaceOfReasons (e : Episode) : Prop := e.conceptual = true

/-- In the realm of law only: the episode is not conceptually articulated. -/
abbrev inRealmOfLaw (e : Episode) : Prop := e.conceptual = false

def orderOf (e : Episode) : Order :=
  cond e.conceptual .reasons .law

theorem orders_distinct : Order.reasons ≠ Order.law := by
  intro h
  cases h

theorem space_of_reasons_iff (e : Episode) :
    orderOf e = .reasons ↔ inSpaceOfReasons e := by
  constructor
  · intro hr
    cases h : e.conceptual
    · have : orderOf e = .law := by
        unfold orderOf
        rw [h]
        rfl
      rw [this] at hr
      cases hr
    · exact h
  · intro hc
    unfold orderOf
    rw [hc]
    rfl

theorem realm_of_law_iff (e : Episode) :
    orderOf e = .law ↔ inRealmOfLaw e := by
  constructor
  · intro hl
    cases h : e.conceptual
    · exact h
    · have : orderOf e = .reasons := by
        unfold orderOf
        rw [h]
        rfl
      rw [this] at hl
      cases hl
  · intro hc
    unfold orderOf
    rw [hc]
    rfl

/-- The two orders partition episodes. -/
theorem orders_partition (e : Episode) :
    (inSpaceOfReasons e ∨ inRealmOfLaw e) ∧ ¬ (inSpaceOfReasons e ∧ inRealmOfLaw e) := by
  refine ⟨?_, ?_⟩
  · cases h : e.conceptual
    · exact Or.inr h
    · exact Or.inl h
  · intro ⟨hr, hl⟩
    unfold inSpaceOfReasons at hr
    unfold inRealmOfLaw at hl
    rw [hr] at hl
    cases hl

/-- Active exercise: conceptual capacities operated in judgment. -/
abbrev activeExercise (e : Episode) : Prop :=
  e.conceptual = true ∧ e.mode = .active

/-- Passive actualization: the same kind of capacity drawn into operation in receptivity. -/
abbrev passiveActualization (e : Episode) : Prop :=
  e.conceptual = true ∧ e.mode = .passive

theorem modes_distinct (e : Episode) :
    ¬ (activeExercise e ∧ passiveActualization e) := by
  intro ⟨⟨_, hA⟩, ⟨_, hP⟩⟩
  rw [hA] at hP
  cases hP

/-- A capacity is one item. It can be exercised in either mode. -/
structure Capacity where
  code : Nat
  deriving DecidableEq, Repr

structure CapacityExercise where
  capacity : Capacity
  mode : Mode
  deriving DecidableEq, Repr

/-- Lecture I: the capacities actualized in receptivity are the capacities exercised
in judgment. The mode changes. The capacity does not. -/
theorem one_capacity_two_modes (c : Capacity) :
    (CapacityExercise.mk c .active).capacity = (CapacityExercise.mk c .passive).capacity ∧
      (CapacityExercise.mk c .active).mode ≠ (CapacityExercise.mk c .passive).mode := by
  refine ⟨rfl, ?_⟩
  intro h
  cases h

theorem capacities_shared (e₁ e₂ : Episode)
    (h₁ : activeExercise e₁) (h₂ : passiveActualization e₂) :
    inSpaceOfReasons e₁ ∧ inSpaceOfReasons e₂ ∧ e₁.mode ≠ e₂.mode := by
  refine ⟨h₁.1, h₂.1, ?_⟩
  intro h
  rw [h₁.2, h₂.2] at h
  cases h

/-- An intuition: a deliverance of receptivity. Conceptual status is not yet settled. -/
structure PerceptualExperience where
  episode : Episode
  receptive : episode.mode = .passive

/-- An empirical judgment: active conceptual exercise with objective purport. -/
structure EmpiricalJudgment where
  episode : Episode
  judging : activeExercise episode
  purport : episode.worldDirected = true

theorem judgment_has_objective_purport (j : EmpiricalJudgment) :
    inSpaceOfReasons j.episode ∧ j.episode.mode = .active ∧ j.episode.worldDirected = true :=
  ⟨j.judging.1, j.judging.2, j.purport⟩

theorem intuition_is_receptive (i : PerceptualExperience) :
    i.episode.mode = .passive :=
  i.receptive

/-- McDowell's intuition: receptivity already actualizes conceptual capacities. -/
abbrev isConceptualIntuition (i : PerceptualExperience) : Prop :=
  passiveActualization i.episode

theorem conceptual_intuition_in_reasons (i : PerceptualExperience)
    (h : isConceptualIntuition i) : inSpaceOfReasons i.episode :=
  h.1

/-- A framework relates experiences to judgments by justification and by impact. -/
structure Framework (E J : Type) where
  experience : E → Episode
  judgment : J → Episode
  justifies : E → J → Bool
  impacts : E → J → Bool
  /-- The experience is an impression from outside the standing body of beliefs. -/
  external : E → Bool

/-- Rational constraint: the experience justifies the judgment. -/
abbrev rationalConstraint {E J : Type} (F : Framework E J) (e : E) (j : J) : Prop :=
  F.justifies e j = true

/-- Mere exculpation: a causal impact that does not justify. -/
abbrev mereExculpation {E J : Type} (F : Framework E J) (e : E) (j : J) : Prop :=
  F.impacts e j = true ∧ F.justifies e j = false

def bearingOf {E J : Type} (F : Framework E J) (e : E) (j : J) : Bearing :=
  cond (F.justifies e j) .justification .exculpation

theorem bearing_of_justification {E J : Type} (F : Framework E J) (e : E) (j : J) :
    bearingOf F e j = .justification ↔ rationalConstraint F e j := by
  cases h : F.justifies e j
  · constructor
    · intro hb
      have : bearingOf F e j = .exculpation := by
        unfold bearingOf
        rw [h]
        rfl
      rw [this] at hb
      cases hb
    · intro hr
      unfold rationalConstraint at hr
      rw [h] at hr
      cases hr
  · constructor
    · intro _
      exact h
    · intro _
      unfold bearingOf
      rw [h]
      rfl

theorem justification_not_exculpation {E J : Type} (F : Framework E J) (e : E) (j : J) :
    rationalConstraint F e j → ¬ mereExculpation F e j := by
  intro h ⟨_, hJ⟩
  rw [h] at hJ
  cases hJ

theorem bearings_disagree {E J : Type} (F : Framework E J) (e : E) (j : J) :
    ¬ (rationalConstraint F e j ∧ mereExculpation F e j) := by
  intro ⟨hR, hM⟩
  exact justification_not_exculpation F e j hR hM

/-- Sellars: only what is conceptually articulated can justify. -/
abbrev sellars {E J : Type} (F : Framework E J) : Prop :=
  ∀ e j, F.justifies e j = true → inSpaceOfReasons (F.experience e)

/-- Minimal empiricism (Introduction, pp. xi–xxiv): objective purport requires
rational constraint from experience, not a merely causal brushing by the world. -/
abbrev minimalEmpiricism {E J : Type} (F : Framework E J) : Prop :=
  ∀ j, (F.judgment j).worldDirected = true →
    ∃ e, F.external e = true ∧ rationalConstraint F e j

/-- Bare nature: external receptivity lies in the realm of law.
Nature has been identified with the disenchanted realm, and receptivity is
strictly non-conceptual. -/
abbrev bareNature {E J : Type} (F : Framework E J) : Prop :=
  ∀ e, F.external e = true → inRealmOfLaw (F.experience e)

end MindAndWorld
