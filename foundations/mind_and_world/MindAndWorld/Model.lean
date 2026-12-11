/-
A concrete finite model.

Two experiences and two judgments. The McDowellian framework justifies from
passive conceptual openness. The coherentist framework impacts and never
justifies. The Given framework asks a non-conceptual impact to justify.
Bald naturalism, rampant platonism, and the Cartesian animal-machine are the
other failed positions. `model_nonvacuous` records that the positive framework
and each countermodel are inhabited.
-/

import MindAndWorld.Core
import MindAndWorld.Oscillation
import MindAndWorld.Unboundedness
import MindAndWorld.NonConceptual
import MindAndWorld.SecondNature
import MindAndWorld.ActionAndSelf
import MindAndWorld.Animals
import MindAndWorld.Afterword

namespace MindAndWorld
namespace Model

inductive Scene where
  | look
  | glance
  deriving DecidableEq, Repr

inductive Claim where
  | colorJudgment
  | shapeJudgment
  deriving DecidableEq, Repr

def openExperience : Episode where
  conceptual := true
  mode := .passive
  worldDirected := true

def activeJudgment (world : Bool) : Episode where
  conceptual := true
  mode := .active
  worldDirected := world

def lawEpisode : Episode where
  conceptual := false
  mode := .passive
  worldDirected := false

def lookExp : PerceptualExperience where
  episode := openExperience
  receptive := rfl

def givenLook : PerceptualExperience where
  episode := lawEpisode
  receptive := rfl

theorem look_is_conceptual_intuition : isConceptualIntuition lookExp := ⟨rfl, rfl⟩

theorem given_look_not_conceptual : ¬ isConceptualIntuition givenLook := by
  intro h
  cases h.1

def colorClaim : EmpiricalJudgment where
  episode := activeJudgment true
  judging := ⟨rfl, rfl⟩
  purport := rfl

def mcdowellFW : Framework Scene Claim where
  experience := fun _ => openExperience
  judgment := fun _ => activeJudgment true
  justifies := fun e j =>
    match e, j with
    | .look, .colorJudgment => true
    | .glance, .shapeJudgment => true
    | _, _ => false
  impacts := fun e j =>
    match e, j with
    | .look, .colorJudgment => true
    | .glance, .shapeJudgment => true
    | _, _ => false
  external := fun _ => true

theorem mcdowell_sellars : sellars mcdowellFW := by
  intro e j h
  cases e with
  | look =>
    cases j with
    | colorJudgment => rfl
    | shapeJudgment => cases h
  | glance =>
    cases j with
    | colorJudgment => cases h
    | shapeJudgment => rfl

theorem mcdowell_kantian : KantianReceptivity mcdowellFW where
  passiveConceptual := by
    intro e _he
    cases e <;> exact ⟨rfl, rfl⟩
  constraint := by
    intro j _hj
    cases j with
    | colorJudgment => exact ⟨.look, rfl, rfl⟩
    | shapeJudgment => exact ⟨.glance, rfl, rfl⟩

theorem mcdowell_scope :
    ∀ e, mcdowellFW.external e = true →
      (mcdowellFW.experience e).conceptual = receptivityIsConceptual .withSecondNature := by
  intro e _he
  cases e <;> rfl

theorem mcdowell_not_bare : ¬ bareNature mcdowellFW :=
  scope_not_bare mcdowellFW mcdowell_scope .look rfl

theorem mcdowell_dissolves :
    minimalEmpiricism mcdowellFW ∧ ¬ mythOfTheGiven mcdowellFW ∧ ¬ coherentism mcdowellFW :=
  mcdowell_dissolution mcdowellFW mcdowell_kantian mcdowell_sellars ⟨.colorJudgment, rfl⟩

def coherentistFW : Framework Scene Claim where
  experience := fun _ => lawEpisode
  judgment := fun _ => activeJudgment true
  justifies := fun _ _ => false
  impacts := fun _ _ => true
  external := fun _ => true

theorem coherentist_is : coherentism coherentistFW := by
  intro _e _j _he
  rfl

theorem coherentist_sellars : sellars coherentistFW := by
  intro _e _j h
  cases h

theorem coherentist_bare : bareNature coherentistFW := by
  intro e _he
  cases e <;> rfl

theorem coherentist_world : ∃ j, (coherentistFW.judgment j).worldDirected = true :=
  ⟨.colorJudgment, rfl⟩

theorem coherentist_oscillates : ¬ minimalEmpiricism coherentistFW :=
  intolerable_oscillation coherentistFW coherentist_bare coherentist_sellars coherentist_world

theorem coherentist_exculpates :
    mereExculpation coherentistFW .look .colorJudgment :=
  ⟨rfl, rfl⟩

def givenFW : Framework Scene Claim where
  experience := fun _ => lawEpisode
  judgment := fun _ => activeJudgment true
  justifies := fun e j =>
    match e, j with
    | .look, .colorJudgment => true
    | .glance, .shapeJudgment => true
    | _, _ => false
  impacts := fun _ _ => true
  external := fun _ => true

theorem given_is_myth : mythOfTheGiven givenFW :=
  ⟨.look, .colorJudgment, rfl, rfl⟩

theorem given_bare : bareNature givenFW := by
  intro e _he
  cases e <;> rfl

theorem given_minimal : minimalEmpiricism givenFW := by
  intro j _hj
  cases j with
  | colorJudgment => exact ⟨.look, rfl, rfl⟩
  | shapeJudgment => exact ⟨.glance, rfl, rfl⟩

theorem given_not_sellars : ¬ sellars givenFW := by
  intro h
  exact myth_contradicts_sellars givenFW h given_is_myth

def formedHuman : Bildung := ⟨true, true⟩

