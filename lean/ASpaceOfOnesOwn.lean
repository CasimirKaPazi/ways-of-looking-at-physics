/-!
# A space of one's own

Companion to the note "A Space of One's Own".

* `outside_times_outside`: the product of two directions that both lie outside a space lies in it.
  So two spaces whose directions are otherwise at right angles cannot miss each other.
* `no_space_is_foreign`: whatever two spaces have in common adds up to at least three quarters of
  a direction, and to exactly that much only if all three angles between them are 60 degrees.
* `seven_spaces`, `one_line_in_common`, `three_around_each`: the seven spaces along the units of the
  octonions. Two of them share exactly one direction, and each direction lies in three of them.
* `four_parts`: seen from a line, the octonions have four parts, and these multiply like both, mine,
  yours and neither.
* `agree_along_the_line`, `both_orders`: if both ends describe the same free relation, they agree on
  the part of the motion that lies along the line between them.
* `the_mark_brings_back`: two steps outside my space multiply to a step inside it, and this step is
  not changed by any turn that my space does not notice.

The file uses no library. To check it: `lean ASpaceOfOnesOwn.lean` (written for Lean 4.36.0).
-/

namespace ASpaceOfOnesOwn
open Lean.Grind

/-! ## Quaternions and octonions -/

section
variable {K : Type} [CommRing K]

/-- A quaternion a + b i + c j + d k. -/
@[ext] structure Quaternion (K : Type) where
  a : K
  b : K
  c : K
  d : K

namespace Quaternion

def zero : Quaternion K := ⟨0, 0, 0, 0⟩
def neg (x : Quaternion K) : Quaternion K := ⟨-x.a, -x.b, -x.c, -x.d⟩
def add (x y : Quaternion K) : Quaternion K := ⟨x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d⟩
/-- The same length, with the three directions reversed. -/
def conj (x : Quaternion K) : Quaternion K := ⟨x.a, -x.b, -x.c, -x.d⟩
def mul (x y : Quaternion K) : Quaternion K :=
  ⟨x.a * y.a - x.b * y.b - x.c * y.c - x.d * y.d,
   x.a * y.b + x.b * y.a + x.c * y.d - x.d * y.c,
   x.a * y.c - x.b * y.d + x.c * y.a + x.d * y.b,
   x.a * y.d + x.b * y.c - x.c * y.b + x.d * y.a⟩
/-- The square of the length. -/
def size (x : Quaternion K) : K := x.a * x.a + x.b * x.b + x.c * x.c + x.d * x.d

end Quaternion

/-- An octonion x + y l. The first half is the space of the one who looks, together with the real
numbers. The second half is what lies outside of it. -/
@[ext] structure Octonion (K : Type) where
  inside : Quaternion K
  outside : Quaternion K

namespace Octonion
open Quaternion

def conj (x : Octonion K) : Octonion K := ⟨x.inside.conj, x.outside.neg⟩
def mul (x y : Octonion K) : Octonion K :=
  ⟨(x.inside.mul y.inside).add (y.outside.conj.mul x.outside).neg,
   (y.outside.mul x.inside).add (x.outside.mul y.inside.conj)⟩
def add (x y : Octonion K) : Octonion K := ⟨x.inside.add y.inside, x.outside.add y.outside⟩
def scale (c : K) (x : Octonion K) : Octonion K :=
  ⟨⟨c * x.inside.a, c * x.inside.b, c * x.inside.c, c * x.inside.d⟩,
   ⟨c * x.outside.a, c * x.outside.b, c * x.outside.c, c * x.outside.d⟩⟩
/-- A turn that the space does not notice: it leaves the inside alone and moves the outside. -/
def hiddenTurn (q : Quaternion K) (x : Octonion K) : Octonion K := ⟨x.inside, q.mul x.outside⟩

/-- **The product of two directions outside a space lies in the space.** -/
theorem outside_times_outside (y z : Quaternion K) :
    (mul ⟨zero, y⟩ ⟨zero, z⟩).outside = zero := by
  ext <;> simp only [mul, zero, Quaternion.add, Quaternion.mul, Quaternion.conj] <;> grind

