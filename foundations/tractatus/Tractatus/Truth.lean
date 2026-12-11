/-
Propositions as truth-functions (4–5.5), Wittgenstein's N-operator, entailment,
and probability as a ratio of truth-grounds (5.1, 5.15).

An elementary proposition is a coordinate of a valuation. A proposition is a
Boolean function of those coordinates. N(ξ̄) is joint negation. Every truth-function
is the evaluation of some N-expression: that is the general form of a proposition (6)
and the functional completeness of N (5.5).
-/

namespace Tractatus

abbrev Valuation (n : Nat) := Fin n → Bool

/-- A proposition is a truth-function of `n` elementary propositions (5). -/
abbrev Proposition (n : Nat) := Valuation n → Bool

def tautology {n : Nat} (p : Proposition n) : Prop := ∀ v, p v = true

def contradiction {n : Nat} (p : Proposition n) : Prop := ∀ v, p v = false

/-- Bipolarity: the proposition can be true and can be false. This is sense. -/
def bipolar {n : Nat} (p : Proposition n) : Prop :=
  (∃ v, p v = true) ∧ (∃ v, p v = false)

/-- A significant proposition has bipolar sense (4.464, sinnvolle Satz). -/
def significant {n : Nat} (p : Proposition n) : Prop := bipolar p

/-- A tautology or a contradiction is senseless (4.461, sinnlos). -/
def senseless {n : Nat} (p : Proposition n) : Prop := tautology p ∨ contradiction p

/-- Truth-grounds of `p` are the valuations at which `p` is true (5.101, 5.15).
Entailment is inclusion of truth-grounds (5.11). -/
def entails {n : Nat} (p q : Proposition n) : Prop :=
  ∀ v, p v = true → q v = true

def top {n : Nat} : Proposition n := fun _ => true

def bot {n : Nat} : Proposition n := fun _ => false

/-- The elementary proposition that says the `i`-th atomic fact obtains (4.21). -/
def elem {n : Nat} (i : Fin n) : Proposition n := fun v => v i

def val0 : Valuation 0 := fun i => i.elim0

theorem val0_unique (v : Valuation 0) : v = val0 := by
  funext i
  exact i.elim0

theorem top_tautology {n : Nat} : tautology (top : Proposition n) := fun _ => rfl

theorem bot_contradiction {n : Nat} : contradiction (bot : Proposition n) := fun _ => rfl

theorem elem_bipolar {n : Nat} (i : Fin n) : bipolar (elem i) :=
  ⟨⟨fun _ => true, rfl⟩, ⟨fun _ => false, rfl⟩⟩

theorem elem_significant {n : Nat} (i : Fin n) : significant (elem i) :=
  elem_bipolar i

theorem tautology_not_bipolar {n : Nat} (p : Proposition n) (h : tautology p) : ¬ bipolar p := by
  intro hb
  obtain ⟨v, hv⟩ := hb.2
  have ht := h v
  rw [hv] at ht
  cases ht

theorem contradiction_not_bipolar {n : Nat} (p : Proposition n) (h : contradiction p) :
    ¬ bipolar p := by
  intro hb
  obtain ⟨v, hv⟩ := hb.1
  have hc := h v
  rw [hv] at hc
  cases hc

theorem entails_refl {n : Nat} (p : Proposition n) : entails p p := fun _ hv => hv

theorem entails_trans {n : Nat} {p q r : Proposition n}
    (hpq : entails p q) (hqr : entails q r) : entails p r :=
  fun v hv => hqr v (hpq v hv)

theorem tautology_entailed_by_all {n : Nat} (p q : Proposition n) (h : tautology q) :
    entails p q :=
  fun v _ => h v

theorem contradiction_entails_all {n : Nat} (p q : Proposition n) (h : contradiction p) :
    entails p q := by
  intro v hv
  have hc := h v
  rw [hv] at hc
  cases hc

/-- 5.141. Same truth-conditions, same proposition, as far as entailment can see. -/
theorem same_truth_conditions {n : Nat} (p q : Proposition n) :
    (∀ v, p v = q v) ↔ (entails p q ∧ entails q p) := by
  constructor
  · intro h
    exact ⟨fun v hv => by rw [← h v]; exact hv, fun v hv => by rw [h v]; exact hv⟩
  · intro ⟨hpq, hqp⟩ v
    cases hp : p v <;> cases hq : q v <;> simp_all [entails]

