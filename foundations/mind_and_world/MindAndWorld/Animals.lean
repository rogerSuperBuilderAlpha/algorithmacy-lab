/-
Lecture VI, Rational and Other Animals (pp. 108–128), and Afterword Part IV
(pp. 181–188).

An animal can be perceptually sensitive and live in an environment, answering to
immediate biological imperatives, without orientation to objective reality.
A rational animal, initiated into a shared language, is oriented to a world.
Crediting the first sensitivity does not require Cartesian mechanism, and it does
not require factoring human experience into animal sensation plus a conceptual
overlay. That factoring is the Myth of the Given again.
-/

import MindAndWorld.Core

namespace MindAndWorld

inductive Life where
  | rational
  | other
  deriving DecidableEq, Repr

structure Creature where
  life : Life
  sentient : Bool
  worldOpen : Bool
  deriving DecidableEq, Repr

/-- Gadamer's environment: sentient, and not oriented to objective reality. -/
abbrev inEnvironment (c : Creature) : Prop :=
  c.sentient = true ∧ c.worldOpen = false

/-- Gadamer's world: sentient, and oriented to how things are. -/
abbrev inWorld (c : Creature) : Prop :=
  c.worldOpen = true ∧ c.sentient = true

/-- Cartesian mechanism: no sentience at all. -/
abbrev mechanism (c : Creature) : Prop := c.sentient = false

def mereAnimal : Creature := ⟨.other, true, false⟩

def humanAnimal : Creature := ⟨.rational, true, true⟩

def cartesianMachine : Creature := ⟨.other, false, false⟩

theorem animal_percept_in_the_realm_of_law :
    inRealmOfLaw ⟨false, .passive, false⟩ := rfl

theorem human_percept_in_the_space_of_reasons :
    inSpaceOfReasons ⟨true, .passive, true⟩ ∧ passiveActualization ⟨true, .passive, true⟩ :=
  ⟨rfl, ⟨rfl, rfl⟩⟩

theorem gadamer_distinction :
    inEnvironment mereAnimal ∧ inWorld humanAnimal :=
  ⟨⟨rfl, rfl⟩, ⟨rfl, rfl⟩⟩

/-- Perceptual sensitivity without conceptual openness to a world. -/
theorem proto_subjectivity :
    mereAnimal.sentient = true ∧ mereAnimal.worldOpen = false ∧ mereAnimal.life = .other :=
  ⟨rfl, rfl, rfl⟩

theorem avoids_mechanism : ¬ mechanism mereAnimal := by
  intro h
  cases h

theorem cartesian_denies_sentience : mechanism cartesianMachine := rfl

/-- Human experience split into a non-conceptual animal stratum and an overlay. -/
structure Factoring where
  stratumConceptual : Bool
  overlay : Bool
  deriving DecidableEq, Repr

def mythicFactoring : Factoring := ⟨false, true⟩

def mcdowellSensibility : Factoring := ⟨true, false⟩

abbrev isGivenFactoring (f : Factoring) : Prop :=
  f.stratumConceptual = false ∧ f.overlay = true

theorem factoring_is_given : isGivenFactoring mythicFactoring := ⟨rfl, rfl⟩

theorem human_sensibility_unfactored :
    mcdowellSensibility.stratumConceptual = true ∧ ¬ isGivenFactoring mcdowellSensibility := by
  refine ⟨rfl, ?_⟩
  intro h
  cases h.1

theorem animals_theorem :
    (mereAnimal.sentient = true ∧ mereAnimal.worldOpen = false ∧ mereAnimal.life = .other) ∧
      ¬ mechanism mereAnimal ∧
      inEnvironment mereAnimal ∧
      inWorld humanAnimal ∧
      ¬ isGivenFactoring mcdowellSensibility ∧
      isGivenFactoring mythicFactoring ∧
      mechanism cartesianMachine :=
  ⟨proto_subjectivity, avoids_mechanism, gadamer_distinction.1, gadamer_distinction.2,
    human_sensibility_unfactored.2, factoring_is_given, cartesian_denies_sentience⟩

/-- Afterword Part IV: animal sensitivity is not the non-conceptual base of human
experience. Humans are not machines, and neither are the other animals. -/
theorem sensitivity_is_not_the_given :
    (mereAnimal.sentient = true ∧ mereAnimal.worldOpen = false ∧ mereAnimal.life = .other) ∧
      ¬ inWorld mereAnimal ∧
      (inSpaceOfReasons ⟨true, .passive, true⟩ ∧
        passiveActualization ⟨true, .passive, true⟩) ∧
      ¬ isGivenFactoring mcdowellSensibility := by
  refine ⟨proto_subjectivity, ?_, human_percept_in_the_space_of_reasons,
      human_sensibility_unfactored.2⟩
  intro h
  cases h.1

end MindAndWorld