/-- A step by a relation of the space comes to the same before and after a hidden turn. -/
theorem hidden_turn_is_not_noticed (q a : Quaternion K) (x : Octonion K) :
    mul ⟨a, zero⟩ (hiddenTurn q x) = hiddenTurn q (mul ⟨a, zero⟩ x) := by
  ext <;> simp only [mul, hiddenTurn, zero, Quaternion.add, neg, Quaternion.mul, Quaternion.conj]
    <;> grind

/-- **The mark brings back what lies outside.** `phi` is the marked step, `y` what arrives outside
the space. The product lies inside, and no hidden turn of length one changes it. -/
theorem the_mark_brings_back (q phi y : Quaternion K) (length_one : q.size = 1) :
    mul (conj (hiddenTurn q ⟨zero, phi⟩)) (hiddenTurn q ⟨zero, y⟩)
        = mul (conj ⟨zero, phi⟩) ⟨zero, y⟩
      ∧ (mul (conj ⟨zero, phi⟩) ⟨zero, y⟩).outside = zero := by
  constructor
  · ext <;> simp only [mul, conj, hiddenTurn, zero, Quaternion.add, neg, size, Quaternion.mul,
      Quaternion.conj] at length_one ⊢ <;> grind
  · ext <;> simp only [mul, conj, zero, Quaternion.add, neg, Quaternion.mul, Quaternion.conj] <;> grind

/-- The cosine of the angle between two octonions of length one. -/
def cosine (x y : Octonion K) : K :=
  x.inside.a * y.inside.a + x.inside.b * y.inside.b + x.inside.c * y.inside.c
    + x.inside.d * y.inside.d + x.outside.a * y.outside.a + x.outside.b * y.outside.b
    + x.outside.c * y.outside.c + x.outside.d * y.outside.d

/-- **Two steps in both orders.** Added up they are -2 times the cosine of the angle between the
steps. Here a and b are directions, which means that their real part is zero. -/
theorem both_orders (a b x : Octonion K) (ha : a.inside.a = 0) (hb : b.inside.a = 0) :
    add (mul a (mul b x)) (mul b (mul a x)) = scale (-2 * cosine a b) x := by
  ext <;> simp only [mul, cosine, add, scale, Quaternion.add, neg, Quaternion.mul, Quaternion.conj,
    ha, hb] <;> grind

end Octonion
end

/-! ## What two spaces have in common -/

section
variable {K : Type} [Field K] [LE K] [LT K] [Std.LawfulOrderLT K] [Std.IsLinearOrder K] [OrderedRing K]

theorem square_nonneg (x : K) : 0 ≤ x * x := by
  have := OrderedRing.sq_nonneg (a := x)
  grind

theorem zero_of_square {x : K} (h : x * x = 0) : x = 0 := by grind

theorem both_zero {x y : K} (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x + y = 0) : x = 0 ∧ y = 0 := by grind

/-- What two spaces have in common, less three quarters, is a sum of two squares. Here `c` and `s`
are cosine and sine of two of the three angles, and the third angle is the sum of the two. -/
theorem as_squares (c₁ s₁ c₂ s₂ : K) (h₁ : c₁ * c₁ + s₁ * s₁ = 1) (h₂ : c₂ * c₂ + s₂ * s₂ = 1) :
    c₁ * c₁ + c₂ * c₂ + (c₁ * c₂ - s₁ * s₂) * (c₁ * c₂ - s₁ * s₂)
      = 3 / 4 + ((c₁ * c₁ + c₂ * c₂ - 1 / 2) * (c₁ * c₁ + c₂ * c₂ - 1 / 2)
        + (s₁ * c₁ - s₂ * c₂) * (s₁ * c₁ - s₂ * c₂)) := by grind

