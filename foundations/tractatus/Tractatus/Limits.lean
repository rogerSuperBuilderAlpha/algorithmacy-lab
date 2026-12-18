/-
Limits of language, logic, science, value, and speech (5.6–7).

The worlds of a language with `n` elementary propositions are the valuations of
those propositions. Logical propositions are tautologies and say nothing.
A law of nature, if it can be said, is a contingent truth-function. Value does
not add a coordinate to a valuation. A question, if it can be asked, has a
bipolar answer. What can be said is exactly what has bipolar sense.

Propositions, the values of N-expressions, are already part of the symbolism.
Among them, 4.464 calls the bipolar ones significant (*sinnvoll*) and 4.461
calls tautologies and contradictions senseless (*sinnlos*). 4.4611 says the
senseless ones are not nonsensical. Nonsense (*unsinnig*, 6.54) is a property
of signs that denote no truth-function. The ladder is one of those signs.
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

/-- 4.1212, 4.461. Excluded middle is senseless, and no elementary proposition
is that tautology. What the symbol shows is not said by an elementary
proposition. The nonsensical sign of 6.54 is `throw_away_the_ladder`. -/
theorem elucidation_transcends {n : Nat} (i : Fin n) :
    senseless (eval (excludedMiddle i)) ∧
      ¬ ∃ j : Fin n, eval (.atom j) = eval (excludedMiddle i) := by
  refine ⟨Or.inl (logic_is_tautology i), (shown_not_said i).2⟩

/-
## Candidate signs (4.461, 4.4611, 6.54)

`Proposition n` contains only truth-functions, so it cannot state nonsense.
A candidate sign is either a well-formed N-expression, which denotes its
truth-function and belongs to the symbolism, or a sign that denotes nothing.
-/

/-- A sign offered to the object language. `.expr` is well-formed. The other
two constructors are not truth-functions. -/
inductive CandidateSign (n : Nat) : Type where
  /-- A well-formed N-expression. It denotes `eval e` (4.4611). -/
  | expr : NExpr n → CandidateSign n
  /-- An elucidation that tries to say logical form, or that a sign is a
  tautology, or anything else that only shows itself (6.54). -/
  | elucidation : CandidateSign n
  /-- A sign that is not a propositional sign of this language. -/
  | illFormed : CandidateSign n

/-- The truth-function a sign denotes, if it is part of the symbolism. -/
def denote {n : Nat} : CandidateSign n → Option (Proposition n)
  | .expr e => some (eval e)
  | .elucidation => none
  | .illFormed => none

/-- 4.464. Significant: a well-formed sign whose truth-function is bipolar. -/
def sinnvoll {n : Nat} (s : CandidateSign n) : Prop :=
  ∃ e : NExpr n, s = .expr e ∧ significant (eval e)

/-- 4.461. Senseless: a well-formed sign whose truth-function is a tautology
or a contradiction. The sign is still part of the symbolism. -/
def sinnlos {n : Nat} (s : CandidateSign n) : Prop :=
  ∃ e : NExpr n, s = .expr e ∧ senseless (eval e)

/-- 4.4611, 6.54. Nonsensical: the sign denotes no proposition. -/
def unsinnig {n : Nat} (s : CandidateSign n) : Prop :=
  denote s = none

theorem expr_denotes {n : Nat} (e : NExpr n) :
    denote (.expr e) = some (eval e) := rfl

theorem expr_not_unsinnig {n : Nat} (e : NExpr n) : ¬ unsinnig (.expr e) := by
  intro h
  unfold unsinnig denote at h
  nomatch h

theorem senseless_expr_is_sinnlos {n : Nat} (e : NExpr n) (h : senseless (eval e)) :
    sinnlos (.expr e) ∧ ¬ unsinnig (.expr e) ∧ denote (.expr e) = some (eval e) :=
  ⟨⟨e, rfl, h⟩, expr_not_unsinnig e, expr_denotes e⟩

/-- An elementary proposition is a significant sign. -/
theorem atom_is_sinnvoll {n : Nat} (i : Fin n) : sinnvoll (.expr (.atom i)) :=
  ⟨.atom i, rfl, ⟨⟨fun _ => true, by simp⟩, ⟨fun _ => false, by simp⟩⟩⟩

theorem not_both_sinnvoll_sinnlos {n : Nat} (s : CandidateSign n) :
    ¬ (sinnvoll s ∧ sinnlos s) := by
  intro ⟨⟨_, he₁, hsig⟩, ⟨_, he₂, hsen⟩⟩
  cases he₁
  cases he₂
  exact senseless_not_significant _ hsen hsig

theorem not_both_sinnvoll_unsinnig {n : Nat} (s : CandidateSign n) :
    ¬ (sinnvoll s ∧ unsinnig s) := by
  intro ⟨⟨e, he, _⟩, hu⟩
  cases he
  exact expr_not_unsinnig e hu

theorem not_both_sinnlos_unsinnig {n : Nat} (s : CandidateSign n) :
    ¬ (sinnlos s ∧ unsinnig s) := by
  intro ⟨⟨e, he, _⟩, hu⟩
  cases he
  exact expr_not_unsinnig e hu

