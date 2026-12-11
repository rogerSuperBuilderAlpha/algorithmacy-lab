/-
A concrete finite model.

Three objects and two atomic facts. Logical space has four worlds. The
ontology, a picture, names, a propositional sign, a thought, the N-operator,
probability, and one sign of each Tractarian class all inhabit this model.
The model is non-vacuous: the framework has an instance.
-/

import Tractatus.Ontology
import Tractatus.Picture
import Tractatus.Language
import Tractatus.Limits

namespace Tractatus
namespace Model

inductive Obj where
  | a
  | b
  | c
  deriving DecidableEq, Repr

inductive Fact where
  | ab
  | bc
  deriving DecidableEq, Repr

def chain : Fact → List Obj
  | .ab => [.a, .b]
  | .bc => [.b, .c]

def modelOntology : Ontology where
  Object := Obj
  AtomicFact := Fact
  chain := chain
  chain_linked := by
    intro s
    cases s <;> simp [chain]
  occurs := by
    intro o
    cases o with
    | a => exact ⟨.ab, List.Mem.head _⟩
    | b => exact ⟨.ab, List.Mem.tail _ (List.Mem.head _)⟩
    | c => exact ⟨.bc, List.Mem.tail _ (List.Mem.head _)⟩
  witnessObject := .a
  witnessFact := .ab
  decEqFact := inferInstance

def world00 : World modelOntology
  | .ab => false
  | .bc => false

def worldAB : World modelOntology
  | .ab => true
  | .bc => false

def worldBC : World modelOntology
  | .ab => false
  | .bc => true

def world11 : World modelOntology
  | .ab => true
  | .bc => true

theorem model_independence :
    ∃ w : World modelOntology, w .ab = true ∧ w .bc = false :=
  ⟨worldAB, rfl, rfl⟩

theorem model_four_worlds_differ :
    world00 ≠ worldAB ∧ worldAB ≠ worldBC ∧ worldAB ≠ world11 := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have := congrFun h .ab
    simp [world00, worldAB] at this
  · intro h
    have := congrFun h .ab
    simp [worldAB, worldBC] at this
  · intro h
    have := congrFun h .bc
    simp [worldAB, world11] at this

/-- 2.0233. `a` and `c` each occur in exactly one binary chain, and they are
distinct objects. -/
theorem same_form_distinct_objects :
    (∃ s, Obj.a ∈ chain s) ∧ (∃ s, Obj.c ∈ chain s) ∧ Obj.a ≠ Obj.c ∧
      (∀ s, Obj.a ∈ chain s → s = .ab) ∧
      (∀ s, Obj.c ∈ chain s → s = .bc) := by
  refine ⟨⟨.ab, List.Mem.head _⟩, ⟨.bc, List.Mem.tail _ (List.Mem.head _)⟩, ?_, ?_, ?_⟩
  · intro h; cases h
  · intro s hs
    cases s with
    | ab => rfl
    | bc => simp [chain] at hs
  · intro s hs
    cases s with
    | ab => simp [chain] at hs
    | bc => rfl

inductive Pix where
  | left
  | right
  deriving DecidableEq

def picAB : Picture modelOntology where
  Element := Pix
  coordination
    | .left => .a
    | .right => .b
  elements := [.left, .right]
  combined := by simp
  presented
    | .ab => true
    | .bc => false
  coordinated := by
    intro e _he
    cases e with
    | left => exact ⟨.ab, List.Mem.head _⟩
    | right => exact ⟨.ab, List.Mem.tail _ (List.Mem.head _)⟩

theorem pic_agrees_AB : agrees picAB.presented worldAB := by
  intro s
  cases s <;> rfl

theorem pic_true_in_AB : picAB.trueIn worldAB := pic_agrees_AB

theorem pic_false_in_00 : ¬ picAB.trueIn world00 := by
  intro h
  have := h .ab
  simp [picAB, world00] at this

theorem pic_false_in_BC : ¬ agrees picAB.presented worldBC := by
  intro h
  have := h .ab
  simp [picAB, worldBC] at this

def nameA : Name modelOntology := ⟨.a⟩
def nameB : Name modelOntology := ⟨.b⟩

theorem name_a_means_a : nameA.referent = Obj.a := rfl

def signHold : PropSign modelOntology where
  names := [nameA, nameB]
  linked := by simp
  projected
    | .ab => true
    | .bc => false

def signOther : PropSign modelOntology where
  names := [nameA, nameB]
  linked := by simp
  projected
    | .ab => false
    | .bc => true

/-- 3.142, 3.1432. The same names, differently projected, express different senses.
The combination's projection, not the bare list of names, carries the sense. -/
theorem same_names_different_sense :
    signHold.names = signOther.names ∧ signHold.projected ≠ signOther.projected := by
  refine ⟨rfl, ?_⟩
  intro h
  have := congrFun h .ab
  simp [signHold, signOther] at this

def sampleThought : Thought 2 where
  expr := .atom 0
  hasSense := by
    have h : eval (.atom (0 : Fin 2)) = elem 0 := by
      funext v
      simp [elem]
    rw [h]
    exact elem_significant 0

theorem sample_thought_not_tautology : ¬ tautology (eval sampleThought.expr) :=
  no_a_priori_true_thought sampleThought

def lawAnd : NaturalLaw 2 where
  statement := fun v => elem (0 : Fin 2) v && elem (1 : Fin 2) v
  contingent := by
    refine ⟨?_, ?_⟩
    · exact ⟨fun _ => true, by simp [elem]⟩
    · exact ⟨fun _ => false, by simp [elem]⟩