/-- **No space is foreign to another.** The third of the three angles between two spaces is the sum
or the difference of the first two, up to half a turn. The squares of the three cosines, which
measure what the spaces have in common, then add up to at least three quarters. -/
theorem no_space_is_foreign (c₁ s₁ c₂ s₂ : K) (h₁ : c₁ * c₁ + s₁ * s₁ = 1)
    (h₂ : c₂ * c₂ + s₂ * s₂ = 1) :
    3 / 4 ≤ c₁ * c₁ + c₂ * c₂ + (c₁ * c₂ - s₁ * s₂) * (c₁ * c₂ - s₁ * s₂) := by
  have p := square_nonneg (c₁ * c₁ + c₂ * c₂ - 1 / 2)
  have q := square_nonneg (s₁ * c₁ - s₂ * c₂)
  rw [as_squares c₁ s₁ c₂ s₂ h₁ h₂]
  generalize (c₁ * c₁ + c₂ * c₂ - 1 / 2) * (c₁ * c₁ + c₂ * c₂ - 1 / 2) = P at p ⊢
  generalize (s₁ * c₁ - s₂ * c₂) * (s₁ * c₁ - s₂ * c₂) = Q at q ⊢
  grind

/-- It is exactly three quarters only if all three cosines are 1/2 or -1/2, that is, for angles of
60 degrees. -/
theorem least_in_common (c₁ s₁ c₂ s₂ : K) (h₁ : c₁ * c₁ + s₁ * s₁ = 1)
    (h₂ : c₂ * c₂ + s₂ * s₂ = 1)
    (least : c₁ * c₁ + c₂ * c₂ + (c₁ * c₂ - s₁ * s₂) * (c₁ * c₂ - s₁ * s₂) = 3 / 4) :
    c₁ * c₁ = 1 / 4 ∧ c₂ * c₂ = 1 / 4
      ∧ (c₁ * c₂ - s₁ * s₂) * (c₁ * c₂ - s₁ * s₂) = 1 / 4 := by
  have p := square_nonneg (c₁ * c₁ + c₂ * c₂ - 1 / 2)
  have q := square_nonneg (s₁ * c₁ - s₂ * c₂)
  have none : (c₁ * c₁ + c₂ * c₂ - 1 / 2) * (c₁ * c₁ + c₂ * c₂ - 1 / 2)
      + (s₁ * c₁ - s₂ * c₂) * (s₁ * c₁ - s₂ * c₂) = 0 := by
    have e := as_squares c₁ s₁ c₂ s₂ h₁ h₂
    rw [least] at e
    generalize (c₁ * c₁ + c₂ * c₂ - 1 / 2) * (c₁ * c₁ + c₂ * c₂ - 1 / 2) = P at e ⊢
    generalize (s₁ * c₁ - s₂ * c₂) * (s₁ * c₁ - s₂ * c₂) = Q at e ⊢
    grind
  have sum := zero_of_square (both_zero p q none).1
  have cross := zero_of_square (both_zero p q none).2
  have product : (c₁ * c₁ - c₂ * c₂) * (1 / 2) = 0 := by
    have e : (s₁ * c₁) * (s₁ * c₁) = (s₂ * c₂) * (s₂ * c₂) := by
      have : s₁ * c₁ = s₂ * c₂ := by grind
      rw [this]
    have f : (s₁ * s₁) * (c₁ * c₁) = (s₂ * s₂) * (c₂ * c₂) := by grind
    have g₁ : s₁ * s₁ = 1 - c₁ * c₁ := by grind
    have g₂ : s₂ * s₂ = 1 - c₂ * c₂ := by grind
    rw [g₁, g₂] at f
    generalize c₁ * c₁ = C at f sum ⊢
    generalize c₂ * c₂ = D at f sum ⊢
    grind
  have first : c₁ * c₁ = 1 / 4 := by
    generalize c₁ * c₁ = C at sum product ⊢
    generalize c₂ * c₂ = D at sum product ⊢
    grind
  have second : c₂ * c₂ = 1 / 4 := by
    generalize c₁ * c₁ = C at sum product ⊢
    generalize c₂ * c₂ = D at sum product ⊢
    grind
  refine ⟨first, second, ?_⟩
  rw [first, second] at least
  generalize (c₁ * c₂ - s₁ * s₂) * (c₁ * c₂ - s₁ * s₂) = X at least ⊢
  grind

end

/-! ## The seven spaces along the units -/

namespace Units

