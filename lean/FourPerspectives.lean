/-!
# Four perspectives

Companion to the note "Four Perspectives". Four perspectives are related in pairs, and the grouping
of relations is free. Then the way in which the relations combine is fixed by saying for each of the
six pairs whether the way back is the same as the way there, or its opposite.

* `grouping_is_free`: for every such choice there is a rule with free grouping.
* `way_back`, `triangle_closes`: in this rule the ways back are as chosen, and every triangle closes.
* `one_silent_value`, `complex_quaternions`: if the whole does not fall apart, exactly one value
  besides 1 can be exchanged with all others. It has the square -1, like i. And there are two values
  that behave like two units of the quaternions.
* `one_stands_apart`: if in addition relations without a common member do not notice each other, one
  of the four stands apart. Between it and the three others the way back is the same, and among the
  three it is the opposite.
* `each_can_stand_apart`: every one of the four can be the one, and then the whole does not fall apart.

The file uses no library. To check it: `lean FourPerspectives.lean` (written for Lean 4.36.0).
-/

namespace FourPerspectives

/-! ## Values and rules

Signs are written as truth values: `true` stands for -1 and `false` for 1. Two signs are multiplied
with `^^`. -/

/-- For each pair of the perspectives 0, 1, 2, 3: `true` if the way back is the opposite of the way
there, `false` if it is the same. -/
structure WaysBack where
  w01 : Bool
  w02 : Bool
  w03 : Bool
  w12 : Bool
  w13 : Bool
  w23 : Bool

/-- An even group of the four perspectives. It is given by saying whether 1, 2 and 3 belong to it.
Perspective 0 belongs to it if this makes the number even. -/
@[ext] structure Value where
  has1 : Bool
  has2 : Bool
  has3 : Bool

namespace Value
def nobody : Value := ⟨false, false, false⟩
def everyone : Value := ⟨true, true, true⟩
/-- Everybody who belongs to exactly one of the two groups. -/
def combine (s t : Value) : Value := ⟨s.has1 ^^ t.has1, s.has2 ^^ t.has2, s.has3 ^^ t.has3⟩
end Value
open Value

/-- Let x₁, x₂, x₃ be the relations from perspective 0 to the others. This is the sign that appears
if x₁ and x₂ are exchanged, and so on for the other two. -/
def exchange12 (w : WaysBack) : Bool := w.w01 ^^ w.w02 ^^ w.w12
def exchange13 (w : WaysBack) : Bool := w.w01 ^^ w.w03 ^^ w.w13
def exchange23 (w : WaysBack) : Bool := w.w02 ^^ w.w03 ^^ w.w23

/-- The sign with which two values combine. Every value is a product of some of x₁, x₂, x₃ in this
order. Those of the second value are moved to their places one by one. -/
def rule (w : WaysBack) (s t : Value) : Bool :=
  (s.has2 && t.has1 && exchange12 w) ^^ (s.has3 && t.has1 && exchange13 w)
    ^^ (s.has3 && t.has2 && exchange23 w)
    ^^ (s.has1 && t.has1 && w.w01) ^^ (s.has2 && t.has2 && w.w02) ^^ (s.has3 && t.has3 && w.w03)

/-- The order of signs does not matter. Needed by `ac_rfl` below. -/
local instance : Std.Commutative Bool.xor := ⟨Bool.xor_comm⟩

/-- **The grouping is free**, whatever the ways back are. -/
theorem grouping_is_free (w : WaysBack) (s t u : Value) :
    (rule w s t ^^ rule w (combine s t) u) = (rule w t u ^^ rule w s (combine t u)) := by
  obtain ⟨s1, s2, s3⟩ := s
  obtain ⟨t1, t2, t3⟩ := t
  obtain ⟨u1, u2, u3⟩ := u
  simp only [rule, combine]
  generalize exchange12 w = a
  generalize exchange13 w = b
  generalize exchange23 w = c
  obtain ⟨p, q, r, -, -, -⟩ := w
  simp only []
  -- Every sign is a sum of terms, and both sides have the same ones in another order.
  simp only [Bool.and_xor_distrib_left, Bool.and_xor_distrib_right]
  ac_rfl

/-! ## Relations between two perspectives -/

/-- The relation from 0 to one of the others, or from 0 to itself. -/
def fromZero : Fin 4 → Value
  | 0 => nobody
  | 1 => ⟨true, false, false⟩
  | 2 => ⟨false, true, false⟩
  | 3 => ⟨false, false, true⟩

/-- The relation from p to q: back from p to 0, and on to q. A sign and a value. -/
def relation (w : WaysBack) (p q : Fin 4) : Bool × Value :=
  (rule w (fromZero p) (fromZero p) ^^ rule w (fromZero p) (fromZero q),
    combine (fromZero p) (fromZero q))

/-- One relation after another. -/
def chain (w : WaysBack) (x y : Bool × Value) : Bool × Value :=
  (x.1 ^^ y.1 ^^ rule w x.2 y.2, combine x.2 y.2)

def chosen (w : WaysBack) : Fin 4 → Fin 4 → Bool
  | 0, 1 | 1, 0 => w.w01
  | 0, 2 | 2, 0 => w.w02
  | 0, 3 | 3, 0 => w.w03
  | 1, 2 | 2, 1 => w.w12
  | 1, 3 | 3, 1 => w.w13
  | 2, 3 | 3, 2 => w.w23
  | _, _ => false

instance : DecidableEq Value := fun s t =>
  if h : s.has1 = t.has1 ∧ s.has2 = t.has2 ∧ s.has3 = t.has3 then
    isTrue (Value.ext h.1 h.2.1 h.2.2)
  else isFalse (fun e => h (by subst e; exact ⟨rfl, rfl, rfl⟩))