theorem model_law_is_contingent : significant lawAnd.statement :=
  lawAnd.contingent

/-- 4.464. The elementary proposition `p` is a significant sign. -/
def witnessSinnvoll : CandidateSign 2 := .expr (.atom 0)

/-- 4.461, 4.4611. Excluded middle is a senseless sign and denotes a proposition. -/
def witnessSinnlos : CandidateSign 2 := .expr (excludedMiddle 0)

/-- 4.461. The negation of excluded middle is a contradiction, so it is senseless. -/
def witnessContradiction : CandidateSign 2 := .expr (eNot (excludedMiddle 0))

/-- 6.54. An elucidation denotes no proposition. -/
def witnessUnsinnig : CandidateSign 2 := .elucidation

/-- A sign that is not an N-expression denotes no proposition. -/
def witnessIllFormed : CandidateSign 2 := .illFormed

/-- The three-object model contains a significant sign, a senseless tautology,
a senseless contradiction, and two nonsensical signs. -/
theorem model_three_classes :
    sinnvoll witnessSinnvoll ∧
      sinnlos witnessSinnlos ∧ ¬ unsinnig witnessSinnlos ∧
      sinnlos witnessContradiction ∧ ¬ unsinnig witnessContradiction ∧
      unsinnig witnessUnsinnig ∧ ¬ sinnlos witnessUnsinnig ∧ ¬ sinnvoll witnessUnsinnig ∧
      unsinnig witnessIllFormed ∧ ¬ sinnlos witnessIllFormed ∧
      ¬ sinnvoll witnessIllFormed := by
  have htaut := tautology_is_sinnlos_not_unsinnig (0 : Fin 2)
  have hcont := contradiction_is_sinnlos_not_unsinnig (0 : Fin 2)
  have hlad := throw_away_the_ladder (n := 2)
  have hill := ill_formed_is_unsinnig (n := 2)
  refine ⟨?_, ?_, ?_, ?_, ?_, hlad.1, hlad.2.1, hlad.2.2, hill.1, hill.2.1, hill.2.2⟩
  · unfold witnessSinnvoll
    exact atom_is_sinnvoll (0 : Fin 2)
  · unfold witnessSinnlos
    exact htaut.1.1
  · unfold witnessSinnlos
    exact htaut.1.2.1
  · unfold witnessContradiction
    exact hcont.1.1
  · unfold witnessContradiction
    exact hcont.1.2.1

/-- The framework has an instance. -/
theorem model_nonvacuous :
    (∃ w : World modelOntology, w .ab = true ∧ w .bc = false) ∧
      picAB.trueIn worldAB ∧
      ¬ picAB.trueIn world00 ∧
      groundCount 2 (elem (0 : Fin 2)) = 2 ∧
      groundCount 2 top = 4 ∧
      bipolar (elem (0 : Fin 2)) ∧
      tautology (eval (excludedMiddle (0 : Fin 2))) ∧
      ¬ Sayable (eval (excludedMiddle (0 : Fin 2))) ∧
      iterate Nat.succ 2 0 = 2 ∧
      signHold.names = signOther.names ∧
      signHold.projected .ab ≠ signOther.projected .ab := by
  refine ⟨model_independence, pic_true_in_AB, pic_false_in_00, ?_, ?_,
      elem_bipolar _, logic_is_tautology _, excluded_middle_not_sayable _,
      exponent_is_number 2, rfl, ?_⟩
  · simpa using groundCount_elem (0 : Fin 2)
  · simpa using number_of_truth_possibilities 2
  · simp [signHold, signOther]

end Model

end Tractatus

#guard Tractatus.eval (Tractatus.excludedMiddle (0 : Fin 1)) (fun _ => true) = true
#guard Tractatus.eval (Tractatus.excludedMiddle (0 : Fin 1)) (fun _ => false) = true
#guard Tractatus.isTautologyExpr (Tractatus.excludedMiddle (0 : Fin 1)) = true
#guard Tractatus.isTautologyExpr (Tractatus.NExpr.atom (0 : Fin 1)) = false
#guard Tractatus.groundCount 2 Tractatus.top = 4
#guard Tractatus.groundCount 2 (Tractatus.elem (0 : Fin 2)) = 2
#guard Tractatus.groundCount 2 (fun v =>
    Tractatus.elem (0 : Fin 2) v && Tractatus.elem (1 : Fin 2) v) = 1
#guard Tractatus.iterate Nat.succ 6 0 = 6
#guard Tractatus.eval (Tractatus.encode 1 (fun v => !(v 0))) (fun _ => false) = true
#guard Tractatus.eval (Tractatus.encode 1 (fun v => !(v 0))) (fun _ => true) = false
#guard (match Tractatus.denote
    (Tractatus.CandidateSign.expr (Tractatus.excludedMiddle (0 : Fin 1))) with
  | some _ => true
  | none => false)
#guard Tractatus.groundCount 1 (fun v =>
    Tractatus.eval (Tractatus.eNot (Tractatus.excludedMiddle (0 : Fin 1))) v) = 0
#guard (match Tractatus.denote
    (Tractatus.CandidateSign.elucidation : Tractatus.CandidateSign 1) with
  | none => true
  | some _ => false)
#guard (match Tractatus.denote
    (Tractatus.CandidateSign.illFormed : Tractatus.CandidateSign 1) with
  | none => true
  | some _ => false)