theorem model_bildung : responsive formedHuman :=
  bildung_when_linked formedHuman rfl (fun _ => rfl)

/-- The positive framework is inhabited, and so is each failed position. -/
theorem model_nonvacuous :
    (sellars mcdowellFW ∧ minimalEmpiricism mcdowellFW ∧ ¬ bareNature mcdowellFW ∧
        ¬ mythOfTheGiven mcdowellFW ∧ ¬ coherentism mcdowellFW) ∧
      (coherentism coherentistFW ∧ sellars coherentistFW ∧ bareNature coherentistFW ∧
        ¬ minimalEmpiricism coherentistFW ∧
        mereExculpation coherentistFW .look .colorJudgment) ∧
      (mythOfTheGiven givenFW ∧ bareNature givenFW ∧ minimalEmpiricism givenFW ∧
        ¬ sellars givenFW) ∧
      (losesNormativity .bald ∧ losesAccess .rampant ∧ preservesBoth .secondNature ∧
        disenchanted .secondNature = false) ∧
      (mechanism cartesianMachine ∧ ¬ mechanism mereAnimal ∧ inEnvironment mereAnimal ∧
        inWorld humanAnimal) ∧
      (schemeContent .quine = true ∧ schemeContent .davidson = false ∧
        causalOnly .davidson = true ∧ restoresConstraint .mcdowell = true ∧
        schemeContent .mcdowell = false) ∧
      isConceptualIntuition lookExp ∧
      ¬ isConceptualIntuition givenLook ∧
      (∃ s : Fin 3, (demonstrative 3 s true).shade = s ∧ canJustify (demonstrative 3 s true)) ∧
      (∃ w : BeliefWorld 1, ¬ idealistCharge w) ∧
      depth .practice = 0 ∧
      paralogism (⟨.formalI, false⟩ : FirstPerson Claim) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact ⟨mcdowell_sellars, mcdowell_dissolves.1, mcdowell_not_bare,
      mcdowell_dissolves.2.1, mcdowell_dissolves.2.2⟩
  · exact ⟨coherentist_is, coherentist_sellars, coherentist_bare, coherentist_oscillates,
      coherentist_exculpates⟩
  · exact ⟨given_is_myth, given_bare, given_minimal, given_not_sellars⟩
  · exact ⟨bald_loses_normativity, rampant_loses_access, second_nature_preserves.1,
      second_nature_preserves.2⟩
  · exact ⟨cartesian_denies_sentience, avoids_mechanism, gadamer_distinction.1,
      gadamer_distinction.2⟩
  · exact ⟨rfl, rfl, rfl, rfl, rfl⟩
  · exact look_is_conceptual_intuition
  · exact given_look_not_conceptual
  · exact ⟨(0 : Fin 3), rfl, rfl⟩
  · exact not_idealism (fun (_ : Fin 1) => true)
  · rfl
  · exact formal_i_is_not_substance

end Model

end MindAndWorld

#guard MindAndWorld.Model.mcdowellFW.justifies .look .colorJudgment = true
#guard MindAndWorld.Model.mcdowellFW.justifies .look .shapeJudgment = false
#guard (MindAndWorld.Model.mcdowellFW.experience .look).conceptual = true
#guard (MindAndWorld.Model.mcdowellFW.experience .look).mode = .passive
#guard (MindAndWorld.Model.mcdowellFW.judgment .colorJudgment).mode = .active
#guard MindAndWorld.position MindAndWorld.Model.mcdowellFW .look .colorJudgment =
  .conceptualOpenness
#guard MindAndWorld.Model.coherentistFW.justifies .look .colorJudgment = false
#guard MindAndWorld.Model.coherentistFW.impacts .glance .shapeJudgment = true
#guard MindAndWorld.position MindAndWorld.Model.coherentistFW .look .colorJudgment = .coherentist
#guard (MindAndWorld.Model.givenFW.experience .look).conceptual = false
#guard MindAndWorld.Model.givenFW.justifies .look .colorJudgment = true
#guard MindAndWorld.position MindAndWorld.Model.givenFW .look .colorJudgment = .given
#guard MindAndWorld.suiGeneris .bald = false
#guard MindAndWorld.humanAccess .rampant = false
#guard MindAndWorld.suiGeneris .secondNature = true
#guard MindAndWorld.humanAccess .secondNature = true
#guard MindAndWorld.disenchanted .secondNature = false
#guard MindAndWorld.schemeContent .quine = true
#guard MindAndWorld.schemeContent .mcdowell = false
#guard MindAndWorld.restoresConstraint .davidson = false
#guard MindAndWorld.restoresConstraint .mcdowell = true
#guard MindAndWorld.causalOnly .davidson = true
#guard (MindAndWorld.demonstrative 3 (1 : Fin 3) true).inRepertoire = true
#guard (MindAndWorld.demonstrative 3 (1 : Fin 3) false).inRepertoire = false
#guard (MindAndWorld.evans 3 (1 : Fin 3)).inRepertoire = false
#guard MindAndWorld.regresses .interpretation = true
#guard MindAndWorld.regresses .mastery = false
#guard MindAndWorld.graspInReasons .mindless = false
#guard MindAndWorld.mereAnimal.sentient = true
#guard MindAndWorld.mereAnimal.worldOpen = false
#guard MindAndWorld.cartesianMachine.sentient = false
#guard MindAndWorld.humanAnimal.worldOpen = true
#guard MindAndWorld.actualization .sensibility = .passive
#guard MindAndWorld.actualization .movement = .active
#guard MindAndWorld.depth .practice = 0
#guard MindAndWorld.depth (.byInterpretation .practice) = 1
#guard MindAndWorld.scrutiny (⟨⟨fun (_ : Fin 1) => true, true⟩, false⟩ : MindAndWorld.BeliefWorld 1) =
  true