theorem obtaining_external {n : Nat} (i : Fin n) :
    ∃ v₁ v₂ : Valuation n, elem i v₁ = true ∧ elem i v₂ = false :=
  ⟨fun _ => true, fun _ => false, rfl, rfl⟩

/-
## The N-operator

`N` of a list of propositions is their joint negation (5.5): true exactly when
every member is false. `N` of the empty list is the constant true.
-/

mutual
inductive NExpr : Nat → Type where
  | atom : Fin n → NExpr n
  | N : NList n → NExpr n

inductive NList : Nat → Type where
  | nil : NList n
  | cons : NExpr n → NList n → NList n
end

mutual
def eval : {n : Nat} → NExpr n → Valuation n → Bool
  | _, .atom i, v => v i
  | _, .N ps, v => evalList ps v

def evalList : {n : Nat} → NList n → Valuation n → Bool
  | _, .nil, _ => true
  | _, .cons e es, v => !(eval e v) && evalList es v
end

@[simp] theorem eval_atom {n : Nat} (i : Fin n) (v : Valuation n) :
    eval (.atom i) v = v i := by
  unfold eval
  rfl

@[simp] theorem eval_N {n : Nat} (ps : NList n) (v : Valuation n) :
    eval (.N ps) v = evalList ps v := by
  unfold eval
  rfl

@[simp] theorem evalList_nil {n : Nat} (v : Valuation n) :
    evalList (.nil : NList n) v = true := by
  unfold evalList
  rfl

@[simp] theorem evalList_cons {n : Nat} (e : NExpr n) (es : NList n) (v : Valuation n) :
    evalList (.cons e es) v = (!(eval e v) && evalList es v) := by
  simp [evalList]

def eTrue {n : Nat} : NExpr n := .N .nil

def eFalse {n : Nat} : NExpr n := .N (.cons eTrue .nil)

def eNot {n : Nat} (e : NExpr n) : NExpr n := .N (.cons e .nil)

/-- `N` of two propositions is their joint negation, which is NOR. -/
def eNor {n : Nat} (a b : NExpr n) : NExpr n :=
  .N (.cons a (.cons b .nil))

def eOr {n : Nat} (a b : NExpr n) : NExpr n := eNot (eNor a b)

def eAnd {n : Nat} (a b : NExpr n) : NExpr n := eNor (eNot a) (eNot b)

def eImp {n : Nat} (a b : NExpr n) : NExpr n := eOr (eNot a) b

def eIff {n : Nat} (a b : NExpr n) : NExpr n := eAnd (eImp a b) (eImp b a)

def ofList {n : Nat} : List (NExpr n) → NList n
  | [] => .nil
  | e :: es => .cons e (ofList es)

/-- Wittgenstein's `N(ξ̄)` (5.5). -/
def jointNeg {n : Nat} (ps : NList n) : NExpr n := .N ps

@[simp] theorem eval_true {n : Nat} (v : Valuation n) :
    eval (eTrue : NExpr n) v = true := by
  simp [eTrue]

@[simp] theorem eval_false {n : Nat} (v : Valuation n) :
    eval (eFalse : NExpr n) v = false := by
  simp [eFalse]

@[simp] theorem eval_not {n : Nat} (e : NExpr n) (v : Valuation n) :
    eval (eNot e) v = !(eval e v) := by
  simp [eNot, Bool.and_true]

@[simp] theorem eval_nor {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eNor a b) v = (!(eval a v) && !(eval b v)) := by
  simp [eNor, Bool.and_true]

@[simp] theorem eval_or {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eOr a b) v = (eval a v || eval b v) := by
  simp [eOr]

@[simp] theorem eval_and {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eAnd a b) v = (eval a v && eval b v) := by
  simp [eAnd]

theorem eval_imp_bool {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eImp a b) v = (!(eval a v) || eval b v) := by
  simp [eImp]

@[simp] theorem eval_imp {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eImp a b) v = (!(eval a v) || eval b v) :=
  eval_imp_bool a b v

@[simp] theorem eval_iff {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eIff a b) v = (eval a v == eval b v) := by
  simp only [eIff, eval_and, eval_imp]
  cases eval a v <;> cases eval b v <;> rfl

