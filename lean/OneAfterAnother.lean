/-!
# One after another

Companion to the note "One After Another". A relation is taken as a step, and the only demand is
that a step loses nothing.

* `the_result_tells_the_step`: nothing is lost exactly if the degree to which two steps agree does
  not depend on what they are taken on.
* `the_same`: if two results of length one agree completely, they are the same.
* `two_halves`: a step at my end and a step at yours. Whatever stands between the two ends is made of
  a part on which both come to the same, and a part on which they come to the opposite.
* `three_and_one`: four perspectives are distributed over ends. There is a yes/no question about them
  with an answer that none of their relations changes, except if three stand at one end and one at
  another.
* `chain_inside`, `chain_outside`: two steps one after the other come to xy for what lies in the space
  of x and y, and to yx for what lies outside.
* `around_a_triangle`: around a triangle of three perspectives a value comes back as its opposite
  exactly if the fourth is involved in it.
* `two_orders`, `two_groupings`: the difference between two orders is the one between there and back,
  taken on what lies outside. The difference between two groupings is the one between two orders,
  taken on what lies outside.
* `what_is_lost`, `nothing_is_lost_iff_grouping_free`: with one more perspective, what is lost is the
  difference between two groupings without it. So nothing is lost exactly if the grouping is free
  without it.

The file uses no library. To check it: `lean OneAfterAnother.lean` (written for Lean 4.36.0).
-/

set_option linter.unusedSectionVars false

namespace OneAfterAnother
open Lean.Grind

/-! ## Relations and steps -/

/-- What a relation can be. Relations can be mixed, that is, added and subtracted. The number
`ip x y` is 0 if x and y can be told apart completely, and `ip x x` is the square of the length of x.
Only the relation that is nothing has the length zero. -/
class Relations (K : outParam Type) [Field K] (V : Type) extends IntModule V where
  ip : V → V → K
  ip_comm : ∀ x y, ip x y = ip y x
  ip_add : ∀ x y z, ip (x + y) z = ip x z + ip y z
  definite : ∀ x, ip x x = 0 → x = 0

open Relations

variable {K : Type} [Field K] [IsCharP K 0]

section
variable {V : Type} [Relations K V]

theorem ip_add_right (x y z : V) : ip x (y + z) = ip x y + ip x z := by
  rw [ip_comm, ip_add, ip_comm y, ip_comm z]

theorem ip_zero (x : V) : ip (0 : V) x = 0 := by
  have h := ip_add (0 : V) 0 x
  have h0 : (0 : V) + 0 = 0 := by grind
  rw [h0] at h
  grind

theorem ip_neg (x y : V) : ip (-x) y = -ip x y := by
  have h := ip_add (-x) x y
  have h0 : -x + x = (0 : V) := by grind
  rw [h0, ip_zero] at h
  grind

theorem ip_neg_right (x y : V) : ip x (-y) = -ip x y := by
  rw [ip_comm, ip_neg, ip_comm]

/-- **If two results of length one agree completely, they are the same.** -/
theorem the_same (x y : V) (hx : ip x x = 1) (hy : ip y y = 1) (h : ip x y = 1) : x = y := by
  have z : ip (x + -y) (x + -y) = 0 := by
    simp only [ip_add, ip_add_right, ip_neg, ip_neg_right]
    have c := ip_comm x y
    grind
  have := definite _ z
  grind

end

/-- **Nothing is lost exactly if the result tells the step.** `taken x s` is the step x taken on s.
On the left, lengths are kept, for all mixtures of steps. On the right, two steps on the same s agree
to a degree that depends only on the steps. -/
theorem the_result_tells_the_step {Step Seen Result : Type}
    [Relations K Step] [Relations K Seen] [Relations K Result] (taken : Step → Seen → Result)
    (mixed : ∀ x y s, taken (x + y) s = taken x s + taken y s) :
    (∀ x s, ip (taken x s) (taken x s) = ip x x * ip s s)
      ↔ ∀ x y s, ip (taken x s) (taken y s) = ip x y * ip s s := by
  constructor
  · intro kept x y s
    have h := kept (x + y) s
    have hx := kept x s
    have hy := kept y s
    rw [mixed] at h
    simp only [ip_add, ip_add_right] at h
    have c := ip_comm (taken x s) (taken y s)
    have c' := ip_comm x y
    grind
  · intro told x s
    exact told x x s

