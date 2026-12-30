/-!
# From votes to relations

Companion to the note "From Votes to Relations".

* `ranking_iff_closes`: three comparisons are a ranking and not a cycle exactly if there is a
  sign for the fourth face of the tetrahedron with which the four signs add up to zero.
* `transitive_if_closed`: for any number of alternatives, signs on the triangles that add up to
  zero on every tetrahedron give a transitive order around every corner.
* `everyone_changes`: if a question is turned into its opposite step by step, the voters who
  change in the single steps are together at least as many as there are voters.
* `no_voters_if_smooth`: so the number of steps is limited, if in N steps at most the share C/N²
  of the voters changes each time.
* `nothing_in_common`: the four answers of one tetrahedron add up to zero from one direction, those
  of a second from another, and the two have one answer in common. No state does this.
* `spin_half`: the property of a spin ½ that is used there, for all directions that are neither
  equal nor opposite.

The file uses no library. To check it: `lean FromVotesToRelations.lean` (written for Lean 4.36.0).
-/

namespace FromVotesToRelations
open Lean.Grind

/-! ## A ranking closes -/

/-- The sign of an answer. -/
def sign (yes : Bool) : Int := if yes then 1 else -1

/-- `ab` says whether a is ranked above b, and so on around the triangle. If all three answers are
the same, they form a cycle. Otherwise a fourth sign can be found that brings the sum to zero. -/
theorem ranking_iff_closes (ab bc ca : Bool) :
    (∃ abc, sign ab + sign bc + sign ca + sign abc = 0) ↔ ¬(ab = bc ∧ bc = ca) := by
  cases ab <;> cases bc <;> cases ca <;> decide

/-- Every triangle x, y, z has a sign `s x y z`, and the four signs of every tetrahedron add up to
zero, with the orientation taken into account. Seen from any corner v, "x comes before y" is then
transitive. -/
theorem transitive_if_closed {Corner : Type} (s : Corner → Corner → Corner → Int)
    (sign_only : ∀ x y z, s x y z ≤ 1)
    (closed : ∀ w x y z, s x y z - s w y z + s w x z - s w x y = 0)
    (v x y z : Corner) (xy : s v x y = 1) (yz : s v y z = 1) : s v x z = 1 := by
  have c := closed v x y z
  have a := sign_only x y z
  have b := sign_only v x z
  omega

/-! ## Smooth relations have no voters -/

/-- The sum of f 0, ..., f (steps - 1). -/
def sumTo : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | steps + 1, f => sumTo steps f + f steps

theorem sumTo_add (steps : Nat) (f g : Nat → Nat) :
    sumTo steps (fun k => f k + g k) = sumTo steps f + sumTo steps g := by
  induction steps with
  | zero => rfl
  | succ n ih => simp only [sumTo, ih]; omega

theorem sumTo_le (steps : Nat) (f : Nat → Nat) (most : Nat) (h : ∀ k, k < steps → f k ≤ most) :
    sumTo steps f ≤ steps * most := by
  induction steps with
  | zero => simp [sumTo]
  | succ n ih =>
    have h1 := ih (fun k hk => h k (by omega))
    have h2 := h n (by omega)
    simp only [sumTo, Nat.succ_mul]
    omega

variable {Voter : Type}

/-- 1 if the voter answers differently at the stages k and k + 1, otherwise 0. -/
def changes (answer : Nat → Voter → Bool) (v : Voter) (k : Nat) : Nat :=
  if answer k v = answer (k + 1) v then 0 else 1

/-- The number of voters who change their answer from the stage k to the stage k + 1. -/
def changed (answer : Nat → Voter → Bool) (voters : List Voter) (k : Nat) : Nat :=
  match voters with
  | [] => 0
  | v :: others => changes answer v k + changed answer others k

/-- Who ends with another answer than at the beginning has changed at least once. -/
theorem changes_once (answer : Nat → Voter → Bool) (v : Voter) (steps : Nat)
    (h : answer 0 v ≠ answer steps v) : 1 ≤ sumTo steps (changes answer v) := by
  induction steps with
  | zero => exact absurd rfl h
  | succ n ih =>
    simp only [sumTo]
    by_cases same : answer 0 v = answer n v
    · have now : ¬ answer n v = answer (n + 1) v := fun e => h (same.trans e)
      have : changes answer v n = 1 := by simp [changes, now]
      omega
    · have := ih same
      omega

/-- **Everyone changes at least once**, so the numbers of those who change in the single steps add
up to at least the number of voters. -/
theorem everyone_changes (answer : Nat → Voter → Bool) (voters : List Voter) (steps : Nat)
    (h : ∀ v ∈ voters, answer 0 v ≠ answer steps v) :
    voters.length ≤ sumTo steps (changed answer voters) := by
  induction voters with
  | nil => simp
  | cons v others ih =>
    have one := changes_once answer v steps (h v (by simp))
    have rest := ih (fun w hw => h w (by simp [hw]))
    have both : changed answer (v :: others)
        = fun k => changes answer v k + changed answer others k := rfl
    rw [both, sumTo_add]
    simp only [List.length_cons]
    omega