/-- Negation, conjunction, disjunction, implication, and the biconditional
are N-expressions. -/
theorem connectives_from_N {n : Nat} (a b : NExpr n) (v : Valuation n) :
    eval (eNot a) v = !(eval a v) ∧
    eval (eAnd a b) v = (eval a v && eval b v) ∧
    eval (eOr a b) v = (eval a v || eval b v) ∧
    eval (eImp a b) v = (!(eval a v) || eval b v) ∧
    eval (eIff a b) v = (eval a v == eval b v) := by
  simp

/-- Extend a valuation by one elementary proposition, without `Fin.lastCases`. -/
def extend {n : Nat} (b : Bool) (v : Valuation n) : Valuation (n + 1) :=
  fun i => if h : i.val < n then v ⟨i.val, h⟩ else b

def restrict {n : Nat} (v : Valuation (n + 1)) : Valuation n :=
  fun i => v i.castSucc

theorem extend_last {n : Nat} (b : Bool) (v : Valuation n) :
    extend b v (Fin.last n) = b := by
  unfold extend
  have hnot : ¬ (Fin.last n).val < n := by
    simp [Fin.last, Nat.lt_irrefl]
  rw [dite_eq_right hnot]

theorem extend_castSucc {n : Nat} (b : Bool) (v : Valuation n) (i : Fin n) :
    extend b v i.castSucc = v i := by
  unfold extend
  have hlt : i.castSucc.val < n := i.isLt
  rw [dite_eq_left hlt]
  apply congrArg v
  apply Fin.ext
  rfl

theorem restrict_extend {n : Nat} (b : Bool) (v : Valuation n) :
    restrict (extend b v) = v := by
  funext i
  unfold restrict
  rw [extend_castSucc]

theorem extend_restrict {n : Nat} (v : Valuation (n + 1)) :
    extend (v (Fin.last n)) (restrict v) = v := by
  funext i
  unfold extend restrict
  by_cases h : i.val < n
  · rw [dite_eq_left h]
    apply congrArg v
    rw [Fin.ext_iff, Fin.val_castSucc]
  · rw [dite_eq_right h]
    have hval : i.val = n := by
      have hle : n ≤ i.val := Nat.not_lt.mp h
      have hlt : i.val < n + 1 := i.isLt
      rcases Nat.eq_or_lt_of_le hle with heq | hgt
      · exact heq.symm
      · exact absurd hlt (Nat.not_lt.mpr (Nat.succ_le_of_lt hgt))
    have hilast : i = Fin.last n := by
      rw [Fin.ext_iff]
      simp [Fin.last, hval]
    rw [hilast]

theorem eq_extend_of_last {n : Nat} (v : Valuation (n + 1)) (b : Bool)
    (hb : v (Fin.last n) = b) : extend b (restrict v) = v := by
  rw [← hb]
  exact extend_restrict v

mutual
def lift : {n : Nat} → NExpr n → NExpr (n + 1)
  | _, .atom i => .atom i.castSucc
  | _, .N ps => .N (liftList ps)

def liftList : {n : Nat} → NList n → NList (n + 1)
  | _, .nil => .nil
  | _, .cons e es => .cons (lift e) (liftList es)
end

mutual
theorem lift_eval {n : Nat} (b : Bool) (v : Valuation n) :
    ∀ e : NExpr n, eval (lift e) (extend b v) = eval e v
  | .atom i => by
      simp only [lift, eval_atom]
      exact extend_castSucc b v i
  | .N ps => by
      simp only [lift, eval_N]
      exact liftList_eval b v ps

theorem liftList_eval {n : Nat} (b : Bool) (v : Valuation n) :
    ∀ ps : NList n, evalList (liftList ps) (extend b v) = evalList ps v
  | .nil => by simp [liftList]
  | .cons e es => by
      simp only [liftList, evalList_cons, lift_eval b v e, liftList_eval b v es]
end

/-- Canonical N-expression for an arbitrary truth-function, by Shannon expansion
on the last elementary proposition. -/
def encode : (n : Nat) → Proposition n → NExpr n
  | 0, f => if f val0 then eTrue else eFalse
  | n + 1, f =>
      let x : NExpr (n + 1) := .atom (Fin.last n)
      let e0 := lift (encode n (fun u => f (extend false u)))
      let e1 := lift (encode n (fun u => f (extend true u)))
      eOr (eAnd (eNot x) e0) (eAnd x e1)