/-! ## A step at my end and a step at yours -/

section
variable {Between : Type} [IntModule Between]

/-- **Two halves.** `mine` is a step at my end and `yours` one at yours. Each of them taken twice gives
the opposite, and it makes no difference who goes first. Then everything that stands between the two
ends, taken twice, is a sum of a part on which both steps come to the same and a part on which they
come to the opposite. -/
theorem two_halves (mine yours : Between → Between)
    (mine_mixed : ∀ r s, mine (r + s) = mine r + mine s)
    (yours_mixed : ∀ r s, yours (r + s) = yours r + yours s)
    (mine_twice : ∀ r, mine (mine r) = -r) (yours_twice : ∀ r, yours (yours r) = -r)
    (any_order : ∀ r, mine (yours r) = yours (mine r)) (r : Between) :
    ∃ same opposite : Between, r + r = same + opposite ∧ mine same = yours same
      ∧ mine opposite = -yours opposite := by
  have opposite_of (f : Between → Between) (mixed : ∀ r s, f (r + s) = f r + f s) (s : Between) :
      f (-s) = -f s := by
    have h := mixed (-s) s
    have z := mixed 0 0
    have h0 : -s + s = (0 : Between) := by grind
    have z0 : (0 : Between) + 0 = 0 := by grind
    rw [h0] at h
    rw [z0] at z
    grind
  refine ⟨r + -mine (yours r), r + mine (yours r), by grind, ?_, ?_⟩
  · rw [mine_mixed, yours_mixed, opposite_of mine mine_mixed, opposite_of yours yours_mixed,
      mine_twice, any_order, yours_twice]
    grind
  · rw [mine_mixed, yours_mixed, mine_twice, any_order, yours_twice]
    grind

end

/-! ## Four, and no fact for all

Signs are written as truth values: `true` stands for -1 and `false` for 1. Two signs are multiplied
with `^^`. -/

section Four

/-- An even group of the four perspectives 0, 1, 2, 3. It is given by saying whether 1, 2 and 3
belong to it. Perspective 0 belongs to it if this makes the number even. -/
structure Value where
  has1 : Bool
  has2 : Bool
  has3 : Bool

/-- Every perspective takes a step of its own at the end where it stands. A step taken twice gives the
opposite. Two steps change the sign if they are exchanged at one end, and they do not at different
ends. A value is the product of the steps of its members, in the order of their numbers. This is the
sign with which two values combine: the steps of the second are moved to their places one by one. -/
def sign (end_ : Fin 4 → Fin 4) (s t : Value) : Bool :=
  let has (v : Value) : Fin 4 → Bool := fun n =>
    match n with
    | 0 => v.has1 ^^ v.has2 ^^ v.has3
    | 1 => v.has1
    | 2 => v.has2
    | 3 => v.has3
  let passes (m n : Fin 4) : Bool := has s m && has t n && (m == n || (n < m && end_ m == end_ n))
  (passes 0 0 ^^ passes 1 0 ^^ passes 2 0 ^^ passes 3 0) ^^ (passes 1 1 ^^ passes 2 1 ^^ passes 3 1)
    ^^ (passes 2 2 ^^ passes 3 2) ^^ passes 3 3

/-- A yes/no question about the four: taken twice it gives the value back, and it is not the value of
nobody. Its answer holds for all if the question can be exchanged with every relation. -/
def FactForAll (end_ : Fin 4 → Fin 4) : Prop :=
  ∃ a b c : Bool, (a || b || c) = true ∧ sign end_ ⟨a, b, c⟩ ⟨a, b, c⟩ = false
    ∧ ∀ a' b' c' : Bool, sign end_ ⟨a, b, c⟩ ⟨a', b', c'⟩ = sign end_ ⟨a', b', c'⟩ ⟨a, b, c⟩