/-- **Smooth relations have no voters.** If a question is turned into its opposite in N steps, and
in every step at most the share C/N² of the voters changes, then N is at most C. For a relation
that is smooth such a C can be given for all N at once. -/
theorem no_voters_if_smooth (answer : Nat → Voter → Bool) (voters : List Voter) (steps C : Nat)
    (some_voters : 0 < voters.length) (some_steps : 0 < steps)
    (opposite : ∀ v ∈ voters, answer 0 v ≠ answer steps v)
    (smooth : ∀ k, k < steps → changed answer voters k * (steps * steps) ≤ C * voters.length) :
    steps ≤ C := by
  have all := everyone_changes answer voters steps opposite
  have scaled : ∀ n, sumTo n (fun k => changed answer voters k * (steps * steps))
      = sumTo n (changed answer voters) * (steps * steps) := by
    intro n
    induction n with
    | zero => simp [sumTo]
    | succ m ih => simp only [sumTo, ih, Nat.add_mul]
  have most := sumTo_le steps (fun k => changed answer voters k * (steps * steps)) _ smooth
  rw [scaled] at most
  have h1 : voters.length * (steps * steps) ≤ steps * (C * voters.length) :=
    Nat.le_trans (Nat.mul_le_mul_right _ all) most
  have h2 : (steps * voters.length) * steps ≤ (steps * voters.length) * C := by
    have e1 : voters.length * (steps * steps) = (steps * voters.length) * steps := by grind
    have e2 : steps * (C * voters.length) = (steps * voters.length) * C := by grind
    rwa [e1, e2] at h1
  exact Nat.le_of_mul_le_mul_left h2 (Nat.mul_pos some_steps some_voters)

/-! ## Two perspectives with a common question -/

section
variable {State : Type} [IntModule State]

/-- **Nothing in common from two directions.** `p` is the question of the common face from the
direction of the first perspective, `q` the same from the direction of the second. `X` is the sum
of the other three answers of the first, `Y` that of the second. Answers of different faces can be
exchanged. `apart` is the property of a spin ½ shown below in `spin_half`. If the four answers of
the first and the four answers of the second add up to zero in a state, the state is zero. -/
theorem nothing_in_common (p q X Y : State → State)
    (p_neg : ∀ s, p (-s) = -p s) (q_neg : ∀ s, q (-s) = -q s)
    (X_neg : ∀ s, X (-s) = -X s) (Y_neg : ∀ s, Y (-s) = -Y s)
    (p_Y : ∀ s, p (Y s) = Y (p s)) (q_X : ∀ s, q (X s) = X (q s)) (X_Y : ∀ s, X (Y s) = Y (X s))
    (apart : ∀ s, p (q s) = q (p s) → s = 0)
    (s : State) (first : p s + X s = 0) (second : q s + Y s = 0) : s = 0 := by
  have hp : p s = -X s := by grind
  have hq : q s = -Y s := by grind
  apply apart
  rw [hq, p_neg, p_Y, hp, Y_neg, q_neg, q_X, hq, X_neg, X_Y]

end

/-- States that can be multiplied by the numbers `K`. -/
class Amplitudes (K : outParam Type) [Field K] (State : Type) extends IntModule State where
  times : K → State → State
  times_add : ∀ c s r, times c (s + r) = times c s + times c r
  add_times : ∀ c d s, times (c + d) s = times c s + times d s
  mul_times : ∀ c d s, times (c * d) s = times c (times d s)
  one_times : ∀ s, times 1 s = s

open Amplitudes in
/-- **The property of a spin ½.** Asking twice from one direction changes nothing, and for two
directions pq + qp is twice the number c, the cosine of the angle between them. If c is neither 1
nor -1, no state is indifferent to the order of the two questions. -/
theorem spin_half {K State : Type} [Field K] [IsCharP K 0] [Amplitudes K State] (c : K)
    (p q : State → State)
    (p_times : ∀ d s, p (times d s) = times d (p s)) (q_times : ∀ d s, q (times d s) = times d (q s))
    (p_twice : ∀ s, p (p s) = s) (q_twice : ∀ s, q (q s) = s)
    (angle : ∀ s, p (q s) + q (p s) = times (2 * c) s)
    (not_parallel : c * c ≠ 1) (s : State) (h : p (q s) = q (p s)) : s = 0 := by
  -- half of the sum is the number c
  have half : p (q s) = times c s := by
    have a := angle s
    rw [← h] at a
    have two : times (2 : K) (p (q s)) = times (2 : K) (times c s) := by
      have e : (2 : K) = 1 + 1 := by grind
      rw [← mul_times, ← a, e, add_times, one_times]
    have cancel : ∀ r : State, times (1 / 2 : K) (times (2 : K) r) = r := by
      intro r
      have e : (1 / 2 : K) * 2 = 1 := by grind
      rw [← mul_times, e, one_times]
    rw [← cancel (p (q s)), two, cancel]
  -- so q s is c times p s, and s is c times c times s
  have hq : q s = times c (p s) := by
    have := congrArg p half
    rwa [p_twice, p_times] at this
  have hs : s = times (c * c) s := by
    have := congrArg q hq
    rw [q_twice, q_times, ← h, half, ← mul_times] at this
    exact this
  have zero_times : times (0 : K) s = 0 := by
    have a := add_times (0 : K) 0 s
    have e : (0 : K) + 0 = 0 := by grind
    rw [e] at a
    grind
  have times_zero : ∀ d : K, times d (0 : State) = 0 := by
    intro d
    have a := times_add d (0 : State) 0
    have e : (0 : State) + 0 = 0 := by grind
    rw [e] at a
    grind
  have gone : times (1 - c * c) s = 0 := by
    have a := add_times (1 - c * c) (c * c) s
    have e : (1 - c * c) + c * c = 1 := by grind
    rw [e, one_times, ← hs] at a
    grind
  have inverse : (1 / (1 - c * c)) * (1 - c * c) = 1 := by grind
  have := congrArg (times (1 / (1 - c * c))) gone
  rwa [← mul_times, inverse, one_times, times_zero] at this

end FromVotesToRelations

open FromVotesToRelations
#print axioms ranking_iff_closes
#print axioms transitive_if_closed
#print axioms everyone_changes
#print axioms no_voters_if_smooth
#print axioms nothing_in_common
#print axioms spin_half