theorem encode_correct : ∀ {n : Nat} (f : Proposition n) (v : Valuation n),
    eval (encode n f) v = f v
  | 0, f, v => by
    rw [val0_unique v]
    cases hf : f val0 with
    | false => simp [encode, hf]
    | true => simp [encode, hf]
  | n + 1, f, v => by
    simp only [encode]
    have hx : eval (.atom (Fin.last n)) v = v (Fin.last n) := by simp
    have h0 : eval (lift (encode n (fun u => f (extend false u)))) v =
        f (extend false (restrict v)) := by
      rw [← extend_restrict v]
      rw [lift_eval]
      rw [encode_correct]
      rw [restrict_extend]
    have h1 : eval (lift (encode n (fun u => f (extend true u)))) v =
        f (extend true (restrict v)) := by
      rw [← extend_restrict v]
      rw [lift_eval]
      rw [encode_correct]
      rw [restrict_extend]
    have hstep :
        eval (eOr (eAnd (eNot (.atom (Fin.last n)))
            (lift (encode n (fun u => f (extend false u)))))
          (eAnd (.atom (Fin.last n))
            (lift (encode n (fun u => f (extend true u)))))) v =
        ((! (v (Fin.last n)) && f (extend false (restrict v))) ||
          (v (Fin.last n) && f (extend true (restrict v)))) := by
      simp [hx, h0, h1]
    rw [hstep]
    cases hb : v (Fin.last n) with
    | false =>
      simp
      have := eq_extend_of_last v false hb
      simp [this]
    | true =>
      simp
      have := eq_extend_of_last v true hb
      simp [this]

/-- 5.5 and 6. Every truth-function is generated by successive application of N
to elementary propositions. -/
theorem n_operator_complete {n : Nat} (f : Proposition n) :
    ∃ e : NExpr n, ∀ v, eval e v = f v :=
  ⟨encode n f, encode_correct f⟩

theorem general_form {n : Nat} (f : Proposition n) :
    ∃ e : NExpr n, ∀ v, eval e v = f v :=
  n_operator_complete f

/-- 3.25. The expression `encode n (eval e)` is a canonical complete analysis
of the truth-function of `e`. -/
theorem canonical_analysis {n : Nat} (e : NExpr n) :
    ∀ v, eval (encode n (eval e)) v = eval e v :=
  encode_correct (eval e)

theorem n_expr_determines_one_truth_function {n : Nat} (e : NExpr n) :
    ∃ f : Proposition n, eval e = f :=
  ⟨eval e, rfl⟩

/-
## Counting truth-grounds

`groundCount n p` is the number of valuations of `n` elementary propositions
at which `p` is true. Wittgenstein's probability (5.15) is this count over `2^n`.
-/

def groundCount : (n : Nat) → Proposition n → Nat
  | 0, p => if p val0 then 1 else 0
  | n + 1, p =>
      groundCount n (fun v => p (extend false v)) +
        groundCount n (fun v => p (extend true v))

theorem pow_two_add (n : Nat) : 2 ^ n + 2 ^ n = 2 ^ (n + 1) := by
  rw [← Nat.two_mul, Nat.mul_comm, ← Nat.pow_succ]

theorem groundCount_congr :
    ∀ {n : Nat} {p q : Proposition n}, (∀ v, p v = q v) → groundCount n p = groundCount n q
  | 0, p, q, h => by simp [groundCount, h val0]
  | n + 1, p, q, h => by
    simp only [groundCount]
    rw [groundCount_congr (fun v => h (extend false v)),
      groundCount_congr (fun v => h (extend true v))]

theorem groundCount_bot : ∀ n, groundCount n (bot : Proposition n) = 0
  | 0 => by simp [groundCount, bot]
  | n + 1 => by
    unfold groundCount
    have h1 : groundCount n (fun v => bot (extend false v)) = groundCount n bot :=
      groundCount_congr (fun _ => rfl)
    have h2 : groundCount n (fun v => bot (extend true v)) = groundCount n bot :=
      groundCount_congr (fun _ => rfl)
    rw [h1, h2, groundCount_bot n]

theorem groundCount_top : ∀ n, groundCount n (top : Proposition n) = 2 ^ n
  | 0 => by simp [groundCount, top]
  | n + 1 => by
    unfold groundCount
    have h1 : groundCount n (fun v => top (extend false v)) = groundCount n top :=
      groundCount_congr (fun _ => rfl)
    have h2 : groundCount n (fun v => top (extend true v)) = groundCount n top :=
      groundCount_congr (fun _ => rfl)
    rw [h1, h2, groundCount_top n, pow_two_add]

