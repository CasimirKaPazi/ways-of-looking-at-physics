/-!
# How much can be glued

Three perspectives are related in pairs, so there are three relations, one for each side of a
triangle. Relations can be mixed, and they have a length. *Nothing is lost* if any two relations
of length one leave a third one of length one with which the triangle closes. Putting two
relations together then keeps lengths, and this is how it is stated here (`Lossless`).

* `square`, the law of the square: let two values on one side and two on another meet so that two
  of the four combinations close by the same third relation. Then the other two close by opposite
  ones.
* `apart_without_contradiction`: without contradiction all four combinations stay apart.
* `no_three_if_order_free`: if the order does not matter, there are no three values that can be
  told apart.
* `no_three_units_if_grouping_free`: if the grouping does not matter, there are no three
  independent units.
* `no_four_units`: in any case there are no four.
* `fourth_triangle`: let one of four perspectives be related to the others by three independent
  units, and let every triangle that it takes part in close. Then the triangle of the other three
  contradicts itself.
* `no_reference_of_ones_own`: the perspective between two relations can turn its reference alone
  only by what the grouping leaves free, so not at all in the direction of a unit that has two
  further independent units.
* `six_triangles`: six triangles in which the order matters cannot be held by three separate
  observers.

The step from units to numbers of values is made in the note and not here. It is that two units
make at least four values, three make at least eight, and as long as the space has further
directions there is a further unit.

The numbers `K` stand for the real numbers. Of these it is only used that they are a field in
which counting does not come back to zero, and in one place that they are ordered.

The file uses no library. To check it: `lean HowMuchCanBeGlued.lean` (written for Lean 4.36.0).
-/

set_option linter.unusedSectionVars false

namespace HowMuchCanBeGlued
open Lean.Grind

/-! ## Relations -/

/-- What a relation on one side of the triangle can be. Relations can be mixed, that is, added and
subtracted. The number `ip x y` is 0 if x and y can be told apart completely, and `ip x x` is the
square of the length of x. Only the relation that is nothing has the length zero. -/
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

/-- A relation of length one is not its own opposite. -/
theorem not_opposite (x : V) (h : ip x x = 1) : x ≠ -x := by
  intro e
  have h1 := ip_neg x x
  rw [← e] at h1
  grind

theorem apart_comm {x y : V} (h : ip x y = 0) : ip y x = 0 := by
  rw [ip_comm, h]

end

/-! ## Nothing is lost -/

/-- For relations x and y on two sides, `close x y` is the relation on the third side with which
the triangle closes. Mixtures go to mixtures, and lengths are kept. -/
structure Lossless (U V W : Type) [Relations K U] [Relations K V] [Relations K W] where
  close : U → V → W
  add_close : ∀ x x' y, close (x + x') y = close x y + close x' y
  close_add : ∀ x y y', close x (y + y') = close x y + close x y'
  keeps : ∀ x y, ip (close x y) (close x y) = ip x x * ip y y

namespace Lossless
variable {U V W : Type} [Relations K U] [Relations K V] [Relations K W] (t : Lossless U V W)

