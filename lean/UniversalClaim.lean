/-!
# What a model can claim about itself

Three demands on a model:

* it claims to be universal,
* it has a sentence that says of itself "I do not hold this",
* it holds no contradiction.

**Any two of them can be met, and not all three.** `Model.not_all_three` is the impossibility, and
`claim_and_consistent`, `denial_and_consistent` and `claim_and_denial` are the three pairs.

The impossibility is essentially the paradox of the Knower (Kaplan and Montague 1960, Montague
1963), with the principle "what is held is so" restricted to negations. The stages further below
are the usual frames of modal logic, and that they allow reference to itself exactly when nothing
descends without end is close to known results on Löb's rule and on Yablo's paradox.

A *model* is given by the sentences it holds. "Holds" is left undefined, and nothing is said
about proofs. The sentences are of any kind, as long as they can be joined by "if ... then"
and can say of a sentence that the model holds it.

To *deny* p is to hold "not p". The claim to be universal is read as: whatever the model denies is
not the case. For the model there is then no difference between "I deny p" and "not p".

The file uses no library. To check it: `lean UniversalClaim.lean` (written for Lean 4.36.0).
-/

namespace UniversalClaim

/-- A model that can speak about what it holds. -/
structure Model where
  /-- The sentences. -/
  Sentence : Type
  /-- "If p then q". -/
  imp : Sentence → Sentence → Sentence
  /-- A sentence that stands for a contradiction. -/
  absurd : Sentence
  /-- The sentence "the model holds p". -/
  held : Sentence → Sentence
  /-- What the model holds. -/
  Holds : Sentence → Prop
  /-- It draws conclusions. -/
  conclude : ∀ {p q}, Holds (imp p q) → Holds p → Holds q
  /-- Two rules for "if ... then". -/
  weaken : ∀ p q, Holds (imp p (imp q p))
  distribute : ∀ p q r, Holds (imp (imp p (imp q r)) (imp (imp p q) (imp p r)))
  /-- What it holds, it holds that it holds. -/
  aware : ∀ {p}, Holds p → Holds (held p)
  /-- It knows that it draws conclusions. -/
  knows_conclude : ∀ p q, Holds (imp (held (imp p q)) (imp (held p) (held q)))

namespace Model

variable (M : Model)

/-- "Not p" is "if p then a contradiction". -/
def no (p : M.Sentence) : M.Sentence := M.imp p M.absurd

/-- The claim to be universal: "if I deny p, then not p". It is made for each sentence p
separately, and not as one sentence about all of them. -/
def ClaimsUniversal : Prop := ∀ p, M.Holds (M.imp (M.held (M.no p)) (M.no p))

/-- There is a sentence that says "I do not hold this". -/
def HasSelfDenial : Prop :=
  ∃ s, M.Holds (M.imp s (M.no (M.held s))) ∧ M.Holds (M.imp (M.no (M.held s)) s)

/-- More than the denial: for every p there is a sentence that says "if the model holds me,
then p". -/
def CanReferToItself : Prop :=
  ∀ p, ∃ s, M.Holds (M.imp s (M.imp (M.held s) p)) ∧
            M.Holds (M.imp (M.imp (M.held s) p) s)

/-- The model knows that it is aware of what it holds. -/
def KnowsAware : Prop := ∀ p, M.Holds (M.imp (M.held p) (M.held (M.held p)))

/-- Löb's rule: if the model holds "if I hold p, then p", it holds p. -/
def Loeb : Prop := ∀ p, M.Holds (M.imp (M.held p) p) → M.Holds p

variable {M}

/-- The denial is the case where p is a contradiction. -/
theorem denial_of_self (h : M.CanReferToItself) : M.HasSelfDenial := h M.absurd

/-! ## Steps inside the model -/

theorem chain {p q r : M.Sentence} (h : M.Holds (M.imp p q)) (k : M.Holds (M.imp q r)) :
    M.Holds (M.imp p r) :=
  M.conclude (M.conclude (M.distribute p q r) (M.conclude (M.weaken _ p) k)) h

