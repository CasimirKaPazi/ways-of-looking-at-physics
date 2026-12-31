/-!
# What stands between

Companion to the note "What Stands Between". What stands between two perspectives is again a
perspective. How much a perspective sees is a whole number, its number of looks.

* `each_between_the_others`, `nothing_iff_same`, `any_reference`: voters. What stands between two of
  them is a voter, and each of the three stands between the two others. Any voter can be the one from
  which all others are described.
* `voters_follow_the_rule`: the numbers of yes and of differences of voters obey the rule below.
* `two_or_none`, `two_or_the_opposite`: how many dimensions the smallest kind has if two alike come to
  nothing, or to their opposite.
* `rule`, `least_and_most`, `nothing_between`: three perspectives form one whole if every look is paired
  with a look of another. So between n and m looks stand |n - m|, |n - m| + 2, ..., n + m.
* `ways_eq`, `each_in_one_way`: counting shows that each of them stands there in one way.
* `seen_from_elsewhere`: what somebody else can tell about what stands between two perspectives.
* `around_a_triangle`: going around a triangle of directions, one look is off by half the area.
* `seen_at_most`: with V directions one sees at most an obstruction of V - 3 looks.
* `few_and_many`, `opposite_place`: with a largest number k, everything stays the same if every number n
  is replaced by k - n.
* `no_largest_number`: if one look has a whole number of dimensions, there is no largest number of looks
  except one.

The file uses no library. To check it: `lean WhatStandsBetween.lean` (written for Lean 4.36.0).
-/

namespace WhatStandsBetween
open Lean.Grind

/-! ## Voters -/

section
variable {Question : Type}

/-- What stands between two voters: the questions they answer differently. A voter answers every
question with yes (`true`) or no (`false`), so this is a voter again. -/
def between (p q : Question → Bool) : Question → Bool := fun question => p question ^^ q question

/-- The voter who says no to everything. -/
def nothing : Question → Bool := fun _ => false

/-- **Each of the three stands between the two others.** -/
theorem each_between_the_others (p q : Question → Bool) :
    between q (between p q) = p ∧ between (between p q) p = q := by
  constructor <;> funext question <;> simp only [between] <;>
    cases p question <;> cases q question <;> rfl

theorem nothing_iff_same (p q : Question → Bool) : between p q = nothing ↔ p = q := by
  constructor
  · intro h
    funext question
    have here := congrFun h question
    simp only [between, nothing] at here
    revert here
    cases p question <;> cases q question <;> simp
  · intro h
    subst h
    funext question
    simp only [between, nothing]
    cases p question <;> rfl

/-- **Any voter can be the one from which all others are described.** What stands between p and q does
not depend on it. -/
theorem any_reference (reference p q : Question → Bool) :
    between (between reference p) (between reference q) = between p q := by
  funext question
  simp only [between]
  cases reference question <;> cases p question <;> cases q question <;> rfl

end

/-! ## How many dimensions the smallest kind has

Two alike, of d dimensions each, make d * d. What changes its sign if the two are exchanged has
`odd` dimensions, with 2 * odd = d * (d - 1), and what does not has `even`, with 2 * even = d * (d + 1). -/

/-- **Same or different.** If there is something besides nothing between two alike, and one of the two
parts is nothing, then d is 2, and nothing is the part that changes its sign. -/
theorem two_or_none (d odd even : Nat) (ho : 2 * odd + d = d * d) (he : 2 * even = d * d + d)
    (more : odd ≠ 0) (one : odd = 1 ∨ even = 1) : d = 2 ∧ odd = 1 := by
  match d with
  | 0 => omega
  | 1 => omega
  | 2 => omega
  | n + 3 =>
    exfalso
    have h : (n + 3) * (n + 3) = n * n + 6 * n + 9 := by grind
    omega

/-- **The two cases in which nothing new comes in.** The part that changes its sign is nothing, or it is
as large as the smallest kind itself, only for d = 2 and d = 3. -/
theorem two_or_the_opposite (d odd : Nat) (some_kind : 0 < d) (ho : 2 * odd + d = d * d) :
    (odd = 1 ∨ odd = d) ↔ (d = 2 ∨ d = 3) := by
  match d with
  | 0 => omega
  | 1 => omega
  | 2 => omega
  | 3 => omega
  | n + 4 =>
    have h : (n + 4) * (n + 4) = n * n + 8 * n + 16 := by grind
    omega