/-- 4.27. `n` elementary propositions have `2^n` truth-possibilities. -/
theorem number_of_truth_possibilities (n : Nat) :
    groundCount n top = 2 ^ n :=
  groundCount_top n

theorem groundCount_le_total : ∀ (n : Nat) (p : Proposition n), groundCount n p ≤ 2 ^ n
  | 0, p => by
    simp [groundCount]
    cases p val0 <;> decide
  | n + 1, p => by
    simp only [groundCount]
    have h0 := groundCount_le_total n (fun v => p (extend false v))
    have h1 := groundCount_le_total n (fun v => p (extend true v))
    have := Nat.add_le_add h0 h1
    rw [pow_two_add] at this
    exact this

theorem groundCount_eq_zero_iff {n : Nat} (p : Proposition n) :
    groundCount n p = 0 ↔ contradiction p := by
  induction n with
  | zero =>
    simp [groundCount, contradiction]
    constructor
    · intro h v
      rw [val0_unique v]
      cases hf : p val0 with
      | false => rfl
      | true => simp [hf] at h
    · intro h
      simp [h val0]
  | succ n ih =>
    simp only [groundCount, Nat.add_eq_zero_iff]
    constructor
    · intro ⟨h0, h1⟩ v
      rw [← extend_restrict v]
      cases hb : v (Fin.last n) with
      | false =>
        have := (ih (fun u => p (extend false u))).mp h0 (restrict v)
        simpa [hb, eq_extend_of_last v false hb] using this
      | true =>
        have := (ih (fun u => p (extend true u))).mp h1 (restrict v)
        simpa [hb, eq_extend_of_last v true hb] using this
    · intro h
      exact ⟨(ih _).mpr (fun u => h (extend false u)),
             (ih _).mpr (fun u => h (extend true u))⟩

theorem groundCount_pos_of_true :
    ∀ {n : Nat} {p : Proposition n} (v : Valuation n),
      p v = true → 0 < groundCount n p
  | 0, p, v, h => by
    rw [val0_unique v] at h
    simp [groundCount, h]
  | n + 1, p, v, h => by
    simp only [groundCount]
    cases hb : v (Fin.last n) with
    | false =>
      have hv : p (extend false (restrict v)) = true := by
        have hv' := h
        rw [← eq_extend_of_last v false hb] at hv'
        exact hv'
      have ih :=
        groundCount_pos_of_true (p := fun u => p (extend false u)) (restrict v) hv
      exact Nat.lt_of_lt_of_le ih (Nat.le_add_right _ _)
    | true =>
      have hv : p (extend true (restrict v)) = true := by
        have hv' := h
        rw [← eq_extend_of_last v true hb] at hv'
        exact hv'
      have ih :=
        groundCount_pos_of_true (p := fun u => p (extend true u)) (restrict v) hv
      exact Nat.lt_of_lt_of_le ih (Nat.le_add_left _ _)

theorem groundCount_lt_of_false :
    ∀ {n : Nat} {p : Proposition n} (v : Valuation n),
      p v = false → groundCount n p < 2 ^ n
  | 0, p, v, h => by
    rw [val0_unique v] at h
    simp [groundCount, h]
  | n + 1, p, v, h => by
    simp only [groundCount]
    cases hb : v (Fin.last n) with
    | false =>
      have hv : p (extend false (restrict v)) = false := by
        have hv' := h
        rw [← eq_extend_of_last v false hb] at hv'
        exact hv'
      have ih :=
        groundCount_lt_of_false (p := fun u => p (extend false u)) (restrict v) hv
      have hr := groundCount_le_total n (fun u => p (extend true u))
      have hsum : _ + _ < 2 ^ n + 2 ^ n := Nat.add_lt_add_of_lt_of_le ih hr
      simpa [pow_two_add] using hsum
    | true =>
      have hv : p (extend true (restrict v)) = false := by
        have hv' := h
        rw [← eq_extend_of_last v true hb] at hv'
        exact hv'
      have ih :=
        groundCount_lt_of_false (p := fun u => p (extend true u)) (restrict v) hv
      have hl := groundCount_le_total n (fun u => p (extend false u))
      have hsum : _ + _ < 2 ^ n + 2 ^ n := Nat.add_lt_add_of_le_of_lt hl ih
      simpa [pow_two_add] using hsum