theorem apply_under {p q r : M.Sentence} (h : M.Holds (M.imp p (M.imp q r)))
    (k : M.Holds (M.imp p q)) : M.Holds (M.imp p r) :=
  M.conclude (M.conclude (M.distribute p q r) h) k

theorem self (p : M.Sentence) : M.Holds (M.imp p p) :=
  M.conclude (M.conclude (M.distribute p (M.imp p p) p) (M.weaken p _)) (M.weaken p p)

/-! ## Not all three -/

/-- **A model that claims to be universal and can say "I do not hold this" holds a
contradiction.** The claim is used once, for the sentence "I hold s". -/
theorem not_all_three (hu : M.ClaimsUniversal) (hs : M.HasSelfDenial) : M.Holds M.absurd := by
  obtain ⟨s, h1, h2⟩ := hs
  -- if s is held, then "s is not held" is held, so by the claim s is not held
  have a : M.Holds (M.imp (M.held s) (M.no (M.held s))) :=
    chain (M.conclude (M.knows_conclude _ _) (M.aware h1)) (hu (M.held s))
  -- so s is not held; but that is what s says, so s is held
  have b : M.Holds (M.no (M.held s)) := apply_under a (self _)
  exact M.conclude b (M.aware (M.conclude h2 b))

/-! ## A smaller claim is already too much

If the model also knows that it is aware, and can refer to itself for every p, the claim can be
cut down to a single instance that does not mention s: "I hold no contradiction". -/

/-- Reference to itself and awareness give Löb's rule. -/
theorem loeb_of_self_reference (h4 : M.KnowsAware) (hs : M.CanReferToItself) : M.Loeb := by
  intro p hp
  obtain ⟨s, h1, h2⟩ := hs p
  have a : M.Holds (M.imp (M.held s) (M.held (M.imp (M.held s) p))) :=
    M.conclude (M.knows_conclude _ _) (M.aware h1)
  have b : M.Holds (M.imp (M.held s) (M.imp (M.held (M.held s)) (M.held p))) :=
    chain a (M.knows_conclude _ _)
  have c : M.Holds (M.imp (M.held s) p) := chain (apply_under b (h4 s)) hp
  exact M.conclude c (M.aware (M.conclude h2 c))

/-- With Löb's rule, claiming only to be consistent is already too much. -/
theorem no_consistency_claim (hl : M.Loeb) (hc : M.Holds (M.no (M.held M.absurd))) :
    M.Holds M.absurd :=
  hl M.absurd hc

end Model

/-! ## Stages

A sentence is something that is true or false at each stage. At a stage the model holds what is
true at every stage that this one sees. -/

/-- The model over stages, where `sees m n` says that stage n sees stage m. -/
def stagesOn (S : Type) (sees : S → S → Prop) : Model where
  Sentence := S → Prop
  imp p q := fun n => p n → q n
  absurd := fun _ => False
  held p := fun n => ∀ m, sees m n → p m
  Holds p := ∀ n, p n
  conclude h k n := h n (k n)
  weaken _ _ _ hp _ := hp
  distribute _ _ _ _ h k hp := h hp (k hp)
  aware h _ m _ := h m
  knows_conclude _ _ _ h k m hm := h m hm (k m hm)

/-- If there is any stage, the model holds no contradiction. -/
theorem stagesOn_consistent {S : Type} (sees : S → S → Prop) (o : S) :
    ¬ (stagesOn S sees).Holds (stagesOn S sees).absurd := fun h => h o

/-- **The claim holds exactly when every stage sees itself.** ("Not not", because no use is made
of the principle that everything is true or false.) -/
theorem claim_iff_sees_itself {S : Type} (sees : S → S → Prop) :
    (stagesOn S sees).ClaimsUniversal ↔ ∀ n, ¬ ¬ sees n n := by
  constructor
  · intro h n hn
    exact h (fun k => k = n) n (fun m hm e => hn (by cases e; exact hm)) rfl
  · intro h p n hp hpn
    exact h n fun hn => hp n hn hpn

/-- If every stage sees itself, "I do not hold this" has no place. -/
theorem sees_itself_no_denial {S : Type} (sees : S → S → Prop) (h : ∀ n, sees n n) (o : S) :
    ¬ (stagesOn S sees).HasSelfDenial := fun hs =>
  stagesOn_consistent sees o
    (Model.not_all_three ((claim_iff_sees_itself sees).mpr fun n hn => hn (h n)) hs)