/-- One of the four stands alone at its end, and the three others stand together at another. -/
def ThreeAndOne (end_ : Fin 4 → Fin 4) : Prop :=
  ∃ n : Fin 4, ∀ p q : Fin 4, p ≠ n → q ≠ n → end_ p = end_ q ∧ end_ p ≠ end_ n

instance (e : Fin 4 → Fin 4) : Decidable (FactForAll e) := by unfold FactForAll; infer_instance
instance (e : Fin 4 → Fin 4) : Decidable (ThreeAndOne e) := by unfold ThreeAndOne; infer_instance

/-- The four stand at the ends a, b, c and d. -/
def standing (a b c d : Fin 4) : Fin 4 → Fin 4
  | 0 => a
  | 1 => b
  | 2 => c
  | 3 => d

/-- **There is a fact for all, except if three stand at one end and one at another.** Four ends are
enough to give everyone an end of their own. -/
theorem three_and_one : ∀ a b c d : Fin 4,
    ¬ FactForAll (standing a b c d) ↔ ThreeAndOne (standing a b c d) := by decide +kernel

end Four

/-! ## What a chain adds -/

section Chains
variable {R : Type} [CommRing R]

/-- A quaternion a + b i + c j + d k. -/
@[ext] structure Quaternion (R : Type) where
  a : R
  b : R
  c : R
  d : R

namespace Quaternion
def zero : Quaternion R := ⟨0, 0, 0, 0⟩
def neg (x : Quaternion R) : Quaternion R := ⟨-x.a, -x.b, -x.c, -x.d⟩
def add (x y : Quaternion R) : Quaternion R := ⟨x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d⟩
/-- The way back: the three directions are reversed. -/
def conj (x : Quaternion R) : Quaternion R := ⟨x.a, -x.b, -x.c, -x.d⟩
def mul (x y : Quaternion R) : Quaternion R :=
  ⟨x.a * y.a - x.b * y.b - x.c * y.c - x.d * y.d,
   x.a * y.b + x.b * y.a + x.c * y.d - x.d * y.c,
   x.a * y.c - x.b * y.d + x.c * y.a + x.d * y.b,
   x.a * y.d + x.b * y.c - x.c * y.b + x.d * y.a⟩
end Quaternion

/-- An octonion x + y l. The first half is a space, and the second is what lies outside of it. -/
@[ext] structure Octonion (R : Type) where
  inside : Quaternion R
  outside : Quaternion R

namespace Octonion
open Quaternion

def neg (x : Octonion R) : Octonion R := ⟨x.inside.neg, x.outside.neg⟩
def add (x y : Octonion R) : Octonion R := ⟨x.inside.add y.inside, x.outside.add y.outside⟩
def mul (x y : Octonion R) : Octonion R :=
  ⟨(x.inside.mul y.inside).add (y.outside.conj.mul x.outside).neg,
   (y.outside.mul x.inside).add (x.outside.mul y.inside.conj)⟩

/-- **In the space of x and y** two steps one after the other come to the same as the relation xy. -/
theorem chain_inside (x y z : Quaternion R) :
    mul ⟨x, zero⟩ (mul ⟨y, zero⟩ ⟨z, zero⟩) = mul (mul ⟨x, zero⟩ ⟨y, zero⟩) ⟨z, zero⟩ := by
  ext <;> simp only [mul, zero, Quaternion.add, Quaternion.neg, Quaternion.mul, Quaternion.conj] <;> grind

/-- **Outside** they come to the same as the relation yx. -/
theorem chain_outside (x y z : Quaternion R) :
    mul ⟨x, zero⟩ (mul ⟨y, zero⟩ ⟨zero, z⟩) = mul (mul ⟨y, zero⟩ ⟨x, zero⟩) ⟨zero, z⟩ := by
  ext <;> simp only [mul, zero, Quaternion.add, Quaternion.neg, Quaternion.mul, Quaternion.conj] <;> grind

