/-
Lecture V, Action, Meaning, and the Self (pp. 87–107), and Afterword Part III
(pp. 175–180).

Intentional agency actualizes conceptual capacities in bodily movement, actively,
as perception actualizes them in sensibility, passively. A rule grasped only by
interpretation has no last interpretation. A mindless bedrock stops the regress
outside the space of reasons. Mastery of a practice stops it inside that space.
The formal "I think" accompanies judgment and is not a Cartesian inner object.
-/

import MindAndWorld.Core
import MindAndWorld.SecondNature

namespace MindAndWorld

inductive Site where
  | sensibility
  | movement
  deriving DecidableEq, Repr

def actualization : Site → Mode
  | .sensibility => .passive
  | .movement => .active

theorem perception_action_parallel :
    actualization .sensibility = .passive ∧
      actualization .movement = .active ∧
      actualization .sensibility ≠ actualization .movement := by
  refine ⟨rfl, rfl, ?_⟩
  intro h
  cases h

structure Agency where
  site : Site
  conceptual : Bool
  deriving DecidableEq, Repr

abbrev intentional (a : Agency) : Prop :=
  a.conceptual = true ∧ actualization a.site =
    match a.site with
    | .sensibility => .passive
    | .movement => .active

theorem seeing_and_doing :
    intentional ⟨.sensibility, true⟩ ∧ intentional ⟨.movement, true⟩ :=
  ⟨⟨rfl, rfl⟩, ⟨rfl, rfl⟩⟩

inductive Grasp where
  | interpretation
  | mindless
  | mastery
  deriving DecidableEq, Repr

/-- An interpretation demands a further interpretation. The two bases do not. -/
def regresses : Grasp → Bool
  | .interpretation => true
  | .mindless => false
  | .mastery => false

def graspInReasons : Grasp → Bool
  | .interpretation => true
  | .mindless => false
  | .mastery => true

/-- Interpretation regresses. Mindless bedrock does not stand in the space of reasons.
Those are the only two options the dilemma offers. -/
theorem rule_following_dilemma (g : Grasp) :
    g = .interpretation ∨ g = .mindless →
      regresses g = true ∨ graspInReasons g = false := by
  intro h
  cases g with
  | interpretation => exact Or.inl rfl
  | mindless => exact Or.inr rfl
  | mastery =>
    cases h with
    | inl h => cases h
    | inr h => cases h

inductive Reading where
  | bedrock : Reading
  | practice : Reading
  | byInterpretation : Reading → Reading
  deriving DecidableEq

def depth : Reading → Nat
  | .bedrock => 0
  | .practice => 0
  | .byInterpretation r => depth r + 1

def graspOf : Reading → Grasp
  | .bedrock => .mindless
  | .practice => .mastery
  | .byInterpretation _ => .interpretation

theorem interpreted_regresses (r : Reading) :
    regresses (graspOf (.byInterpretation r)) = true := rfl

/-- From any reading there is a further interpretation, one step deeper. -/
theorem no_final_interpretation (r : Reading) :
    ∃ r', depth r' = depth r + 1 :=
  ⟨.byInterpretation r, rfl⟩

theorem depth_zero_base (r : Reading) (h : depth r = 0) :
    r = .bedrock ∨ r = .practice := by
  cases r with
  | bedrock => exact Or.inl rfl
  | practice => exact Or.inr rfl
  | byInterpretation r => exact False.elim (Nat.succ_ne_zero (depth r) h)

/-- Second-nature mastery: a base, inside the space of reasons, with no regress. -/
theorem mastery_dissolves :
    graspOf .practice = .mastery ∧
      depth .practice = 0 ∧
      regresses .mastery = false ∧
      graspInReasons .mastery = true ∧
      graspOf .bedrock = .mindless ∧
      graspInReasons .mindless = false :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

inductive SelfView where
  | cartesian
  | formalI
  deriving DecidableEq, Repr

/-- The first person, as a view of the subject of judgments of type `J`. -/
structure FirstPerson (J : Type) where
  view : SelfView
  innerObject : Bool

abbrev paralogism {J : Type} (fp : FirstPerson J) : Prop :=
  fp.view = .formalI ∧ fp.innerObject = false

abbrev cartesianGhost {J : Type} (fp : FirstPerson J) : Prop :=
  fp.view = .cartesian ∧ fp.innerObject = true

theorem formal_i_is_not_substance {J : Type} :
    paralogism (⟨.formalI, false⟩ : FirstPerson J) :=
  ⟨rfl, rfl⟩

theorem cartesian_posits_substance {J : Type} :
    cartesianGhost (⟨.cartesian, true⟩ : FirstPerson J) :=
  ⟨rfl, rfl⟩

/-- Afterword Part III: the "I think" can accompany any judgment, and accompanying
is not a reference to an inner object. -/
theorem i_think_accompanies {J : Type} (j : J) :
    Nonempty J ∧ ∃ fp : FirstPerson J, paralogism fp ∧ ¬ cartesianGhost fp := by
  refine ⟨⟨j⟩, ⟨⟨.formalI, false⟩, formal_i_is_not_substance, ?_⟩⟩
  intro h
  cases h.1

end MindAndWorld