/-! ## Which stages can refer to themselves

What decides it is whether one can go on to earlier stages without end. A first stage is neither
the same nor enough. -/

/-- If nothing descends without end, the model can refer to itself for every p. -/
theorem self_of_no_descent {S : Type} {sees : S → S → Prop} (wf : WellFounded sees) :
    (stagesOn S sees).CanReferToItself := by
  intro p
  -- s is built stage by stage: its value at n uses only its values at stages that n sees
  let step : (n : S) → ((m : S) → sees m n → Prop) → Prop :=
    fun n before => (∀ m (h : sees m n), before m h) → p n
  let s : S → Prop := fun n => wf.fix step n
  have e : ∀ n, s n = ((∀ m, sees m n → s m) → p n) := fun n => wf.fix_eq step n
  exact ⟨s, fun n h => (e n).mp h, fun n h => (e n).mpr h⟩

/-- Let D be a set of stages from each of which one can go on to an earlier one in D. Then no
sentence says at each stage of D "I am not true at every earlier stage" and is true elsewhere.
This is Yablo's paradox. -/
theorem yablo {S : Type} {sees : S → S → Prop}
    (trans : ∀ a b c, sees a b → sees b c → sees a c) (D : S → Prop)
    (descends : ∀ a, D a → ∃ b, D b ∧ sees b a) (o : S) (ho : D o)
    (s : S → Prop) (h : ∀ n, s n ↔ ((∀ m, sees m n → s m) → ¬ D n)) : False := by
  have none_true : ∀ n, D n → ¬ s n := by
    intro n hn hsn
    apply (h n).mp hsn _ hn
    intro m hm
    apply Classical.byContradiction
    intro hsm
    have all : ∀ k, sees k m → s k :=
      Classical.byContradiction fun hc => hsm ((h m).mpr fun hk => absurd hk hc)
    have hDm : D m := Classical.byContradiction fun hc => hsm ((h m).mpr fun _ => hc)
    obtain ⟨k, hDk, hk⟩ := descends m hDm
    exact (h k).mp (all k hk) (fun j hj => all j (trans _ _ _ hj hk)) hDk
  obtain ⟨m, hDm, hm⟩ := descends o ho
  exact none_true o ho ((h o).mpr fun hc => absurd (hc m hm) (none_true m hDm))

/-- **For an order of stages, reference to itself is possible exactly when nothing descends
without end.** -/
theorem self_iff_no_descent {S : Type} {sees : S → S → Prop}
    (trans : ∀ a b c, sees a b → sees b c → sees a c) :
    (stagesOn S sees).CanReferToItself ↔ WellFounded sees := by
  refine ⟨fun hs => ⟨fun o => Classical.byContradiction fun ho => ?_⟩, self_of_no_descent⟩
  -- the stages from which one can descend without end
  obtain ⟨s, h1, h2⟩ := hs fun n => ¬ ¬ Acc sees n
  have h : ∀ n : S, s n ↔ ((∀ m, sees m n → s m) → ¬ ¬ Acc sees n) := fun n => ⟨h1 n, h2 n⟩
  refine yablo trans (fun n => ¬ Acc sees n) ?_ o ho s h
  intro a ha
  apply Classical.byContradiction
  intro hc
  exact ha ⟨a, fun b hb => Classical.byContradiction fun hb' => hc ⟨b, hb', hb⟩⟩

/-- Löb's rule holds in exactly the same cases. There it is induction along the stages. -/
theorem loeb_iff_no_descent {S : Type} {sees : S → S → Prop} :
    (stagesOn S sees).Loeb ↔ WellFounded sees :=
  ⟨fun hl => ⟨hl (Acc sees) fun n h => ⟨n, h⟩⟩, fun wf _ h n => wf.induction n h⟩

