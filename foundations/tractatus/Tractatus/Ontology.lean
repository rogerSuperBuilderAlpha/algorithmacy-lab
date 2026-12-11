/-
The ontology of the *Tractatus* (propositions 1–2.063).

Objects are simple. An atomic fact is a chain of at least two objects. A world is a
determination, for every atomic fact, of whether it obtains. Logical space is the
type of all such determinations, so distinct atomic facts are logically independent.
Substance is the stock of objects and possible atomic facts, and it does not vary
with which world is actual.
-/

namespace Tractatus

/-- A Tractarian ontology: simple objects, and the atomic facts that can be
configured from them. -/
structure Ontology where
  Object : Type
  AtomicFact : Type
  /-- The chain of objects that constitutes an atomic fact (2.03, 2.031). -/
  chain : AtomicFact → List Object
  /-- A combination, not a bare object (2.01, 2.03). -/
  chain_linked : ∀ s, 2 ≤ (chain s).length
  /-- Every object can occur in some atomic fact (2.011, 2.012, 2.014). -/
  occurs : ∀ o : Object, ∃ s : AtomicFact, o ∈ chain s
  witnessObject : Object
  witnessFact : AtomicFact
  decEqFact : DecidableEq AtomicFact

/-- The form of an object is the possibility of its occurrence in atomic facts (2.0141). -/
def objectForm (O : Ontology) (o : O.Object) (s : O.AtomicFact) : Prop :=
  o ∈ O.chain s

/-- The structure of an atomic fact is the way its objects hang together (2.032). -/
def structureOf (O : Ontology) (s : O.AtomicFact) : List O.Object :=
  O.chain s

/-- The form of an atomic fact is the possibility of that structure (2.033). -/
def formOf (O : Ontology) (s : O.AtomicFact) : Nat :=
  (O.chain s).length

/-- A world assigns to each atomic fact whether it obtains.
Logical space is this type (1.13, 2.11). -/
abbrev World (O : Ontology) := O.AtomicFact → Bool

abbrev LogicalSpace (O : Ontology) := World O

/-- Substance is the objects, fixed independently of what is the case (2.021, 2.024). -/
abbrev Substance (O : Ontology) := O.Object

def objectParts (O : Ontology) (_o : O.Object) : List O.Object := []

/-- Set the obtaining of one atomic fact and leave every other fact as in `w`. -/
def setFact {O : Ontology} (w : World O) (s : O.AtomicFact) (b : Bool) : World O :=
  fun t => @ite Bool (t = s) (O.decEqFact t s) b (w t)

@[simp] theorem setFact_self {O : Ontology} (w : World O) (s : O.AtomicFact) (b : Bool) :
    setFact w s b s = b := by
  simp [setFact]

@[simp] theorem setFact_other {O : Ontology} (w : World O) (s t : O.AtomicFact) (b : Bool)
    (h : t ≠ s) : setFact w s b t = w t := by
  simp [setFact, h]

/-- 2.02. An object has no constituents. An atomic fact does. -/
theorem object_simple (O : Ontology) (o : O.Object) : objectParts O o = [] := rfl

theorem atomic_fact_is_compound (O : Ontology) (s : O.AtomicFact) :
    2 ≤ (O.chain s).length :=
  O.chain_linked s

theorem form_is_possibility_of_structure (O : Ontology) (s : O.AtomicFact) :
    formOf O s = (structureOf O s).length := rfl

theorem object_form_is_possible_occurrence (O : Ontology) (o : O.Object) :
    objectForm O o = fun s => o ∈ O.chain s := rfl

theorem every_object_can_occur (O : Ontology) (o : O.Object) :
    ∃ s, objectForm O o s :=
  O.occurs o

/-- 2.0122. Independence of an object is a connection with the space of atomic facts:
there is no object outside that space. -/
theorem independence_is_connection (O : Ontology) (o : O.Object) :
    ∃ s, o ∈ O.chain s :=
  O.occurs o

/-- 2.013. The space of obtaining facts may be empty, and the object still has its form. -/
theorem space_may_be_empty (O : Ontology) (o : O.Object) :
    (∀ s, (fun _ : O.AtomicFact => false) s = false) ∧ ∃ s, objectForm O o s :=
  ⟨fun _ => rfl, O.occurs o⟩

/-- 2.0124, 2.026. Given the ontology, the possible atomic facts are given,
and they do not depend on which world is actual. -/
theorem objects_given_facts_given (O : Ontology) (_w : World O) :
    Nonempty O.AtomicFact :=
  ⟨O.witnessFact⟩

theorem substance_exists (O : Ontology) (_w : World O) : Nonempty (Substance O) :=
  ⟨O.witnessObject⟩

theorem substance_independent_of_facts (O : Ontology) (_w : World O) :
    Substance O = O.Object := rfl

/-- 2.025. Substance is form and content: there are objects, and there are possible facts. -/
theorem substance_is_form_and_content (O : Ontology) :
    Nonempty (Substance O) ∧ Nonempty O.AtomicFact :=
  ⟨⟨O.witnessObject⟩, ⟨O.witnessFact⟩⟩

