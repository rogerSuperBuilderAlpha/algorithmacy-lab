/-
Natural numbers as exponents of an operation (6.02, 6.021, 6.03).

Wittgenstein defines numbers as the exponents of a formal operation Ω.
`iterate Ω k x` is Ω applied k times to x. The successor, addition, and
multiplication laws are laws of iteration, and the ordinary natural numbers
are recovered by iterating the successor from zero.
-/

namespace Tractatus

def iterate {α : Type} (Ω : α → α) : Nat → α → α
  | 0, x => x
  | k + 1, x => Ω (iterate Ω k x)

theorem iterate_zero {α : Type} (Ω : α → α) (x : α) : iterate Ω 0 x = x := rfl

theorem iterate_succ {α : Type} (Ω : α → α) (k : Nat) (x : α) :
    iterate Ω (k + 1) x = Ω (iterate Ω k x) := rfl

/-- 6.02. `Ω⁰'x = x` and `Ω^{ν+1}'x = Ω'(Ω^ν'x)`. -/
theorem operation_exponent_equations {α : Type} (Ω : α → α) (k : Nat) (x : α) :
    iterate Ω 0 x = x ∧ iterate Ω (k + 1) x = Ω (iterate Ω k x) :=
  ⟨rfl, rfl⟩

theorem iterate_one {α : Type} (Ω : α → α) (x : α) : iterate Ω 1 x = Ω x := rfl

theorem iterate_two {α : Type} (Ω : α → α) (x : α) : iterate Ω 2 x = Ω (Ω x) := rfl

theorem iterate_add {α : Type} (Ω : α → α) (m n : Nat) (x : α) :
    iterate Ω (m + n) x = iterate Ω m (iterate Ω n x) := by
  induction m with
  | zero => rw [Nat.zero_add, iterate_zero]
  | succ m ih =>
    rw [Nat.succ_add]
    rw [iterate_succ Ω (m + n) x]
    rw [ih]
    rw [← iterate_succ Ω m (iterate Ω n x)]

theorem iterate_apply_comm {α : Type} (f : α → α) (n : Nat) (x : α) :
    iterate f n (f x) = f (iterate f n x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [iterate_succ, iterate_succ, ih]

theorem iterate_mul {α : Type} (Ω : α → α) (m n : Nat) (x : α) :
    iterate Ω (m * n) x = iterate (iterate Ω m) n x := by
  induction n generalizing x with
  | zero => simp [iterate, Nat.mul_zero]
  | succ n ih =>
    rw [Nat.mul_succ, iterate_add, ih (iterate Ω m x)]
    rw [iterate_apply_comm (iterate Ω m) n x]
    rw [← iterate_succ (iterate Ω m) n x]

theorem one_plus_one {α : Type} (Ω : α → α) (x : α) :
    iterate Ω (1 + 1) x = iterate Ω 2 x := rfl

theorem two_plus_two {α : Type} (Ω : α → α) (x : α) :
    iterate Ω (2 + 2) x = iterate Ω 4 x := rfl

theorem two_times_two {α : Type} (Ω : α → α) (x : α) :
    iterate Ω (2 * 2) x = iterate (iterate Ω 2) 2 x :=
  iterate_mul Ω 2 2 x

/-- Iterating the successor from zero yields the exponent. Numbers are exponents. -/
theorem exponent_is_number : ∀ k, iterate Nat.succ k 0 = k
  | 0 => rfl
  | k + 1 => by rw [iterate_succ, exponent_is_number k]

theorem successor_two : iterate Nat.succ 2 0 = 2 := exponent_is_number 2

theorem four_from_exponents : iterate Nat.succ (2 + 2) 0 = 4 := by
  rw [two_plus_two, exponent_is_number]

end Tractatus