/-- If no stage is first, the model can claim that it holds no contradiction. If there is any
stage, it is right (`stagesOn_consistent`). -/
theorem noFirst_claims_consistent {S : Type} (sees : S → S → Prop)
    (noFirst : ∀ a, ∃ b, sees b a) :
    (stagesOn S sees).Holds
      ((stagesOn S sees).no ((stagesOn S sees).held (stagesOn S sees).absurd)) :=
  fun n h => let ⟨m, hm⟩ := noFirst n; h m hm

/-- One first stage, and after it stages that descend without end toward it. -/
def firstThenDescent : Option Nat → Option Nat → Prop
  | none, some _ => True
  | some a, some b => b < a
  | _, none => False

/-- A first stage is not enough for reference to itself for every p, but here it is enough for "I do
not hold this". The sentence is then "there is an earlier stage". -/
theorem first_stage_gives_only_denial :
    (stagesOn _ firstThenDescent).HasSelfDenial ∧
    ¬ (stagesOn _ firstThenDescent).CanReferToItself := by
  constructor
  · refine ⟨fun n => n ≠ none, ?_, ?_⟩
    · intro n hn hall
      cases n with
      | none => exact hn rfl
      | some b => exact hall none trivial rfl
    · intro n h e
      subst e
      exact h fun _ hm => by cases ‹Option Nat› <;> exact hm.elim
  · intro hs
    have trans : ∀ a b c, firstThenDescent a b → firstThenDescent b c →
        firstThenDescent a c := by
      intro a b c hab hbc
      cases a <;> cases b <;> cases c <;> simp_all [firstThenDescent]
      omega
    have wf := (self_iff_no_descent trans).mp hs
    -- there is no last step down among the stages after the first
    have none_acc : ∀ x, Acc firstThenDescent x → ∀ k, x ≠ some k := by
      intro x hx
      induction hx with
      | intro x _ ih =>
        intro k e
        subst e
        exact ih (some (k + 1)) (Nat.lt_succ_self k) (k + 1) rfl
    exact none_acc _ (wf.apply (some 0)) 0 rfl

/-! ## Any two -/

/-- Claim and consistency, without the denial: a single stage that sees itself. -/
theorem claim_and_consistent : ∃ M : Model, M.ClaimsUniversal ∧ ¬ M.Holds M.absurd :=
  ⟨stagesOn Unit (fun _ _ => True), fun _ n h => h n trivial, fun h => h ()⟩

/-- Denial and consistency, without the claim: the stages 0, 1, 2, ... The model can even refer to
itself for every p. -/
theorem denial_and_consistent : ∃ M : Model, M.CanReferToItself ∧ ¬ M.Holds M.absurd :=
  ⟨stagesOn Nat (· < ·), self_of_no_descent Nat.lt_wfRel.wf, stagesOn_consistent _ 0⟩

/-- Claim and denial, without consistency. The sentences are statements, the model holds the true
ones and says of each that it holds it, and the sentence that stands for a contradiction is a true
one. So every negation is held, and still not every sentence is. -/
theorem claim_and_denial : ∃ M : Model, M.ClaimsUniversal ∧ M.CanReferToItself ∧
    ¬ ∀ p, M.Holds p :=
  ⟨{ Sentence := Prop
     imp := fun p q => p → q
     absurd := True
     held := fun _ => True
     Holds := fun p => p
     conclude := fun h k => h k
     weaken := fun _ _ hp _ => hp
     distribute := fun _ _ _ h k hp => h hp (k hp)
     aware := fun _ => trivial
     knows_conclude := fun _ _ _ _ => trivial },
   fun _ _ _ => trivial, fun p => ⟨p, fun h _ => h, fun h => h trivial⟩, fun h => h False⟩

end UniversalClaim

open UniversalClaim
#print axioms Model.not_all_three
#print axioms Model.loeb_of_self_reference
#print axioms Model.no_consistency_claim
#print axioms claim_iff_sees_itself
#print axioms sees_itself_no_denial
#print axioms self_of_no_descent
#print axioms yablo
#print axioms self_iff_no_descent
#print axioms loeb_iff_no_descent
#print axioms noFirst_claims_consistent
#print axioms first_stage_gives_only_denial
#print axioms claim_and_consistent
#print axioms denial_and_consistent
#print axioms claim_and_denial
