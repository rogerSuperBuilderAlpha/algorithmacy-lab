/-
Limits of language, logic, science, value, and speech (5.6–7).

The worlds of a language with `n` elementary propositions are the valuations of
those propositions. Logical propositions are tautologies and say nothing.
A law of nature, if it can be said, is a contingent truth-function. Value does
not add a coordinate to a valuation. A question, if it can be asked, has a
bipolar answer. What can be said is exactly what has bipolar sense.
-/

import Tractatus.Truth
import Tractatus.Number

namespace Tractatus

/-- What can be said in the object language is a bipolar proposition. -/
def Sayable {n : Nat} (p : Proposition n) : Prop := significant p

/-- 5.6. The limits of the language are the elementary propositions it has.
Propositions agree on any two valuations that agree on those propositions,
and a valuation is exactly an assignment to them. -/
theorem language_limits_world {n : Nat} (p : Proposition n)
    (v₁ v₂ : Valuation n) (h : ∀ i, v₁ i = v₂ i) : p v₁ = p v₂ := by
  have : v₁ = v₂ := funext h
  subst this
  rfl

theorem world_of_the_language (n : Nat) : Valuation n = (Fin n → Bool) := rfl

/-- 6.4, 6.41. A sayable proposition supervenes on the facts. It distinguishes
fact-valuations, and valuations carry no further coordinate. -/
theorem sayable_supervenes_on_facts {n : Nat} (p : Proposition n) (h : Sayable p) :
    (∃ v, p v = true) ∧ (∃ v, p v = false) ∧
      (∀ v₁ v₂, (∀ i, v₁ i = v₂ i) → p v₁ = p v₂) :=
  ⟨h.1, h.2, fun v₁ v₂ hv => language_limits_world p v₁ v₂ hv⟩

/-- 6.42. A senseless proposition is not an ethical fact inside the language.
Ethics, where it is not a bipolar picture of facts, is not sayable. -/
theorem ethics_outside_the_facts {n : Nat} (p : Proposition n) (h : senseless p) :
    ¬ Sayable p :=
  senseless_not_significant p h

/-- 6.44. "How the world is" can vary. An elementary proposition is true in
some valuations and false in others. -/
theorem how_the_world_is {n : Nat} (i : Fin n) :
    ∃ v₁ v₂ : Valuation n, elem i v₁ ≠ elem i v₂ :=
  ⟨fun _ => true, fun _ => false, by simp [elem]⟩

/-- "That the world is" is the logical space, the type of valuations.
It does not depend on which valuation obtains. -/
theorem that_the_world_is {n : Nat} (_v : Valuation n) :
    Valuation n = (Fin n → Bool) := rfl

/-- 6.3. A law of nature, where it has sense, is a contingent proposition.
It is not a tautology. -/
structure NaturalLaw (n : Nat) where
  statement : Proposition n
  contingent : significant statement

theorem natural_law_is_not_logic {n : Nat} (L : NaturalLaw n) :
    ¬ tautology L.statement := by
  intro h
  exact senseless_not_significant _ (Or.inl h) L.contingent

theorem facts_are_contingent {n : Nat} (i : Fin n) : significant (elem i) :=
  elem_significant i

theorem logic_a_priori_science_contingent {n : Nat} (i : Fin n) (L : NaturalLaw n) :
    tautology (eval (excludedMiddle i)) ∧ significant L.statement :=
  ⟨logic_is_tautology i, L.contingent⟩

/-- 6.5. An expressible question has a bipolar answer. -/
structure Question (n : Nat) where
  answer : Proposition n
  sense : significant answer

theorem expressible_question_has_sense {n : Nat} (q : Question n) :
    significant q.answer :=
  q.sense

/-- The riddle, whose would-be answer is senseless, is not an expressible question. -/
theorem riddle_not_a_question {n : Nat} (p : Proposition n) (h : senseless p) :
    ¬ ∃ q : Question n, q.answer = p := by
  intro ⟨q, hq⟩
  have hs := q.sense
  rw [hq] at hs
  exact senseless_not_significant _ h hs

/-- 6.54. Excluded middle is a tautology. No elementary proposition is that
tautology. The elucidation lives in the metalanguage. -/
theorem elucidation_transcends {n : Nat} (i : Fin n) :
    senseless (eval (excludedMiddle i)) ∧
      ¬ ∃ j : Fin n, eval (.atom j) = eval (excludedMiddle i) := by
  refine ⟨Or.inl (logic_is_tautology i), (shown_not_said i).2⟩

/-- Throwing away the ladder: the object-language image of the logical
elucidation is senseless, so it is not sayable. -/
theorem throw_away_the_ladder {n : Nat} (i : Fin n) :
    ¬ Sayable (eval (excludedMiddle i)) :=
  senseless_not_significant _ (Or.inl (logic_is_tautology i))

/-- 7. What can be said is what has bipolar sense. Of a senseless proposition
the object language must be silent. -/
theorem limits_of_speech {n : Nat} (p : Proposition n) :
    Sayable p ↔ significant p :=
  Iff.rfl

theorem whereof_one_must_be_silent {n : Nat} (p : Proposition n) (h : senseless p) :
    ¬ Sayable p :=
  senseless_not_significant p h

theorem sayable_iff_not_senseless {n : Nat} (p : Proposition n) :
    Sayable p ↔ ¬ senseless p := by
  constructor
  · intro h hs
    exact whereof_one_must_be_silent p hs h
  · intro h
    rcases significant_or_senseless p with hp | hs
    · exact hp
    · exact absurd hs h

/-- 7, tied to bipolar sense. The sayable and the senseless exhaust the propositions,
and they do not overlap. -/
theorem speech_and_silence_partition {n : Nat} (p : Proposition n) :
    (Sayable p ∨ senseless p) ∧ ¬ (Sayable p ∧ senseless p) := by
  refine ⟨significant_or_senseless p, ?_⟩
  intro ⟨hsay, hsens⟩
  exact whereof_one_must_be_silent p hsens hsay

/-- 6.02 sits inside the same development: exponents of an operation obey addition.
Re-exported here so the general form and the number series meet in one file. -/
theorem numbers_as_exponents (k : Nat) : iterate Nat.succ k 0 = k :=
  exponent_is_number k

end Tractatus