/-- 2.027, 2.0271. The chain of an atomic fact is fixed across worlds.
Whether that atomic fact obtains is not. -/
theorem object_fixed_configuration_variable (O : Ontology) (s : O.AtomicFact) :
    (∀ _w₁ _w₂ : World O, O.chain s = O.chain s) ∧
      ∃ w₁ w₂ : World O, w₁ s ≠ w₂ s := by
  refine ⟨fun _ _ => rfl, fun _ => false, fun _ => true, ?_⟩
  simp

/-- 1. The world decides every atomic fact. -/
theorem world_is_what_is_the_case (O : Ontology) (w : World O) (s : O.AtomicFact) :
    w s = true ∨ w s = false := by
  cases w s <;> simp

/-- 1.12, 2.05. Which atomic facts obtain determines which do not. -/
theorem nonexistence_determined (O : Ontology) (w : World O) (s : O.AtomicFact) :
    w s = false ↔ ¬ w s = true := by
  cases w s <;> simp

/-- 1.11, 2.04. Worlds that agree on every atomic fact are the same world. -/
theorem worlds_extensional (O : Ontology) (w₁ w₂ : World O)
    (h : ∀ s, w₁ s = w₂ s) : w₁ = w₂ :=
  funext h

/-- 2.04, 2.063. The totality of obtaining atomic facts is the world. -/
theorem totality_is_the_world (O : Ontology) (w₁ w₂ : World O)
    (h : ∀ s, (w₁ s = true) ↔ (w₂ s = true)) : w₁ = w₂ := by
  funext s
  cases h1 : w₁ s <;> cases h2 : w₂ s <;> simp_all

/-- 2. A fact, in the narrow sense, is an atomic fact that obtains in a world. -/
structure ObtainedFact (O : Ontology) (w : World O) where
  fact : O.AtomicFact
  obtains : w fact = true

theorem fact_is_obtaining (O : Ontology) (w : World O) (s : O.AtomicFact)
    (h : w s = true) : ∃ f : ObtainedFact O w, f.fact = s :=
  ⟨⟨s, h⟩, rfl⟩

/-- 2.06. Reality is which atomic facts exist and which do not. -/
structure Reality (O : Ontology) where
  world : World O

theorem reality_is_partition (O : Ontology) (r : Reality O) (s : O.AtomicFact) :
    (r.world s = true ∨ r.world s = false) ∧ ¬ (r.world s = true ∧ r.world s = false) := by
  cases r.world s <;> simp

/-- 1.21, 2.061. Either value of one atomic fact can be combined with any
determination of the others. -/
theorem atomic_facts_independent (O : Ontology) (s t : O.AtomicFact) (hne : s ≠ t)
    (rest : World O) :
    ∃ wT wF : World O,
      wT s = true ∧ wF s = false ∧
      (∀ u, u ≠ s → wT u = rest u) ∧
      (∀ u, u ≠ s → wF u = rest u) ∧
      wT t = rest t ∧ wF t = rest t := by
  refine ⟨setFact rest s true, setFact rest s false, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp
  · simp
  · intro u hu; simp [hu]
  · intro u hu; simp [hu]
  · simp [hne.symm]
  · simp [hne.symm]

/-- 2.062. From the obtaining of one atomic fact nothing follows about another. -/
theorem no_inference_from_atomic_fact (O : Ontology) (s t : O.AtomicFact) (hne : s ≠ t) :
    (∃ w : World O, w s = true ∧ w t = false) ∧
      (∃ w : World O, w s = true ∧ w t = true) ∧
      (∃ w : World O, w s = false ∧ w t = true) := by
  refine ⟨⟨setFact (fun _ => false) s true, ?_, ?_⟩,
          ⟨fun _ => true, rfl, rfl⟩,
          ⟨setFact (fun _ => true) s false, ?_, ?_⟩⟩
  · simp
  · simp [hne.symm]
  · simp
  · simp [hne.symm]

/-- Obtaining is external: it varies with the world (4.123, read back onto 2.0271). -/
theorem obtaining_is_external (O : Ontology) (s : O.AtomicFact) :
    ∃ w₁ w₂ : World O, w₁ s = true ∧ w₂ s = false :=
  ⟨fun _ => true, fun _ => false, rfl, rfl⟩

/-- The form of an object does not mention a world (2.023, 2.024). -/
theorem form_independent_of_world (O : Ontology) (o : O.Object) (s : O.AtomicFact)
    (_w : World O) : objectForm O o s ↔ o ∈ O.chain s :=
  Iff.rfl

/-- 2.0231. The ontology fixes form. A material difference is a difference in
which configurations obtain. -/
theorem material_difference_is_configurational (O : Ontology) (s : O.AtomicFact) :
    ∃ w₁ w₂ : World O, w₁ s ≠ w₂ s :=
  ⟨fun _ => false, fun _ => true, by simp⟩

end Tractatus