/-- **Two groupings** differ by the difference of two orders, taken on what lies outside the space. -/
theorem two_groupings (x y : Quaternion R) (z : Octonion R) :
    add (mul (mul ⟨x, zero⟩ ⟨y, zero⟩) z) (neg (mul ⟨x, zero⟩ (mul ⟨y, zero⟩ z)))
      = mul (add (mul ⟨x, zero⟩ ⟨y, zero⟩) (neg (mul ⟨y, zero⟩ ⟨x, zero⟩))) ⟨zero, z.outside⟩ := by
  ext <;> simp only [mul, add, neg, zero, Quaternion.add, Quaternion.neg, Quaternion.mul,
    Quaternion.conj] <;> grind

end Octonion

/-- **Two orders** differ by the difference between there and back, taken on what lies outside the line.
Here x = a + b i lies on the line, and of y only the part r j + s k lies outside of it. -/
theorem two_orders (a b p q r s : R) :
    let x : Quaternion R := ⟨a, b, 0, 0⟩
    let y : Quaternion R := ⟨p, q, r, s⟩
    (x.mul y).add (y.mul x).neg = (x.add x.conj.neg).mul ⟨0, 0, r, s⟩ := by
  ext <;> simp only [Quaternion.add, Quaternion.neg, Quaternion.mul, Quaternion.conj] <;> grind

/-! ### Loops

The units of the octonions belong to the even groups of four perspectives: 1 to nobody, i to A and B, j to
me and A, k to me and B, l to you and A, il to you and B, jl to me and you, kl to all four. -/

/-- The unit octonions 1, i, j, k, l, il, jl, kl, numbered from 0 to 7. -/
def unit (n : Fin 8) : Octonion Int :=
  let at_ (m : Nat) : Int := if n.val = m then 1 else 0
  ⟨⟨at_ 0, at_ 1, at_ 2, at_ 3⟩, ⟨at_ 4, at_ 5, at_ 6, at_ 7⟩⟩

def entries (x : Octonion Int) : List Int :=
  [x.inside.a, x.inside.b, x.inside.c, x.inside.d, x.outside.a, x.outside.b, x.outside.c, x.outside.d]

inductive Who | me | you | A | B
  deriving DecidableEq

open Who

/-- Who belongs to the group of the unit n. -/
def involved (w : Who) (n : Fin 8) : Bool :=
  match w with
  | me => n ∈ [2, 3, 6, 7]
  | you => n ∈ [4, 5, 6, 7]
  | A => n ∈ [1, 2, 4, 7]
  | B => n ∈ [1, 3, 5, 7]

/-- The relation between two perspectives, as the number of a unit. -/
def between : Who → Who → Fin 8
  | A, B | B, A => 1
  | me, A | A, me => 2
  | me, B | B, me => 3
  | you, A | A, you => 4
  | you, B | B, you => 5
  | me, you | you, me => 6
  | _, _ => 0

/-- The steps from p to q, on to r and back to p, one after another, taken on z. -/
def around (p q r : Who) (z : Octonion Int) : Octonion Int :=
  (unit (between p q)).mul ((unit (between q r)).mul ((unit (between r p)).mul z))

/-- The same three as one relation. It is 1 or its opposite. -/
def asRelation (p q r : Who) : Octonion Int := around p q r (unit 0)

/-- **Around a triangle.** The three steps cancel as relations, up to a sign that depends on the names.
One after another they give the value back if the fourth perspective is not involved in it, and the
opposite if it is. -/
theorem around_a_triangle :
    ∀ t ∈ [(me, A, B, you), (you, A, B, me), (me, you, A, B), (me, you, B, A)], ∀ n : Fin 8,
      let (p, q, r, fourth) := t
      entries (around p q r (unit n)) = entries
        (if involved fourth n then ((asRelation p q r).mul (unit n)).neg
          else (asRelation p q r).mul (unit n)) := by decide +kernel