/-! ## The least and the most -/

/-- Three perspectives with n, m and r looks form one whole if every look is paired with a look of
another: c pairs between the first and the second, b between the first and the third, and a between the
second and the third. -/
def FormAWhole (n m r : Nat) : Prop := ∃ a b c, n = b + c ∧ m = a + c ∧ r = a + b

/-- **The rule.** The sum is even, and none of the three is larger than the two others together. This
treats the three alike. -/
theorem rule (n m r : Nat) :
    FormAWhole n m r ↔ (n + m + r) % 2 = 0 ∧ r ≤ n + m ∧ n ≤ m + r ∧ m ≤ n + r := by
  constructor
  · rintro ⟨a, b, c, hn, hm, hr⟩
    omega
  · intro h
    exact ⟨(m + r - n) / 2, (n + r - m) / 2, (n + m - r) / 2, by omega, by omega, by omega⟩

/-- **The least and the most.** What stands between n and m looks are n + m looks, less two for every
look that both have in common, and this can be any number up to the smaller of the two. -/
theorem least_and_most (n m r : Nat) :
    FormAWhole n m r ↔ ∃ common, common ≤ n ∧ common ≤ m ∧ r + 2 * common = n + m := by
  rw [rule]
  constructor
  · intro h
    exact ⟨(n + m - r) / 2, by omega, by omega, by omega⟩
  · rintro ⟨common, h1, h2, h3⟩
    omega

/-- Nothing can stand between two perspectives exactly if they see equally much. -/
theorem nothing_between (n m : Nat) : FormAWhole n m 0 ↔ n = m := by
  rw [rule]
  omega

/-- In how many ways x of n looks and y of m looks can be taken with x + y = c. If x counts the looks of
p that say no and y the looks of q that say yes, then yes minus no differs between p and q by
n + m - 2 c. -/
def ways (n m c : Nat) : Nat :=
  ((List.range (n + 1)).filter (fun x => decide (x ≤ c) && decide (c - x ≤ m))).length

theorem ways_eq (n m c : Nat) : ways n m c = if c ≤ n + m then min n c + 1 - (c - m) else 0 := by
  induction n with
  | zero =>
    have first : ways 0 m c = if c ≤ m then 1 else 0 := by
      unfold ways
      by_cases h : c ≤ m <;> simp [List.range_succ, h]
    rw [first]
    split <;> split <;> omega
  | succ n ih =>
    have step : ways (n + 1) m c = ways n m c + if n + 1 ≤ c ∧ c - (n + 1) ≤ m then 1 else 0 := by
      unfold ways
      rw [List.range_succ, List.filter_append, List.length_append]
      congr 1
      by_cases h : n + 1 ≤ c ∧ c - (n + 1) ≤ m
      · have yes : (decide (n + 1 ≤ c) && decide (c - (n + 1) ≤ m)) = true := by
          simp only [Bool.and_eq_true, decide_eq_true_eq]
          exact h
        rw [List.filter_cons, ite_eq_left yes, ite_eq_left h]
        rfl
      · have no : ¬(decide (n + 1 ≤ c) && decide (c - (n + 1) ≤ m)) = true := by
          simp only [Bool.and_eq_true, decide_eq_true_eq]
          exact h
        rw [List.filter_cons, ite_eq_right no, ite_eq_right h]
        rfl
    rw [step, ih]
    split <;> split <;> split <;> omega

/-- **Each in one way.** A perspective with r looks has each of the differences r, r - 2, ..., -r once. So
it stands between the two as often as there are ways to differ by r, less the ways to differ by r + 2.
With r = n + m - 2 c this is one, as long as c is at most the smaller of the two numbers, and none
after that. -/
theorem each_in_one_way (n m : Nat) :
    ways n m 0 = 1 ∧ ∀ c, 2 * (c + 1) ≤ n + m →
      ways n m (c + 1) = ways n m c + if c + 1 ≤ n ∧ c + 1 ≤ m then 1 else 0 := by
  constructor
  · rw [ways_eq]
    simp
  · intro c h
    rw [ways_eq, ways_eq]
    split <;> split <;> split <;> omega