theorem exists_true_of_groundCount_pos :
    ∀ {n : Nat} {p : Proposition n}, 0 < groundCount n p → ∃ v, p v = true
  | 0, p, h => by
    refine ⟨val0, ?_⟩
    cases hf : p val0 with
    | true => rfl
    | false => simp [groundCount, hf] at h
  | n + 1, p, h => by
    simp only [groundCount] at h
    by_cases h0 : 0 < groundCount n (fun v => p (extend false v))
    · obtain ⟨v, hv⟩ := exists_true_of_groundCount_pos h0
      exact ⟨extend false v, hv⟩
    · have hl : groundCount n (fun v => p (extend false v)) = 0 := by
        have hle : groundCount n _ ≤ 0 := Nat.not_lt.mp h0
        exact Nat.le_zero.mp hle
      have hr : 0 < groundCount n (fun v => p (extend true v)) := by
        rw [hl, Nat.zero_add] at h
        exact h
      obtain ⟨v, hv⟩ := exists_true_of_groundCount_pos hr
      exact ⟨extend true v, hv⟩

theorem exists_false_of_groundCount_lt :
    ∀ {n : Nat} {p : Proposition n}, groundCount n p < 2 ^ n → ∃ v, p v = false
  | 0, p, h => by
    refine ⟨val0, ?_⟩
    cases hf : p val0 with
    | false => rfl
    | true => simp [groundCount, hf] at h
  | n + 1, p, h => by
    simp only [groundCount] at h
    by_cases h0 : groundCount n (fun v => p (extend false v)) < 2 ^ n
    · obtain ⟨v, hv⟩ := exists_false_of_groundCount_lt h0
      exact ⟨extend false v, hv⟩
    · have hl : groundCount n (fun v => p (extend false v)) = 2 ^ n := by
        have hle := groundCount_le_total n (fun v => p (extend false v))
        exact Nat.le_antisymm hle (Nat.not_lt.mp h0)
      have hr : groundCount n (fun v => p (extend true v)) < 2 ^ n := by
        have hsum := h
        rw [hl, ← pow_two_add] at hsum
        exact (Nat.add_lt_add_iff_left).mp hsum
      obtain ⟨v, hv⟩ := exists_false_of_groundCount_lt hr
      exact ⟨extend true v, hv⟩

theorem groundCount_eq_total_iff {n : Nat} (p : Proposition n) :
    groundCount n p = 2 ^ n ↔ tautology p := by
  constructor
  · intro h
    intro v
    cases hv : p v with
    | true => rfl
    | false =>
      have hlt := groundCount_lt_of_false v hv
      rw [h] at hlt
      exact absurd hlt (Nat.lt_irrefl _)
  · intro h
    have : groundCount n p = groundCount n top :=
      groundCount_congr (fun v => by simp [h v, top])
    rw [this, groundCount_top]

theorem classify (n : Nat) (p : Proposition n) :
    groundCount n p = 0 ∨
      (0 < groundCount n p ∧ groundCount n p < 2 ^ n) ∨
      groundCount n p = 2 ^ n := by
  have hle := groundCount_le_total n p
  rcases Nat.eq_zero_or_pos (groundCount n p) with hz | hp
  · exact Or.inl hz
  · rcases Nat.lt_or_eq_of_le hle with hlt | heq
    · exact Or.inr (Or.inl ⟨hp, hlt⟩)
    · exact Or.inr (Or.inr heq)

theorem significant_or_senseless {n : Nat} (p : Proposition n) :
    significant p ∨ senseless p := by
  rcases classify n p with hz | ⟨hp, hlt⟩ | heq
  · exact Or.inr (Or.inr ((groundCount_eq_zero_iff p).mp hz))
  · exact Or.inl ⟨exists_true_of_groundCount_pos hp, exists_false_of_groundCount_lt hlt⟩
  · exact Or.inr (Or.inl ((groundCount_eq_total_iff p).mp heq))

theorem not_bipolar_iff_senseless {n : Nat} (p : Proposition n) :
    ¬ bipolar p ↔ senseless p := by
  constructor
  · intro h
    rcases significant_or_senseless p with hs | hsens
    · exact absurd hs h
    · exact hsens
  · intro h hb
    cases h with
    | inl ht => exact tautology_not_bipolar p ht hb
    | inr hc => exact contradiction_not_bipolar p hc hb