theorem first_side (x x' : U) (y : V) : ip (t.close x y) (t.close x' y) = ip x x' * ip y y := by
  have h := t.keeps (x + x') y
  have h1 := t.keeps x y
  have h2 := t.keeps x' y
  rw [t.add_close] at h
  simp only [ip_add, ip_add_right] at h
  have c1 := ip_comm (t.close x y) (t.close x' y)
  have c2 := ip_comm x x'
  grind

theorem second_side (x : U) (y y' : V) : ip (t.close x y) (t.close x y') = ip x x * ip y y' := by
  have h := t.keeps x (y + y')
  have h1 := t.keeps x y
  have h2 := t.keeps x y'
  rw [t.close_add] at h
  simp only [ip_add, ip_add_right] at h
  have c1 := ip_comm (t.close x y) (t.close x y')
  have c2 := ip_comm y y'
  grind

/-- Two values on one side and two on another, in all four combinations. -/
theorem combinations (x x' : U) (y y' : V) :
    ip (t.close x y) (t.close x' y') + ip (t.close x y') (t.close x' y)
      = 2 * (ip x x' * ip y y') := by
  have h := t.first_side x x' (y + y')
  have h1 := t.first_side x x' y
  have h2 := t.first_side x x' y'
  rw [t.close_add, t.close_add] at h
  simp only [ip_add, ip_add_right] at h
  have c := ip_comm y y'
  grind

/-- **The law of the square.** Let x and x' be told apart, and let x with y and x' with y' close by
the same third relation. Then x' with y and x with y' close by opposite ones. -/
theorem square (x x' : U) (y y' : V) (hx : ip x x = 1) (hx' : ip x' x' = 1) (h : ip x x' = 0)
    (e : t.close x y = t.close x' y') : t.close x' y = -t.close x y' := by
  have h4 := t.combinations x x' y y'
  have k1 := t.keeps x y
  have k2 := t.keeps x' y'
  have k3 := t.keeps x' y
  have k4 := t.keeps x y'
  rw [e] at h4 k1
  have z : ip (t.close x' y + t.close x y') (t.close x' y + t.close x y') = 0 := by
    simp only [ip_add, ip_add_right]
    have c := ip_comm (t.close x y') (t.close x' y)
    grind
  have := definite _ z
  grind

/-- **Without contradiction all combinations stay apart.** If no two of the combinations point
against each other, then any two of them are told apart completely, and the third side needs a
value for each combination. -/
theorem apart_without_contradiction
    [LE K] [LT K] [Std.LawfulOrderLT K] [Std.IsLinearOrder K] [OrderedRing K]
    (x x' : U) (y y' : V) (hy : ip y y' = 0)
    (p : 0 ≤ ip (t.close x y) (t.close x' y')) (q : 0 ≤ ip (t.close x y') (t.close x' y)) :
    ip (t.close x y) (t.close x' y') = 0 ∧ ip (t.close x y') (t.close x' y) = 0 := by
  have h4 := t.combinations x x' y y'
  rw [hy] at h4
  constructor <;> grind

end Lossless

/-! ## If the order does not matter -/

/-- **At most two values.** Let the relations on two sides be of one kind, and let their order not
matter. By the law of the square, two values that can be told apart have opposite squares. Three
things cannot be opposite in pairs. -/
theorem no_three_if_order_free {V W : Type} [Relations K V] [Relations K W] (t : Lossless V V W)
    (free : ∀ x y, t.close x y = t.close y x) (a b c : V)
    (ha : ip a a = 1) (hb : ip b b = 1) (hc : ip c c = 1)
    (hab : ip a b = 0) (hbc : ip b c = 0) (hca : ip c a = 0) : False := by
  have ab := t.square a b b a ha hb hab (free a b)
  have bc := t.square b c c b hb hc hbc (free b c)
  have ca := t.square c a a c hc ha hca (free c a)
  have one : ip (t.close a a) (t.close a a) = 1 := by
    rw [t.keeps, ha]
    grind
  exact not_opposite _ one (by grind)

/-! ## With a reference

Now all three sides are of one kind, and one relation is the reference: closing with it changes
nothing. This is a choice of names and can always be made. -/

structure Referred (V : Type) [Relations K V] extends Lossless V V V where
  one : V
  one_close : ∀ x, close one x = x
  close_one : ∀ x, close x one = x
  one_length : ip one one = 1

namespace Referred
variable {V : Type} [Relations K V] (t : Referred V)

/-- A unit is a relation of length one that is told apart from the reference. -/
def Unit (a : V) : Prop := ip t.one a = 0 ∧ ip a a = 1

theorem neg_close (x y : V) : t.close (-x) y = -t.close x y := by
  have h := t.add_close (-x) x y
  have z := t.add_close (0 : V) 0 y
  have h0 : -x + x = (0 : V) := by grind
  have z0 : (0 : V) + 0 = 0 := by grind
  rw [h0] at h
  rw [z0] at z
  grind

theorem close_neg (x y : V) : t.close x (-y) = -t.close x y := by
  have h := t.close_add x (-y) y
  have z := t.close_add x (0 : V) 0
  have h0 : -y + y = (0 : V) := by grind
  have z0 : (0 : V) + 0 = 0 := by grind
  rw [h0] at h
  rw [z0] at z
  grind

variable {t}

/-- A unit applied twice gives the opposite. -/
theorem twice {a : V} (ha : t.Unit a) (x : V) : t.close a (t.close a x) = -x := by
  have h := t.square t.one a (t.close a x) x t.one_length ha.2 ha.1 (t.one_close _)
  rwa [t.one_close] at h

/-- Exchanging two units that are told apart changes the sign. -/
theorem exchange {a b : V} (ha : t.Unit a) (hb : t.Unit b) (hab : ip a b = 0) (x : V) :
    t.close a (t.close b x) = -t.close b (t.close a x) := by
  -- b does the same as a, then b, then a
  have key : ∀ y, t.close b y = t.close a (t.close b (t.close a y)) := by
    intro y
    have e : t.close a y = t.close b (-t.close b (t.close a y)) := by
      rw [t.close_neg, twice hb]
      grind
    have h := t.square a b y _ ha.2 hb.2 hab e
    rw [t.close_neg] at h
    grind
  have h := key (t.close a x)
  rw [twice ha, t.close_neg, t.close_neg] at h
  grind

theorem swap {a b : V} (ha : t.Unit a) (hb : t.Unit b) (hab : ip a b = 0) :
    t.close a b = -t.close b a := by
  have h := exchange ha hb hab t.one
  rwa [t.close_one, t.close_one] at h

/-- Taking a unit to the other side of `ip` changes the sign. -/
theorem across {a : V} (ha : t.Unit a) (x y : V) :
    ip (t.close a x) y = -ip x (t.close a y) := by
  have h := t.second_side a (t.close a x) y
  rw [twice ha, ip_neg, ha.2] at h
  grind

/-- Two units that are told apart make a third. -/
theorem unit_close {a b : V} (ha : t.Unit a) (hb : t.Unit b) (hab : ip a b = 0) :
    t.Unit (t.close a b) := by
  constructor
  · have h := across ha b t.one
    rw [t.close_one, ip_comm b a, hab] at h
    rw [ip_comm]
    grind
  · rw [t.keeps, ha.2, hb.2]
    grind

/-- Three units, none of which is made of the other two. -/
structure Independent (t : Referred V) (a b c : V) : Prop where
  ua : t.Unit a
  ub : t.Unit b
  uc : t.Unit c
  ab : ip a b = 0
  ac : ip a c = 0
  bc : ip b c = 0
  ab_c : ip (t.close a b) c = 0

/-- **Regrouping three independent units changes the sign**, because it takes three exchanges:
(ab)c = -c(ab) = a(cb) = -a(bc). -/
theorem regroup {a b c : V} (h : t.Independent a b c) :
    t.close (t.close a b) c = -t.close a (t.close b c) := by
  have s1 := swap (unit_close h.ua h.ub h.ab) h.uc h.ab_c
  have s2 := exchange h.uc h.ua (apart_comm h.ac) b
  have s3 := swap h.uc h.ub (apart_comm h.bc)
  rw [s1, s2, s3, t.close_neg]
  grind

/-- **No reference of one's own.** Let x and y be relations that meet in one perspective. If it
turns its reference by u, x becomes xu, and y becomes u backwards and then y. The other two
perspectives do not notice this if (xu)y' = x(uy') for all x and y'. Then u has no part in the
direction of a, if a lies between two units b and c and the three are independent. -/
theorem no_reference_of_ones_own {a b c u : V} (h : t.Independent b a c)
    (unnoticed : t.close (t.close b u) c = t.close b (t.close u c)) : ip u a = 0 := by
  have left := t.first_side (t.close b u) (t.close b a) c
  have right := t.second_side b (t.close u c) (t.close a c)
  rw [t.second_side, unnoticed, regroup h, ip_comm, ip_neg, ip_comm, right, t.first_side,
    h.ua.2, h.uc.2] at left
  grind

/-! ## If the grouping does not matter -/

/-- **At most four values.** If longer chains of relations can be grouped in any way, there are no
three independent units. -/
theorem no_three_units_if_grouping_free
    (free : ∀ x y z, t.close (t.close x y) z = t.close x (t.close y z))
    {a b c : V} (h : t.Independent a b c) : False := by
  have r := regroup h
  rw [free] at r
  have length : ip (t.close a (t.close b c)) (t.close a (t.close b c)) = 1 := by
    rw [t.keeps, t.keeps, h.ua.2, h.ub.2, h.uc.2]
    grind
  exact not_opposite _ length r

/-! ## In any case -/

/-- Four units, none of which is made of the other three. -/
structure FourIndependent (t : Referred V) (a b c d : V) : Prop where
  three : t.Independent a b c
  ud : t.Unit d
  ad : ip a d = 0
  bd : ip b d = 0
  cd : ip c d = 0
  ab_d : ip (t.close a b) d = 0
  ac_d : ip (t.close a c) d = 0
  bc_d : ip (t.close b c) d = 0
  abc_d : ip (t.close (t.close a b) c) d = 0

/-- **At most eight values.** Four independent units can be regrouped from ((ab)c)d to a(b(cd)) in
two steps and in three. Every step changes the sign. -/
theorem no_four_units {a b c d : V} (h : t.FourIndependent a b c d) : False := by
  obtain ⟨i, ud, ad, bd, cd, abd, acd, bcd, abcd⟩ := h
  have uab := unit_close i.ua i.ub i.ab
  have ubc := unit_close i.ub i.uc i.bc
  have ucd := unit_close i.uc ud cd
  have ba := swap i.ub i.ua (apart_comm i.ab)
  have ca := swap i.uc i.ua (apart_comm i.ac)
  have cb := swap i.uc i.ub (apart_comm i.bc)
  have cab := swap i.uc uab (apart_comm i.ab_c)
  -- cd is told apart from a, b and ab, and bc from a
  have a_cd : ip a (t.close c d) = 0 := by
    have := across i.uc a d
    rw [ca, ip_neg, acd] at this
    grind
  have b_cd : ip b (t.close c d) = 0 := by
    have := across i.uc b d
    rw [cb, ip_neg, bcd] at this
    grind
  have ab_cd : ip (t.close a b) (t.close c d) = 0 := by
    have := across i.uc (t.close a b) d
    rw [cab, ip_neg, abcd] at this
    grind
  have a_bc : ip a (t.close b c) = 0 := by
    have := across i.ub a c
    rw [ba, ip_neg, i.ab_c] at this
    grind
  have r := regroup i
  have a_bc_d : ip (t.close a (t.close b c)) d = 0 := by
    rw [r, ip_neg] at abcd
    grind
  -- two steps: ((ab)c)d, (ab)(cd), a(b(cd))
  have two₁ := regroup (t := t) ⟨uab, i.uc, ud, i.ab_c, abd, cd, abcd⟩
  have two₂ := regroup (t := t) ⟨i.ua, i.ub, ucd, i.ab, a_cd, b_cd, ab_cd⟩
  -- three steps: ((ab)c)d, (a(bc))d, a((bc)d), a(b(cd))
  have three₁ : t.close (t.close (t.close a b) c) d = -t.close (t.close a (t.close b c)) d := by
    rw [r, t.neg_close]
  have three₂ := regroup (t := t) ⟨i.ua, ubc, ud, a_bc, ad, bcd, a_bc_d⟩
  have three₃ : t.close a (t.close (t.close b c) d) = -t.close a (t.close b (t.close c d)) := by
    rw [regroup (t := t) ⟨i.ub, i.uc, ud, i.bc, bd, cd, bcd⟩, t.close_neg]
  have length : ip (t.close a (t.close b (t.close c d))) (t.close a (t.close b (t.close c d)))
      = 1 := by
    rw [t.keeps, t.keeps, t.keeps, i.ua.2, i.ub.2, i.uc.2, ud.2]
    grind
  exact not_opposite _ length (by grind)

/-! ## Four perspectives

Let a, b and c be the relations of three perspectives to a fourth one, and let every triangle that
the fourth takes part in close. This fixes the relations among the three. The first and the second
are related by "a, and then b backwards", and so on. For a unit, backwards is the opposite. -/

/-- If the grouping does not matter, the triangle of the three closes as well. Here b' is b
backwards, and c' is c backwards. -/
theorem fourth_triangle_closes
    (free : ∀ x y z, t.close (t.close x y) z = t.close x (t.close y z))
    {b b' : V} (back : t.close b' b = t.one) (a c' : V) :
    t.close (t.close a b') (t.close b c') = t.close a c' := by
  rw [free, ← free b' b c', back, t.one_close]

/-- **For three independent units it contradicts itself completely.** -/
theorem fourth_triangle {a b c : V} (h : t.Independent a b c) :
    t.close (t.close a (-b)) (t.close b (-c)) = -t.close a (-c) := by
  have ba := swap h.ub h.ua (apart_comm h.ab)
  have a_bc : ip a (t.close b c) = 0 := by
    have := across h.ub a c
    rw [ba, ip_neg, h.ab_c] at this
    grind
  have b_bc : ip b (t.close b c) = 0 := by
    have := t.second_side b t.one c
    rw [t.close_one, h.uc.1] at this
    grind
  have ab_bc : ip (t.close a b) (t.close b c) = 0 := by
    have := across h.ub (t.close a b) c
    have bb : t.close b b = -t.one := by
      have := twice h.ub t.one
      rwa [t.close_one] at this
    rw [exchange h.ub h.ua (apart_comm h.ab), bb, t.close_neg, t.close_one] at this
    have back : - -a = a := by grind
    rw [back, h.ac] at this
    grind
  have r := regroup (t := t) ⟨h.ua, h.ub, unit_close h.ub h.uc h.bc, h.ab, a_bc, b_bc, ab_bc⟩
  rw [twice h.ub, t.close_neg] at r
  rw [t.close_neg, t.close_neg, t.close_neg, t.neg_close, t.close_neg]
  grind

end Referred

/-! ## Separate observers -/

/-- Three observers share a state. `X q` is what happens to the state when the first is asked the
question q, and in the same way `Y` for the second and `Z` for the third. To ask an observer the
same thing twice in a row changes nothing, and it does not matter in which order two different
observers are asked. `opposite s` is the state s with the other sign. -/
structure Observers (Question State : Type) where
  X : Question → State → State
  Y : Question → State → State
  Z : Question → State → State
  opposite : State → State
  X_twice : ∀ q s, X q (X q s) = s
  Y_twice : ∀ q s, Y q (Y q s) = s
  Z_twice : ∀ q s, Z q (Z q s) = s
  Y_X : ∀ p q s, Y p (X q s) = X q (Y p s)
  Z_X : ∀ p q s, Z p (X q s) = X q (Z p s)
  Z_Y : ∀ p q s, Z p (Y q s) = Y q (Z p s)
  X_opposite : ∀ q s, X q (opposite s) = opposite (X q s)
  Y_opposite : ∀ q s, Y q (opposite s) = opposite (Y q s)
  Z_opposite : ∀ q s, Z q (opposite s) = opposite (Z q s)

/-- **Six triangles that no three separate observers can hold.** Five of them close and one
contradicts, and each question is asked in two of them. In the order used here every observer is
asked the same question twice with nothing in between that has not cancelled already. So all six
together change nothing, but the state should have become its opposite. -/
theorem six_triangles {Question State : Type} (o : Observers Question State)
    (one a b ab : Question) (s : State) (h : o.opposite s ≠ s)
    (h1 : o.X a (o.Y b (o.Z ab s)) = s)
    (h2 : o.X b (o.Y a (o.Z ab s)) = o.opposite s)
    (h3 : o.X b (o.Y one (o.Z b s)) = s)
    (h4 : o.X a (o.Y one (o.Z a s)) = s)
    (h5 : o.X one (o.Y a (o.Z a s)) = s)
    (h6 : o.X one (o.Y b (o.Z b s)) = s) : False := by
  have all : o.X a (o.Y b (o.Z ab (o.X b (o.Y a (o.Z ab (o.X b (o.Y one (o.Z b
      (o.X a (o.Y one (o.Z a (o.X one (o.Y a (o.Z a (o.X one (o.Y b (o.Z b s)))))))))))))))))
      = o.opposite s := by
    rw [h6, h5, h4, h3, h2, o.Z_opposite, o.Y_opposite, o.X_opposite, h1]
  simp only [o.Y_X, o.Z_X, o.Z_Y, o.X_twice, o.Y_twice, o.Z_twice] at all
  exact h all.symm

end HowMuchCanBeGlued

open HowMuchCanBeGlued
#print axioms Lossless.square
#print axioms Lossless.apart_without_contradiction
#print axioms no_three_if_order_free
#print axioms Referred.no_reference_of_ones_own
#print axioms Referred.no_three_units_if_grouping_free
#print axioms Referred.no_four_units
#print axioms Referred.fourth_triangle_closes
#print axioms Referred.fourth_triangle
#print axioms six_triangles