/-- **Seen from elsewhere.** Let s looks stand between somebody and p, and t between them and q. Then at
least the difference of s and t stands between p and q, and it can be just this. -/
theorem seen_from_elsewhere (s t : Nat) :
    (∀ r, FormAWhole s t r → s ≤ t + r ∧ t ≤ s + r) ∧ FormAWhole s t ((s - t) + (t - s)) := by
  constructor
  · intro r h
    rw [rule] at h
    omega
  · rw [rule]
    omega

/-! ## Directions -/

section
variable {K : Type} [CommRing K]

/-- **Around a triangle.** A look that says yes along a direction is given by two complex numbers. For the
first direction these are a + b i and c + d i, for the second e + f i and g + h i, and for the third
j + k i and l + m i. `size` is the square of the length and `x`, `y`, `z` are the direction times this
size. The product of the three overlaps has the real part `size ...` and the imaginary part `volume`, as in
the formula for half the area of a triangle on the sphere. -/
theorem around_a_triangle (a b c d e f g h j k l m : K) :
    let size1 := a*a + b*b + c*c + d*d
    let x1 := 2*(a*c + b*d); let y1 := 2*(a*d - b*c); let z1 := a*a + b*b - c*c - d*d
    let size2 := e*e + f*f + g*g + h*h
    let x2 := 2*(e*g + f*h); let y2 := 2*(e*h - f*g); let z2 := e*e + f*f - g*g - h*h
    let size3 := j*j + k*k + l*l + m*m
    let x3 := 2*(j*l + k*m); let y3 := 2*(j*m - k*l); let z3 := j*j + k*k - l*l - m*m
    let re12 := a*e + b*f + c*g + d*h; let im12 := a*f - b*e + c*h - d*g
    let re23 := e*j + f*k + g*l + h*m; let im23 := e*k - f*j + g*m - h*l
    let re31 := j*a + k*b + l*c + m*d; let im31 := j*b - k*a + l*d - m*c
    let re := re12*re23 - im12*im23; let im := re12*im23 + im12*re23
    4 * (re*re31 - im*im31) = size1*size2*size3 + size1*(x2*x3 + y2*y3 + z2*z3)
        + size2*(x3*x1 + y3*y1 + z3*z1) + size3*(x1*x2 + y1*y2 + z1*z2)
      ∧ 4 * (re*im31 + im*re31) = x1*(y2*z3 - z2*y3) + y1*(z2*x3 - x2*z3) + z1*(x2*y3 - y2*x3) := by
  intros
  constructor <;> grind

end

/-- **Seen at most.** What is off around a triangle is given in parts of a turn, and it is seen as less
than half a turn in the one or the other sense. V directions make 2 V - 4 triangles. If all of them
together make `seen` full turns, this is at most V - 3. -/
theorem seen_at_most (parts : Int) (off : List Int) (seen : Int) (V : Nat) (three : 3 ≤ V)
    (number : off.length + 4 = 2 * V) (less : ∀ t ∈ off, 2 * t < parts ∧ -parts < 2 * t)
    (total : off.sum = parts * seen) : seen ≤ V - 3 ∧ 3 - (V : Int) ≤ seen := by
  have bound : ∀ l : List Int, (∀ t ∈ l, 2 * t < parts ∧ -parts < 2 * t) →
      2 * l.sum ≤ parts * l.length - l.length ∧ -(parts * l.length) + l.length ≤ 2 * l.sum := by
    intro l
    induction l with
    | nil => intro _; simp
    | cons t l ih =>
      intro h
      have here := h t (by simp)
      have rest := ih (fun s hs => h s (by simp [hs]))
      simp only [List.sum_cons, List.length_cons, Int.natCast_add, Int.natCast_one, Int.mul_add, Int.mul_one]
      omega
  have h := bound off less
  rw [total] at h
  have positive : 0 < parts := by
    match off, number with
    | [], number => simp at number; omega
    | t :: _, _ => have := less t (by simp); omega
  have length : (off.length : Int) = 2 * V - 4 := by omega
  rw [length] at h
  constructor
  · by_cases contrary : (V : Int) - 2 ≤ seen
    · have := Int.mul_le_mul_of_nonneg_left contrary (Int.le_of_lt positive)
      have e : parts * (2 * (V : Int) - 4) = 2 * (parts * (V - 2)) := by grind
      have e2 : 2 * (parts * seen) = 2 * (parts * seen) := rfl
      rw [e] at h
      omega
    · omega
  · by_cases contrary : seen ≤ 2 - (V : Int)
    · have := Int.mul_le_mul_of_nonneg_left contrary (Int.le_of_lt positive)
      have e : parts * (2 * (V : Int) - 4) = -(2 * (parts * (2 - V))) := by grind
      rw [e] at h
      omega
    · omega