theorem senseless_not_significant {n : Nat} (p : Proposition n) (h : senseless p) :
    ¬ significant p :=
  (not_bipolar_iff_senseless p).mpr h

theorem groundCount_mono_entails :
    ∀ {n : Nat} {p q : Proposition n}, entails p q → groundCount n p ≤ groundCount n q
  | 0, p, q, h => by
    simp [groundCount, entails] at *
    cases hp : p val0 <;> cases hq : q val0 <;> simp_all
  | n + 1, p, q, h => by
    simp only [groundCount]
    exact Nat.add_le_add
      (groundCount_mono_entails (fun v hv => h (extend false v) hv))
      (groundCount_mono_entails (fun v hv => h (extend true v) hv))

/-- 5.12. If `p` follows from `q`, `q` has at most as many truth-grounds as the
probability ordering requires: the count of `p` is at most the count of `q`
when `p` entails `q`. -/
theorem entails_bounds_truth_grounds {n : Nat} {p q : Proposition n} (h : entails p q) :
    groundCount n p ≤ groundCount n q :=
  groundCount_mono_entails h

theorem cond_count_eq_of_entails {n : Nat} {q p : Proposition n} (h : entails q p) :
    groundCount n (fun v => p v && q v) = groundCount n q := by
  apply groundCount_congr
  intro v
  cases hq : q v <;> cases hp : p v <;> simp_all [entails]

/-- 5.15. If `q` entails `p`, the conditional probability of `p` given `q` is 1:
the joint truth-grounds are exactly the truth-grounds of `q`. -/
theorem conditional_certainty {n : Nat} {p q : Proposition n} (h : entails q p) :
    groundCount n (fun v => p v && q v) = groundCount n q :=
  cond_count_eq_of_entails h

theorem prob_tautology {n : Nat} (p : Proposition n) (h : tautology p) :
    groundCount n p = 2 ^ n :=
  (groundCount_eq_total_iff p).mpr h

theorem prob_contradiction {n : Nat} (p : Proposition n) (h : contradiction p) :
    groundCount n p = 0 :=
  (groundCount_eq_zero_iff p).mpr h

theorem groundCount_elem : ∀ {n : Nat} (i : Fin n), groundCount n (elem i) = 2 ^ (n - 1)
  | 0, i => i.elim0
  | n + 1, i => by
    cases i using Fin.lastCases with
    | last =>
      have hL : groundCount n (fun v => elem (Fin.last n) (extend false v)) = 0 := by
        rw [groundCount_congr (q := bot) (fun v => by simp [elem, bot, extend_last])]
        exact groundCount_bot n
      have hR : groundCount n (fun v => elem (Fin.last n) (extend true v)) = 2 ^ n := by
        rw [groundCount_congr (q := top) (fun v => by simp [elem, top, extend_last])]
        exact groundCount_top n
      simp only [groundCount, hL, hR, Nat.zero_add]
      have : (n + 1) - 1 = n := Nat.add_sub_cancel n 1
      simp [this]
    | cast j =>
      have hhalf (b : Bool) :
          groundCount n (fun v => elem (Fin.castSucc j) (extend b v)) =
            groundCount n (elem j) := by
        apply groundCount_congr
        intro v
        simp [elem, extend_castSucc]
      simp only [groundCount, hhalf]
      rw [groundCount_elem j]
      cases n with
      | zero => exact j.elim0
      | succ m =>
        have hexp : 2 ^ ((m + 1) - 1) + 2 ^ ((m + 1) - 1) = 2 ^ ((m + 1 + 1) - 1) := by
          have : (m + 1) - 1 = m := Nat.add_sub_cancel m 1
          simp [this, pow_two_add, Nat.add_comm]
        simpa using hexp

/-- 5.152. Each elementary proposition has probability 1/2. -/
theorem elem_half {n : Nat} (i : Fin n) :
    groundCount n (elem i) * 2 = 2 ^ n := by
  cases n with
  | zero => exact i.elim0
  | succ n =>
    rw [groundCount_elem i]
    have : (n + 1) - 1 = n := Nat.add_sub_cancel n 1
    simp [this, Nat.pow_succ, Nat.mul_comm]