/-- Every candidate sign is exactly one of significant, senseless, or nonsensical. -/
theorem tractarian_trichotomy {n : Nat} (s : CandidateSign n) :
    (sinnvoll s ∨ sinnlos s ∨ unsinnig s) ∧
      ¬ (sinnvoll s ∧ sinnlos s) ∧
      ¬ (sinnvoll s ∧ unsinnig s) ∧
      ¬ (sinnlos s ∧ unsinnig s) := by
  refine ⟨?_, not_both_sinnvoll_sinnlos s, not_both_sinnvoll_unsinnig s,
      not_both_sinnlos_unsinnig s⟩
  cases s with
  | expr e =>
    rcases significant_or_senseless (eval e) with hs | hsens
    · exact Or.inl ⟨e, rfl, hs⟩
    · exact Or.inr (Or.inl ⟨e, rfl, hsens⟩)
  | elucidation => exact Or.inr (Or.inr rfl)
  | illFormed => exact Or.inr (Or.inr rfl)

/-- 4.461, 4.4611. Tautologies, including excluded middle, are senseless.
They denote a proposition, so they are not nonsensical. -/
theorem tautology_is_sinnlos_not_unsinnig {n : Nat} (i : Fin n) :
    (sinnlos (.expr (excludedMiddle i)) ∧
        ¬ unsinnig (.expr (excludedMiddle i)) ∧
        denote (.expr (excludedMiddle i)) = some (eval (excludedMiddle i))) ∧
      ∀ e : NExpr n, tautology (eval e) →
        sinnlos (.expr e) ∧ ¬ unsinnig (.expr e) ∧
          denote (.expr e) = some (eval e) := by
  refine ⟨senseless_expr_is_sinnlos _ (Or.inl (logic_is_tautology i)), ?_⟩
  intro e h
  exact senseless_expr_is_sinnlos e (Or.inl h)

/-- 4.461, 4.4611. The negation of excluded middle is a contradiction, hence
senseless, and every contradictory N-expression is senseless rather than
nonsensical. -/
theorem contradiction_is_sinnlos_not_unsinnig {n : Nat} (i : Fin n) :
    (sinnlos (.expr (eNot (excludedMiddle i))) ∧
        ¬ unsinnig (.expr (eNot (excludedMiddle i))) ∧
        denote (.expr (eNot (excludedMiddle i))) =
          some (eval (eNot (excludedMiddle i)))) ∧
      ∀ e : NExpr n, contradiction (eval e) →
        sinnlos (.expr e) ∧ ¬ unsinnig (.expr e) ∧
          denote (.expr e) = some (eval e) := by
  have hc : contradiction (eval (eNot (excludedMiddle i))) := by
    intro v
    simp [excludedMiddle]
  refine ⟨senseless_expr_is_sinnlos _ (Or.inr hc), ?_⟩
  intro e h
  exact senseless_expr_is_sinnlos e (Or.inr h)

/-- 4.461. A tautology has no bipolar sense, so it is not sayable. -/
theorem tautology_not_sayable {n : Nat} (p : Proposition n) (h : tautology p) :
    ¬ Sayable p :=
  senseless_not_significant _ (Or.inl h)

/-- 4.461. Excluded middle is not sayable. It is senseless, and 4.4611 keeps
it inside the symbolism. -/
theorem excluded_middle_not_sayable {n : Nat} (i : Fin n) :
    ¬ Sayable (eval (excludedMiddle i)) :=
  tautology_not_sayable _ (logic_is_tautology i)

theorem non_denoting_is_unsinnig {n : Nat} (s : CandidateSign n) (h : denote s = none) :
    unsinnig s ∧ ¬ sinnlos s ∧ ¬ sinnvoll s := by
  refine ⟨h, ?_, ?_⟩
  · intro ⟨_, he, _⟩
    rw [he] at h
    unfold denote at h
    nomatch h
  · intro ⟨_, he, _⟩
    rw [he] at h
    unfold denote at h
    nomatch h

/-- 6.54. The elucidation that tries to say what shows itself denotes no
proposition. It is nonsensical, hence neither senseless nor significant.
Throwing away the ladder discards this sign. The tautology stays a senseless
part of the symbolism. -/
theorem throw_away_the_ladder {n : Nat} :
    unsinnig (.elucidation : CandidateSign n) ∧
      ¬ sinnlos (.elucidation : CandidateSign n) ∧
      ¬ sinnvoll (.elucidation : CandidateSign n) :=
  non_denoting_is_unsinnig .elucidation rfl

/-- An ill-formed sign is nonsensical in the same way: it denotes nothing,
so it is neither senseless nor significant. -/
theorem ill_formed_is_unsinnig {n : Nat} :
    unsinnig (.illFormed : CandidateSign n) ∧
      ¬ sinnlos (.illFormed : CandidateSign n) ∧
      ¬ sinnvoll (.illFormed : CandidateSign n) :=
  non_denoting_is_unsinnig .illFormed rfl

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