/-! ## A largest number of looks -/

/-- The rule with a largest number k: the three together have at most 2 k looks. -/
def FormAWholeWithin (k n m r : Nat) : Prop := FormAWhole n m r ∧ n + m + r ≤ 2 * k

/-- **Voters follow the rule.** For every question a list gives the answers of p and of q. The numbers of
yes of p and of q and the number of differences form a whole, and k is the number of questions. -/
theorem voters_follow_the_rule (answers : List (Bool × Bool)) :
    FormAWholeWithin answers.length (answers.countP (fun x => x.1)) (answers.countP (fun x => x.2))
      (answers.countP (fun x => x.1 ^^ x.2)) := by
  suffices h : ∃ a b c, answers.countP (fun x => x.1) = b + c ∧ answers.countP (fun x => x.2) = a + c
      ∧ answers.countP (fun x => x.1 ^^ x.2) = a + b ∧ a + b + c ≤ answers.length by
    obtain ⟨a, b, c, h1, h2, h3, h4⟩ := h
    exact ⟨⟨a, b, c, h1, h2, h3⟩, by omega⟩
  induction answers with
  | nil => exact ⟨0, 0, 0, by simp⟩
  | cons x rest ih =>
    obtain ⟨a, b, c, h1, h2, h3, h4⟩ := ih
    obtain ⟨p, q⟩ := x
    cases p <;> cases q <;> simp [h1, h2, h3]
    · exact ⟨a, b, c, rfl, rfl, rfl, by omega⟩
    · exact ⟨a + 1, b, c, by omega, by omega, by omega, by omega⟩
    · exact ⟨a, b + 1, c, by omega, by omega, by omega, by omega⟩
    · exact ⟨a, b, c + 1, by omega, by omega, by omega, by omega⟩

/-- **Few and many.** Nothing that stands between perspectives changes if every number n is replaced by
k - n. -/
theorem few_and_many (k n m r : Nat) (hn : n ≤ k) (hm : m ≤ k) :
    FormAWholeWithin k n m r ↔ FormAWholeWithin k (k - n) (k - m) r := by
  unfold FormAWholeWithin
  rw [rule, rule]
  omega

/-- Seen from the one who sees everything, n looks are k - n looks. -/
theorem opposite_place (k n r : Nat) (hn : n ≤ k) : FormAWholeWithin k k n r ↔ r = k - n := by
  unfold FormAWholeWithin
  rw [rule]
  omega

/-- The number of dimensions of n looks, if one look has d. One look more leads from n looks to n - 1 or
to n + 1 looks, so d * dimensions n = dimensions (n - 1) + dimensions (n + 1). -/
def dimensions (d : Int) : Nat → Int
  | 0 => 1
  | 1 => d
  | n + 2 => d * dimensions d (n + 1) - dimensions d n

/-- **No largest number.** If one look has a whole number of dimensions, the kinds do not run out after
k looks, except for k = 1. -/
theorem no_largest_number (d : Int) (one_look : 0 < d) (k : Nat)
    (there : ∀ n, n ≤ k → 0 < dimensions d n) (runs_out : dimensions d (k + 1) = 0) : k = 1 := by
  by_cases large : 2 ≤ d
  · exfalso
    have grows : ∀ n, 0 < dimensions d n ∧ dimensions d n < dimensions d (n + 1) := by
      intro n
      induction n with
      | zero => simp [dimensions]; omega
      | succ n ih =>
        refine ⟨by omega, ?_⟩
        show dimensions d (n + 1) < d * dimensions d (n + 1) - dimensions d n
        have := Int.mul_le_mul_of_nonneg_right large (show 0 ≤ dimensions d (n + 1) by omega)
        omega
    have := grows (k + 1)
    omega
  · have d_is_one : d = 1 := by omega
    subst d_is_one
    match k with
    | 0 => simp [dimensions] at runs_out
    | 1 => rfl
    | n + 2 =>
      have two := there 2 (by omega)
      simp [dimensions] at two

end WhatStandsBetween