/-- **The ways back are as chosen.** -/
theorem way_back (w : WaysBack) (p q : Fin 4) :
    relation w q p = ((relation w p q).1 ^^ chosen w p q, (relation w p q).2) := by
  obtain ⟨a, b, c, d, e, f⟩ := w
  revert a b c d e f p q
  decide

/-- **Every triangle closes.** -/
theorem triangle_closes (w : WaysBack) (p q r : Fin 4) :
    chain w (relation w p q) (relation w q r) = relation w p r := by
  obtain ⟨a, b, c, d, e, f⟩ := w
  revert a b c d e f p q r
  decide

/-! ## Falling apart -/

/-- The value can be exchanged with all others. -/
def Silent (w : WaysBack) (s : Value) : Prop :=
  ∀ a b c : Bool, rule w s ⟨a, b, c⟩ = rule w ⟨a, b, c⟩ s

/-- A silent value c other than 1 has the square 1. Then (1 + c)/2 and (1 - c)/2 divide everything into
two halves that give nothing with each other. -/
def FallsApart (w : WaysBack) : Prop :=
  ∃ a b c : Bool, (a || b || c) = true ∧ Silent w ⟨a, b, c⟩ ∧ rule w ⟨a, b, c⟩ ⟨a, b, c⟩ = false

instance (w : WaysBack) (s : Value) : Decidable (Silent w s) := by unfold Silent; infer_instance
instance (w : WaysBack) : Decidable (FallsApart w) := by unfold FallsApart; infer_instance

/-- **If the whole does not fall apart, there is exactly one silent value besides 1**, and its square
is -1. -/
theorem one_silent_value (w : WaysBack) (whole : ¬ FallsApart w) :
    ∃ a b c : Bool, (a || b || c) = true ∧ Silent w ⟨a, b, c⟩ ∧ rule w ⟨a, b, c⟩ ⟨a, b, c⟩ = true
      ∧ ∀ a' b' c' : Bool, (a' || b' || c') = true → Silent w ⟨a', b', c'⟩ →
          a' = a ∧ b' = b ∧ c' = c := by
  obtain ⟨a, b, c, d, e, f⟩ := w
  revert a b c d e f
  decide

/-- **Then there are two values with the square -1 that change the sign if they are exchanged.**
Together with the silent value this makes the rule that of the quaternions with complex
coefficients. -/
theorem complex_quaternions (w : WaysBack) (whole : ¬ FallsApart w) :
    ∃ a b c a' b' c' : Bool, rule w ⟨a, b, c⟩ ⟨a, b, c⟩ = true ∧ rule w ⟨a', b', c'⟩ ⟨a', b', c'⟩ = true
      ∧ rule w ⟨a, b, c⟩ ⟨a', b', c'⟩ ≠ rule w ⟨a', b', c'⟩ ⟨a, b, c⟩ := by
  obtain ⟨a, b, c, d, e, f⟩ := w
  revert a b c d e f
  decide

/-! ## One stands apart -/

/-- Relations without a common member can be exchanged: 01 with 23, 02 with 13, 03 with 12. -/
def Undisturbed (w : WaysBack) : Prop :=
  rule w ⟨true, false, false⟩ ⟨false, true, true⟩ = rule w ⟨false, true, true⟩ ⟨true, false, false⟩
  ∧ rule w ⟨false, true, false⟩ ⟨true, false, true⟩ = rule w ⟨true, false, true⟩ ⟨false, true, false⟩
  ∧ rule w ⟨false, false, true⟩ ⟨true, true, false⟩ = rule w ⟨true, true, false⟩ ⟨false, false, true⟩

/-- Between n and every other the way back is the same, and among the others it is the opposite. -/
def StandsApart (w : WaysBack) (n : Fin 4) : Prop :=
  ∀ p q : Fin 4, p ≠ q → (chosen w p q = false ↔ p = n ∨ q = n)

instance (w : WaysBack) : Decidable (Undisturbed w) := by unfold Undisturbed; infer_instance
instance (w : WaysBack) (n : Fin 4) : Decidable (StandsApart w n) := by
  unfold StandsApart; infer_instance

/-- **One of the four has to stand apart.** -/
theorem one_stands_apart (w : WaysBack) (undisturbed : Undisturbed w) (whole : ¬ FallsApart w) :
    ∃ n : Fin 4, StandsApart w n := by
  obtain ⟨a, b, c, d, e, f⟩ := w
  revert a b c d e f
  decide

/-- **Every one of the four can be the one.** -/
theorem each_can_stand_apart (n : Fin 4) :
    ∃ w : WaysBack, StandsApart w n ∧ Undisturbed w ∧ ¬ FallsApart w := by
  match n with
  | 0 => exact ⟨⟨false, false, false, true, true, true⟩, by decide⟩
  | 1 => exact ⟨⟨false, true, true, false, false, true⟩, by decide⟩
  | 2 => exact ⟨⟨true, false, true, false, true, false⟩, by decide⟩
  | 3 => exact ⟨⟨true, true, false, true, false, false⟩, by decide⟩

/-- If all four are alike and the way back is the opposite, the whole falls apart. -/
theorem all_alike_falls_apart : FallsApart ⟨true, true, true, true, true, true⟩ := by decide

end FourPerspectives

open FourPerspectives
#print axioms grouping_is_free
#print axioms way_back
#print axioms triangle_closes
#print axioms one_silent_value
#print axioms complex_quaternions
#print axioms one_stands_apart
#print axioms each_can_stand_apart
#print axioms all_alike_falls_apart
