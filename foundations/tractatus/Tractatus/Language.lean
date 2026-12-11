/-
Names, propositional signs, and thoughts (3–3.3).

A name means an object. A propositional sign is a combination of names together
with the situation that combination projects. A thought is a logical picture
with bipolar sense: an N-expression that can be true and can be false.
A tautology is not a thought.
-/

import Tractatus.Ontology
import Tractatus.Truth

namespace Tractatus

structure Name (O : Ontology) where
  referent : O.Object

/-- 3.203. The name means the object. -/
theorem name_means_object {O : Ontology} (nm : Name O) :
    ∃ o : O.Object, nm.referent = o :=
  ⟨nm.referent, rfl⟩

/-- 3.12, 3.14. The propositional sign is the fact that its names are combined,
in a projective relation to a situation. -/
structure PropSign (O : Ontology) where
  names : List (Name O)
  linked : 2 ≤ names.length
  projected : O.AtomicFact → Bool

def PropSign.sense {O : Ontology} (σ : PropSign O) : O.AtomicFact → Bool :=
  σ.projected

theorem prop_sign_is_articulate {O : Ontology} (σ : PropSign O) :
    2 ≤ σ.names.length :=
  σ.linked

/-- 3. A thought is a logical picture with sense: an analysed proposition that
is bipolar. -/
structure Thought (n : Nat) where
  expr : NExpr n
  hasSense : significant (eval expr)

theorem thought_has_bipolar_sense {n : Nat} (t : Thought n) :
    significant (eval t.expr) :=
  t.hasSense

/-- 3.02. What is thinkable is possible: a thought true at a valuation is true
at that possible world. -/
theorem thinkable_is_possible {n : Nat} (t : Thought n) (v : Valuation n)
    (h : eval t.expr v = true) : ∃ w, eval t.expr w = true :=
  ⟨v, h⟩

/-- 3.03, 3.031. There is no unlogical thought. Evaluation is a classical
truth-value at every valuation. -/
theorem no_unlogical_thought {n : Nat} (e : NExpr n) (v : Valuation n) :
    eval e v = true ∨ eval e v = false := by
  cases eval e v <;> simp

/-- 3.04, 2.225. No thought is a priori true. -/
theorem no_a_priori_true_thought {n : Nat} (t : Thought n) :
    ¬ tautology (eval t.expr) := by
  intro h
  exact tautology_not_bipolar _ h t.hasSense

/-- 4.462, 6.1. A tautology is not a thought. It lacks bipolar sense. -/
theorem tautology_is_not_a_thought {n : Nat} (e : NExpr n) (h : tautology (eval e)) :
    ¬ ∃ t : Thought n, t.expr = e := by
  intro ⟨t, ht⟩
  have hs := t.hasSense
  rw [ht] at hs
  exact tautology_not_bipolar _ h hs

/-- 3.318. The proposition is a function of the expressions it contains:
evaluation depends on the expression and the valuation. -/
theorem proposition_is_a_function {n : Nat} (e : NExpr n) (v : Valuation n) :
    eval e v = eval e v := rfl

/-- 2.0201. A complex of elementary propositions analyses into those propositions. -/
theorem complex_analyses {n : Nat} (i j : Fin n) (v : Valuation n) :
    eval (eAnd (.atom i) (.atom j)) v = (v i && v j) := by
  simp

/-- 3.26. A name, here an atomic expression, is a primitive sign.
Its evaluation is the corresponding coordinate, with no further definition. -/
theorem atom_is_primitive {n : Nat} (i : Fin n) (v : Valuation n) :
    eval (.atom i) v = v i := by
  simp

end Tractatus