/-- The members of a value are those of the unit: the relation between two perspectives involves these two
and nobody else. -/
theorem between_involves : ∀ p ∈ [me, you, A, B], ∀ q ∈ [me, you, A, B], p ≠ q → ∀ w ∈ [me, you, A, B],
    (involved w (between p q) = true ↔ w = p ∨ w = q) := by decide +kernel

end Chains

/-! ## Each loss is the one before

Let V be what a number of perspectives have between them, with nothing lost, and let one more come. Every
value that involves the new one is a value of V together with the step to it. So a mixture is a pair. -/

/-- A product that keeps lengths, together with the way back. Going back along x undoes the step x: it
takes x to the other side of `ip`. -/
structure Lossless (V : Type) [Relations K V] where
  mul : V → V → V
  back : V → V
  keeps : ∀ x y, ip (mul x y) (mul x y) = ip x x * ip y y
  back_keeps : ∀ x, ip (back x) (back x) = ip x x
  undone_first : ∀ x y z, ip (mul x y) z = ip y (mul (back x) z)
  undone_second : ∀ x y z, ip (mul y x) z = ip y (mul z (back x))

namespace Lossless
variable {V : Type} [Relations K V] (t : Lossless V)

/-- The table with one more perspective. -/
def withOneMore (X Y : V × V) : V × V :=
  (t.mul X.1 Y.1 + -t.mul (t.back Y.2) X.2, t.mul Y.2 X.1 + t.mul X.2 (t.back Y.1))

/-- The square of the length of a pair. -/
def size (X : V × V) : K := ip X.1 X.1 + ip X.2 X.2

/-- **What is lost with one more perspective** is the difference between two groupings without it. -/
theorem what_is_lost (a b c d : V) :
    size (t.withOneMore (a, b) (c, d))
      = size (a, b) * size (c, d)
        + 2 * ip (t.mul (t.mul d a) c + -t.mul d (t.mul a c)) b := by
  have k1 := t.keeps a c
  have k2 := t.keeps (t.back d) b
  have k3 := t.keeps d a
  have k4 := t.keeps b (t.back c)
  rw [t.back_keeps] at k2 k4
  have u1 := t.undone_first d (t.mul a c) b
  have u2 := t.undone_second c (t.mul d a) b
  have c1 := ip_comm (t.mul (t.back d) b) (t.mul a c)
  have c2 := ip_comm (t.mul b (t.back c)) (t.mul d a)
  simp only [withOneMore, size, ip_add, ip_add_right, ip_neg, ip_neg_right]
  grind

/-- **Nothing is lost with one more perspective exactly if the grouping is free without it.** -/
theorem nothing_is_lost_iff_grouping_free :
    (∀ X Y, size (t.withOneMore X Y) = size X * size Y)
      ↔ ∀ d a c, t.mul (t.mul d a) c = t.mul d (t.mul a c) := by
  constructor
  · intro kept d a c
    have h := t.what_is_lost a (t.mul (t.mul d a) c + -t.mul d (t.mul a c)) c d
    rw [kept] at h
    have z : ip (t.mul (t.mul d a) c + -t.mul d (t.mul a c))
        (t.mul (t.mul d a) c + -t.mul d (t.mul a c)) = 0 := by grind
    have := definite _ z
    grind
  · intro free X Y
    obtain ⟨a, b⟩ := X
    obtain ⟨c, d⟩ := Y
    have h := t.what_is_lost a b c d
    have z : t.mul (t.mul d a) c + -t.mul d (t.mul a c) = 0 := by
      rw [free]
      grind
    rw [z, ip_zero] at h
    grind

end Lossless

end OneAfterAnother

open OneAfterAnother
#print axioms the_result_tells_the_step
#print axioms the_same
#print axioms two_halves
#print axioms three_and_one
#print axioms Octonion.chain_inside
#print axioms Octonion.chain_outside
#print axioms Octonion.two_groupings
#print axioms two_orders
#print axioms around_a_triangle
#print axioms between_involves
#print axioms Lossless.what_is_lost
#print axioms Lossless.nothing_is_lost_iff_grouping_free