/-- The unit octonions 1, i, j, k, l, il, jl, kl, numbered from 0 to 7. -/
def unit (n : Fin 8) : Octonion Int :=
  let at_ (m : Nat) : Int := if n.val = m then 1 else 0
  ⟨⟨at_ 0, at_ 1, at_ 2, at_ 3⟩, ⟨at_ 4, at_ 5, at_ 6, at_ 7⟩⟩

def entries (x : Octonion Int) : List Int :=
  [x.inside.a, x.inside.b, x.inside.c, x.inside.d, x.outside.a, x.outside.b, x.outside.c, x.outside.d]

/-- The product of the units m and n is the unit w or its opposite. -/
def leadsTo (m n w : Fin 8) : Bool :=
  let product := entries ((unit m).mul (unit n))
  product == entries (unit w) || product == entries ((⟨(unit w).inside.neg, (unit w).outside.neg⟩))

/-- The seven spaces, each given by its three directions. -/
def spaces : List (List (Fin 8)) :=
  [[1, 2, 3], [1, 4, 5], [1, 6, 7], [2, 4, 6], [2, 5, 7], [3, 4, 7], [3, 5, 6]]

/-- Each of them is closed: the product of two directions is the third or its opposite. -/
theorem seven_spaces : ∀ s ∈ spaces, ∀ m ∈ s, ∀ n ∈ s, m ≠ n → ∃ w ∈ s, leadsTo m n w := by
  decide +kernel

/-- **Two different ones share exactly one direction.** -/
theorem one_line_in_common : ∀ s ∈ spaces, ∀ t ∈ spaces, s ≠ t →
    (s.filter (fun n => t.contains n)).length = 1 := by decide +kernel

/-- **Each direction lies in exactly three of them.** -/
theorem three_around_each : ∀ n : Fin 8, n ≠ 0 →
    (spaces.filter (fun s => s.contains n)).length = 3 := by decide +kernel

/-- Seen from the line 1, i there are four parts: both (1, i), mine (j, k), yours (l, il) and
neither (jl, kl). -/
inductive Part | both | mine | yours | neither
  deriving DecidableEq, Repr

open Part

def part (n : Fin 8) : Part :=
  if n.val < 2 then both else if n.val < 4 then mine else if n.val < 6 then yours else neither

/-- The table of Klein's four-group, with `both` as the element that changes nothing. -/
def combine : Part → Part → Part
  | both, p => p
  | p, both => p
  | mine, mine => both
  | yours, yours => both
  | neither, neither => both
  | mine, yours | yours, mine => neither
  | mine, neither | neither, mine => yours
  | yours, neither | neither, yours => mine

/-- **The parts multiply like both, mine, yours and neither.** -/
theorem four_parts : ∀ m n : Fin 8, ∃ w : Fin 8,
    leadsTo m n w ∧ part w = combine (part m) (part n) := by decide +kernel

end Units

/-! ## What the two ends agree on -/

/-- `a` and `i` are steps at my end, `b` and `j` steps at yours, and steps at different ends can be
exchanged. `i` and `j` are the steps along the line between the two. I say that the step `a` here
is worth the step `j` there, and you say that the step `b` there is worth the step `i` here. Then
`a` and `i` are related at my end as `b` and `j` are at yours. For octonions of length one both sides
are -2 times the cosine of the angle (`both_orders`), so the parts of `a` and `b` along the line are
equal. -/
theorem agree_along_the_line {Relation : Type} [Add Relation] (a i b j : Relation → Relation)
    (a_b : ∀ r, a (b r) = b (a r)) (i_j : ∀ r, i (j r) = j (i r))
    (r : Relation) (mine : a r = j r) (yours : i r = b r) :
    a (i r) + i (a r) = b (j r) + j (b r) := by
  rw [yours, mine, a_b, i_j, mine, yours]

end ASpaceOfOnesOwn

open ASpaceOfOnesOwn
#print axioms Octonion.outside_times_outside
#print axioms Octonion.hidden_turn_is_not_noticed
#print axioms Octonion.the_mark_brings_back
#print axioms Octonion.both_orders
#print axioms no_space_is_foreign
#print axioms least_in_common
#print axioms Units.seven_spaces
#print axioms Units.one_line_in_common
#print axioms Units.three_around_each
#print axioms Units.four_parts
#print axioms agree_along_the_line