/-- Two elementary propositions of a two-atom language are independent:
`P(p ∧ q) = P(p) P(q)`. -/
theorem two_atoms_joint_one :
    groundCount 2 (fun v => elem (0 : Fin 2) v && elem (1 : Fin 2) v) = 1 := by
  decide

theorem elementary_independence_two :
    groundCount 2 (fun v => elem (0 : Fin 2) v && elem (1 : Fin 2) v) * 4 =
      groundCount 2 (elem (0 : Fin 2)) * groundCount 2 (elem (1 : Fin 2)) := by
  rw [two_atoms_joint_one, groundCount_elem, groundCount_elem]

theorem conditional_elem_half_two :
    groundCount 2 (fun v => elem (0 : Fin 2) v && elem (1 : Fin 2) v) * 2 =
      groundCount 2 (elem (1 : Fin 2)) := by
  rw [two_atoms_joint_one, groundCount_elem]

/-
## Logic, saying, and showing
-/

/-- Excluded middle, as an N-expression (6.1). -/
def excludedMiddle {n : Nat} (i : Fin n) : NExpr n :=
  eOr (eNot (.atom i)) (.atom i)

def nonContradiction {n : Nat} (i : Fin n) : NExpr n :=
  eNot (eAnd (.atom i) (eNot (.atom i)))

theorem excluded_middle_eval {n : Nat} (i : Fin n) (v : Valuation n) :
    eval (excludedMiddle i) v = true := by
  simp [excludedMiddle]

theorem non_contradiction_eval {n : Nat} (i : Fin n) (v : Valuation n) :
    eval (nonContradiction i) v = true := by
  simp [nonContradiction]

theorem logic_is_tautology {n : Nat} (i : Fin n) :
    tautology (eval (excludedMiddle i)) :=
  excluded_middle_eval i

theorem non_contradiction_is_tautology {n : Nat} (i : Fin n) :
    tautology (eval (nonContradiction i)) :=
  non_contradiction_eval i

/-- 6.11. A logical proposition does not discriminate worlds. -/
theorem logical_proposition_says_nothing {n : Nat} (p : Proposition n) (h : tautology p)
    (v₁ v₂ : Valuation n) : p v₁ = p v₂ := by
  simp [h v₁, h v₂]

/-- 4.46. Tautology and contradiction are the limiting cases of the truth-conditions. -/
theorem limiting_cases {n : Nat} :
    tautology (top : Proposition n) ∧ contradiction (bot : Proposition n) ∧
      senseless (top : Proposition n) ∧ senseless (bot : Proposition n) := by
  refine ⟨top_tautology, bot_contradiction, Or.inl top_tautology, Or.inr bot_contradiction⟩

/-- A finite procedure recognizes a logical proposition from the symbol alone (6.113, 6.126). -/
def isTautologyExpr {n : Nat} (e : NExpr n) : Bool :=
  decide (groundCount n (fun v => !(eval e v)) = 0)

theorem isTautologyExpr_iff {n : Nat} (e : NExpr n) :
    isTautologyExpr e = true ↔ tautology (eval e) := by
  simp only [isTautologyExpr, decide_eq_true_eq]
  rw [groundCount_eq_zero_iff]
  constructor
  · intro h v
    have hv := h v
    cases he : eval e v <;> simp_all
  · intro h v
    simp [h v]

/-- 4.1212. What the tautology of excluded middle shows is not what any
elementary proposition says. -/
theorem shown_not_said {n : Nat} (i : Fin n) :
    tautology (eval (excludedMiddle i)) ∧
      ¬ ∃ j : Fin n, eval (.atom j) = eval (excludedMiddle i) := by
  refine ⟨logic_is_tautology i, ?_⟩
  intro ⟨j, hj⟩
  have hfalse : eval (.atom j) (fun _ => false) = false := by simp
  have htrue : eval (excludedMiddle i) (fun _ => false) = true :=
    excluded_middle_eval i _
  have := congrFun hj (fun _ => false)
  rw [hfalse, htrue] at this
  cases this

/-- 4.122. Entailment is internal to the two propositions. The obtaining of an
elementary proposition is external to them. -/
theorem entailment_is_internal {n : Nat} (p q : Proposition n) (v : Valuation n)
    (h : entails p q) : p v = true → q v = true :=
  h v

end Tractatus
