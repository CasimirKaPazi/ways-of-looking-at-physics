# Hidden from Below

*Working note on one question of the [[outline]]: where colour enters. It contains a small theorem about two algebras inside the octonions, with its proof, and what the theorem says when the two are the quaternions and the complex numbers. The mathematics is exact. That it has to do with particles is a reading, taken over from existing work on the octonions. The later sections say what is known from elsewhere, what is open and what was checked.*

## The point

The real numbers ℝ lie in the complex numbers ℂ, these in the quaternions ℍ, and these in the octonions 𝕆. From each of the smaller algebras one can look at the octonions from below. Part of what can happen to the octonions is not noticed from there. The smaller the algebra, the more stays hidden from it.

Take a relation of the octonions to themselves, and look at one end of it from ℍ and at the other from ℂ. What the two ends see are three dimensions of space and one of time. Hidden from them is a large group of rotations, one part at each end. But ℂ lies inside ℍ, so the two ends have something in common, and there the rotations of both ends have to agree. Those that do agree form the symmetry group of the Standard Model. They act on the relations as the three forces act on the particles of one generation.

So colour enters at the other end of the relation. And nothing is added to break the large symmetry. It is cut down because two views of one thing have to fit together where they overlap.

## What an algebra does not notice

The octonions can be multiplied from the left by imaginary units, the octonions of length one that are perpendicular to 1. These multiplications are rotations of the eight dimensions. The group they generate is called Spin(7).

Let A be one of ℝ, ℂ, ℍ inside 𝕆. An element of Spin(7) is not noticed by A if it makes no difference whether it comes before or after a multiplication from the left by an element of A. Such an element is called here a *hidden rotation* of A.

Multiplying by a single unit perpendicular to A is noticed, because it anticommutes with the imaginary units of A. Multiplying by two of them in turn, x ↦ u(vx), is not, because the two signs cancel. These products generate all hidden rotations, and the group depends only on the number of directions outside A.

| Seen from | Directions outside | Hidden rotations |
|---|---|---|
| ℝ | 7 | Spin(7) |
| ℂ | 6 | Spin(6), the same as SU(4) |
| ℍ | 4 | Spin(4), the same as SU(2) × SU(2) |

For ℍ the two factors act on different halves of the octonions. One turns ℍ itself, by multiplication from the right. The other turns the four directions outside.

## A relation has two ends

A linear map ψ from 𝕆 to 𝕆 is a relation of the octonions to themselves. It has 64 real components. One can act on it where it arrives and where it starts, so it has two ends, and each end can be looked at from an algebra of its own. Let the first end, where ψ arrives, be seen from ℍ, and the second end, where it starts, from ℂ.

**What is seen.** The first end sees the units i, j and k, and the second end sees i. Multiply by two of these in turn. If both act at the first end, the product squares to −1, which is the mark of a rotation. If one acts at each end, it squares to +1, which is the mark of a boost. Together these products are the rotations and boosts of a spacetime with three dimensions of space and one of time. In general there is one dimension of space for each imaginary unit seen at the first end and one of time for each seen at the second.

The first end has two halves, ℍ and the four directions outside it. They have opposite handedness. The half outside is called left-handed here, which is a convention.

**What is hidden.** Hidden at the first end is SU(2) × SU(2), one factor for each half. Hidden at the second is SU(4). Together this is the group that Pati and Salam proposed in 1974, in which lepton number is a fourth colour and both handednesses feel a weak force. It is larger than what is observed.

What is seen and what is hidden commute.

## What the two ends share

So far the hidden rotations of one end know nothing of the other end. But ℂ lies inside ℍ, so its numbers are known at both ends. There is a relation that says this. It is the projection P of the octonions onto ℂ, which keeps the part of an octonion that lies in ℂ and drops the rest. Multiplying P by a number has the same effect at both ends exactly when the number lies in ℂ.

A hidden rotation a₁ at the first end and a hidden rotation a₂ at the second turn a relation ψ into a₁ψa₂⁻¹. They leave P in place when a₁P = Pa₂. In words: both rotations keep the shared numbers among themselves, and both move them in the same way.

**Theorem.** Let A₁ and A₂ be subalgebras of 𝕆, each a copy of ℝ, ℂ or ℍ. Let A be what they have in common, and P the projection of 𝕆 onto A. The pairs of hidden rotations with a₁P = Pa₂ form a group.

- To each pair belongs a number λ of length one in A, such that both rotations move the shared numbers by x ↦ xλ. Every such λ occurs.
- The pairs with λ = 1 are the pairs of automorphisms of 𝕆 of which the first leaves every element of A₁ in place and the second every element of A₂.

What remains of the hidden rotations therefore has three parts: what respects the first algebra, what respects the second, and the freedom to turn the shared numbers as long as both ends turn them together.

*Proof.* (1) For x in A₁ a hidden rotation satisfies a₁(x) = a₁(x·1) = x·a₁(1), because it commutes with multiplication by x. The same holds for a₂ on A₂. So on its own algebra a hidden rotation is fixed by where it sends the number 1.

(2) Apply a₁P = Pa₂ to the number 1. This gives a₁(1) = P(a₂(1)). Rotations keep lengths, so a₁(1) and a₂(1) both have length one, and a projection that does not shorten a vector leaves it where it is. So a₁(1) and a₂(1) are the same number λ, and it lies in A. By (1) both rotations move the elements of A by x ↦ xλ.

(3) Conversely, let a₁(1) = a₂(1) = λ with λ in A. By (1) both act on A as x ↦ xλ, which keeps A in itself. Then a₂ also keeps in itself what is perpendicular to A. So a₁P and Pa₂ are the same map: project onto A, then multiply by λ.

(4) The elements of Spin(7) that leave the number 1 in place are exactly the automorphisms of 𝕆. This is a known theorem. If λ = 1, then a₁ and a₂ are of this kind, and by (1) they leave every element of A₁ and of A₂ in place. Conversely, an automorphism g that leaves every x in A₁ in place satisfies g(xy) = g(x)g(y) = x·g(y), so it is hidden from A₁.

(5) Every λ of length one in A occurs at both ends. In a copy of ℍ, multiply ℍ by λ from the right and leave the other half alone. In a copy of ℂ, multiply ℂ by λ and the six other directions by a phase whose third power is 1/λ. For ℝ, multiply everything by λ, which is 1 or −1. ∎

*Reading.* This is gluing, as it is understood in [[forgetting-and-gluing]], for symmetries in place of observations. Two views overlap in A, and what is left is what fits together there. That P stays in place and that the two ends agree are one statement.

## The quaternions and the complex numbers

For A₁ = ℍ and A₂ = ℂ the shared numbers are ℂ, and the three parts are known groups.

| | First end, seen from ℍ | Second end, seen from ℂ |
|---|---|---|
| Seen | i, j, k: space | i: time |
| Hidden | 4 directions, SU(2) × SU(2) | 6 directions, SU(4) |
| Respects the algebra | SU(2), the weak force | SU(3), colour |
| Turned by both together | the phases λ of ℂ, U(1) | the same λ |

Written out, with the octonions as pairs x + yℓ of quaternions, the first end moves by x + yℓ ↦ xλ + (qy)ℓ, where q is a quaternion of length one. The second end moves by λ on ℂ and by a unitary 3 × 3 matrix m on the six other directions, with λ·det m = 1. Written as a product of SU(3), SU(2) and U(1), the group contains six elements that do nothing to any relation. Without them it is exactly the group that acts on the known particles (Baez and Huerta 2010).

Compared with everything that was hidden, two things have been cut down. The SU(2) that turns ℍ would carry ℂ to other places inside ℍ, so only a phase is left of it. The SU(4) would mix ℂ with the six directions outside, so colour and a phase are left of it. The two phases are then tied to each other, because both ends have to move ℂ in the same way. The SU(2) that turns the directions outside ℍ never touches ℂ and stays whole.

The condition λ·det m = 1 holds because hidden rotations have no overall phase. What ℂ gains, the six other directions give back, a third for each colour. This is where the thirds in the charges of the quarks come from.

The charge of a relation is the difference between the phases at its two ends. The first end has the phases +1 and −1 in ℍ and 0 outside. The second has +1 in ℂ and −1/3 outside. This gives the hypercharge Y, in the normalisation in which electric charge is weak isospin plus Y/2.

| First end | Second end in ℂ: leptons | Second end outside ℂ: quarks, three colours |
|---|---|---|
| in ℍ: no weak force | ν 0, e −2 | u 4/3, d −2/3 |
| outside ℍ: weak doublets | (ν, e) −1 | (u, d) 1/3 |

These are the values for one generation with a right-handed neutrino. Counting colours and the two components of spin, they take up 32 complex or 64 real dimensions, which is all of ψ.

In this picture there is a reason why the weak force acts on one handedness only. What respects ℍ can only move what lies outside ℍ, and inside and outside are the two handednesses.

The weak force and the strong force are one construction at two places in the chain: the automorphisms that respect ℍ and the automorphisms that respect ℂ. As automorphisms of 𝕆 the first are contained in the second. They are two forces because they act at different ends.

Hypercharge is of another kind. It is the freedom to turn the common reference. Neither end notices it as long as the other turns along.

P is itself one of the relations and has a place in the table. It is a state of the neutrino at the upper left, the one entry that none of the three forces touches. So the relation that says what the two ends have in common is a right-handed neutrino. A rotation or a boost turns it into another state of the same particle. The group stays the same, because what is seen and what is hidden commute, so no direction in space is preferred.

## What other pairs see

The chain offers other pairs, and none of them is excluded. They differ in what they see and in what remains hidden. G₂ is the group of all automorphisms of 𝕆.

| First and second end | Space + time | Respects the first, the second | Turned together |
|---|---|---|---|
| ℝ and ℝ | 0 + 0 | G₂, G₂ | ±1 |
| ℂ and ℝ | 1 + 0 | SU(3), G₂ | ±1 |
| ℂ and ℂ | 1 + 1 | SU(3), SU(3) | phases |
| ℍ and ℝ | 3 + 0 | SU(2), G₂ | ±1 |
| ℍ and ℂ | 3 + 1 | SU(2), SU(3) | phases |
| ℍ and ℍ | 3 + 3 | SU(2), SU(2) | quaternions of length one |
| ℍ and a ℂ not inside ℍ | 3 + 1 | SU(2), SU(3) | ±1 |

Among the nested pairs, ℍ with ℂ is the one with a single time and more than one dimension of space.

The last row shows what the nesting does. If ℂ is turned out of ℍ, space and time stay as they are, and so do the weak force and colour. But the two ends then share only ℝ, and λ can only be 1 or −1. There is no hypercharge, and nothing that could become electric charge. In this picture there is electromagnetism because the complex numbers lie inside the quaternions.

This can be followed by degree. Let ℂ be turned out of ℍ by an angle θ, and in place of P take the relation that projects first onto ℂ and then onto ℍ. If both ends turn by the same small phase, this relation changes by that phase times 1 − cos θ. For small angles the ends still nearly agree, because the mismatch grows only with the square of the angle.

## Products between the ends

There are further products that commute with all rotations and boosts of spacetime. They are made of one outside unit from each end. A single end notices them by a change of sign, but in everything that is seen of spacetime the two signs cancel. They square to +1 like boosts and do not keep lengths, and the theorem does not include them. With them the hidden group grows from Spin(4) × Spin(6) to Spin(4,6). The part of it that leaves P in place is SU(2,3), a relative of the SU(5) of Georgi and Glashow, and the group of the Standard Model is the part of SU(2,3) that keeps lengths.

*Reading.* The outline says that inside, the symmetries act without the separation of space and time. Here this takes a definite form. The hidden directions have rotations and boosts of their own, and the observed forces are rotations only.

## Mass

A single unit outside ℍ is noticed. Acting at the first end it exchanges the two halves, so it turns one handedness into the other. There are four such units. Under the group found above they form one weak doublet with hypercharge 1 or −1 and no colour. These are the properties of the Higgs field.

For a free particle without mass, the Dirac equation says in this notation that momentum at the first end balances energy at the second: pψ = Eψi, with p an imaginary quaternion. Applying each side twice gives E² = |p|². Now add to p a direction φ outside ℍ. The same step gives E² = |p|² + |φ|². The motion in all seven directions together is at the speed of light, and mass is the part of it that ℍ does not contain. The equation is assumed here and does not follow from the theorem.

A direction outside ℍ is also what is needed to double ℍ to 𝕆. If one such direction is marked, nine of the twelve dimensions of the group leave it in place. They are SU(3) and one U(1), under which the leptons have the charges 0 and −1 and the quarks 2/3 and −1/3. This is electric charge.

φ acts on all relations alike. In this form it gives the same mass to every particle of the generation, which is not what is observed.

## Three generations

The 64 dimensions hold one generation. Three ways to find the others were followed, and none of them succeeds.

- Triality turns the 64 relations into two further sets of 64. Two of the three sets together hold one generation and its mirror image, in which the handedness is reversed. The third has other charges and whole-numbered spin.
- The sedenions, the next doubling after the octonions, contain three copies of 𝕆 at angles of 60 degrees to each other, and every automorphism of 𝕆 maps each of them to itself. The three copies share only ℝ, so each has its own i.
- Three copies of ℍ can be chosen that contain the same ℂ and are otherwise perpendicular. They divide the same 64 dimensions in three ways and bring no new ones.

In the first two cases the obstacle has the same form. The weak force and colour carry over without difficulty, because they consist of automorphisms of 𝕆, and these act alike on every copy. Spin and hypercharge do not carry over. They move the number 1, and a rotation that moves the number 1 does not act alike on the copies.

For triality there is a further reason. When a direction w acts on a relation and gives wψ, three things meet: the direction, what it acts on, and what comes out. These are the three representations of eight dimensions that triality exchanges. Momentum and the Higgs field are such directions. The [[outline]] calls the three views the roles in a single interaction, and here they are exactly that.

*Reading.* With the three roles taken, triality has nothing left over for the generations. In this setting their question is how three views can share the place they look from, and not only what they look at.

## Three ends, and three roles

**Three ends.** Where three relations meet, the same condition can be asked of three ends. If the three share ℂ, their phases only have to cancel together. This is the conservation of charge where three particles meet. If they share ℍ, only signs are left, because a quaternion can be handed on from one end to another but not divided among three. So the condition brings nothing new for three ends. What it takes for three relations to fit together at all is the subject of [[how-much-can-be-glued]].

**Three roles.** When w acts on ψ and gives wψ, an element of A can stand in each of the three places. So far it stood in the first, as a direction, and a hidden rotation leaves the directions in A alone. Now let it also leave alone the elements of A in the other two places. Then the number 1 does not move, so λ = 1, and by the theorem what is still hidden is what respects A₁ and A₂. For ℍ and ℂ this is the weak force and colour, and nothing has to be asked about what the two ends share. Hypercharge is hidden only as long as each end is seen in the first role alone.

All of this fits into one algebra. The rotations of both ends and the three sets of 64 relations together form the Lie algebra E₈ (Barton and Sudbery 2003). In it, what ℍ and ℂ see in all three roles is su(4,2), which has 35 dimensions. Fifteen of them are the symmetries of light cones in three dimensions of space and one of time, and four more commute with these fifteen. Hypercharge is one of the four. What commutes with everything that is seen is the weak force and colour, and what commutes with these two is everything that is seen. So seen and hidden determine each other, and the same holds for all other pairs of algebras *(computed)*. Several of these pairs are listed in Manogue, Dray and Wilson (2022), and SU(4,2) beside colour is also found in Wilson (2024).

## Relation to other work

Most of the pieces are known. Colour as the automorphisms that respect ℂ goes back to Günaydin and Gürsey (1973). The weak force as the automorphisms that respect ℍ is found in Manogue, Dray and Wilson (2022), as part of a larger construction in E₈. Krasnov (2022) describes one generation with its spin as a product of two copies of the octonions, one of them split, with the Lorentz group beside the group of Pati and Salam. The rule that two algebras give a spacetime with one dimension for each imaginary unit is also there. Todorov (2023) proves that the group of the Standard Model is the part of the Pati-Salam group that leaves the right-handed neutrino in place. For ℍ and ℂ the theorem above is this statement, with the neutrino as the projection onto what the two ends share.

Chamseddine and Connes (2008) arrive at the algebra ℂ ⊕ ℍ ⊕ M₃(ℂ) of their model from a condition of the same form as a₁P = Pa₂, and a map from ℂ into ℍ is an ingredient. If one asks for all maps that an algebra does not notice, and not only for rotations, and imposes the condition on their transposes as well, the compatible pairs for ℍ and ℂ form this algebra.

Furey (2023) distinguishes two ways of breaking a symmetry: leaving one state in place, and requiring that two roles of the same space agree. In a₁P = Pa₂ the two coincide.

Furey (2026) starts from the same chain. There the four algebras stand side by side in the sum 𝕆 ⊕ ℍ ⊕ ℂ ⊕ ℝ, each acting on itself, and two conditions lead to the group: a unit of 𝕆 is left in place, and three traces are set equal. The two constructions are close. Here the second end is 𝕆, and the first end comes apart along the chain into pieces of the size of ℍ, ℂ, ℝ and one more ℝ. In this sense the sum of the four algebras need not be assumed. It is what two ends look like from below. The traces come out equal by themselves, because hidden rotations have no overall phase.

They differ in one place. The two ends consist of eight complex lines. On seven of them the charges are the same in both constructions, up to conventions and a common phase. The eighth is the line of ℂ at the second end. It is at rest in Furey's construction, and here it turns together with the first end. As a consequence quarks and leptons stand on opposite sides in her scheme and on the same side here, where the first end gives the handedness of both. Her scheme goes further in another direction. It also counts maps from one end to itself as particles, and in this way it reaches three generations except for the top quark. Here such maps have no place in spacetime, because a boost needs both ends.

In the papers that were read there was no statement for two arbitrary algebras, no reading of hypercharge as the phase of what two views share, and nothing on its loss when the algebras are not nested. This does not show that these are new.

## What is open

- Why a relation of the octonions to themselves, and why ℍ at one end and ℂ at the other. The table of pairs shows what other choices see. It does not say why this one. A guess is in [[how-much-can-be-glued]].
- The six directions outside ℂ at the second end. They are to the second end what the four directions of the Higgs field are to the first, but they carry colour. If one of them were marked, colour would be broken. Why only the first end has a marked direction is not explained.
- Masses, the strengths of the forces, and any dynamics. If the forces are taken to be equally strong, the squared sine of the weak mixing angle is 3/8 when all relations are counted, the value known from unified theories, and 1/4 when only the leptons are counted. The measured value is about 0.23.
- The three generations.
- An algebra as a place to look from is a model of a perspective. It knows one way of not noticing, which is to commute with multiplication from the left. How much of what the [[outline]] means by a perspective survives in this model is not clear.

## What is checked

The theorem is proved above. What rests on computation is recomputed by the script `scripts/hidden_from_below.py`, with whole numbers and fractions, so that nothing depends on rounding. It needs only Python and runs in a few seconds. It covers the size of the hidden rotations; the rotations and boosts in 3 + 1 dimensions and the handedness of the two halves; the theorem for infinitesimal rotations, for every row of the table of pairs and for two copies of ℍ that share a ℂ; the parts of the group for ℍ and ℂ; the hypercharges and electric charges; the turning of ℂ out of ℍ; the products between the ends; the size of the algebra ℂ ⊕ ℍ ⊕ M₃(ℂ); the Higgs doublet; the two values of the mixing angle; and the statements about triality and the sedenions, except for one.

Three statements are not in the script. That exactly six elements do nothing, and that two of the three sets related by triality are a generation and its mirror image, were worked out by hand and confirmed numerically. The statements about E₈ were only computed numerically.

Twelve errors were put into copies of the script on purpose, one at a time, and the checks noticed each of them.

## References

*How far each was read is noted. "Not read" means cited for a well-known result.*

- Baez, J. and Huerta, J. (2010). The algebra of grand unified theories. *Bulletin of the American Mathematical Society* 47, 483-552. [doi:10.1090/S0273-0979-10-01294-2](https://doi.org/10.1090/S0273-0979-10-01294-2). Not read. For the six elements that do nothing.
- Barton, C. H. and Sudbery, A. (2003). Magic squares and matrix models of Lie algebras. *Advances in Mathematics* 180, 596-647. [doi:10.1016/S0001-8708(03)00015-X](https://doi.org/10.1016/S0001-8708%2803%2900015-X). Not read.
- Chamseddine, A. H. and Connes, A. (2008). Why the Standard Model. *Journal of Geometry and Physics* 58, 38-47. [doi:10.1016/j.geomphys.2007.09.011](https://doi.org/10.1016/j.geomphys.2007.09.011). Not read in full, only the sections on the algebra.
- Furey, N. (2023). An algebraic roadmap of particle theories, part III: Intersections. [arXiv:2312.14207](https://arxiv.org/abs/2312.14207). Read.
- Furey, N. (2026). Standard model symmetries and the nested embeddings of ℝ ⊂ ℂ ⊂ ℍ ⊂ 𝕆. *Physics Letters B* 882, 141078. [doi:10.1016/j.physletb.2026.141078](https://doi.org/10.1016/j.physletb.2026.141078). Read, as [arXiv:2607.18450](https://arxiv.org/abs/2607.18450).
- Georgi, H. and Glashow, S. L. (1974). Unity of all elementary-particle forces. *Physical Review Letters* 32, 438-441. [doi:10.1103/PhysRevLett.32.438](https://doi.org/10.1103/PhysRevLett.32.438). Not read.
- Günaydin, M. and Gürsey, F. (1973). Quark structure and octonions. *Journal of Mathematical Physics* 14, 1651-1667. [doi:10.1063/1.1666240](https://doi.org/10.1063/1.1666240). Not read.
- Krasnov, K. (2022). Spin(11,3), particles, and octonions. *Journal of Mathematical Physics* 63, 031701. [doi:10.1063/5.0070058](https://doi.org/10.1063/5.0070058). Not read in full.
- Manogue, C. A., Dray, T. and Wilson, R. A. (2022). Octions: An E₈ description of the Standard Model. *Journal of Mathematical Physics* 63, 081703. [doi:10.1063/5.0095484](https://doi.org/10.1063/5.0095484). Not read in full.
- Pati, J. C. and Salam, A. (1974). Lepton number as the fourth "color". *Physical Review D* 10, 275-289. [doi:10.1103/PhysRevD.10.275](https://doi.org/10.1103/PhysRevD.10.275). Not read.
- Todorov, I. (2023). Octonion internal space algebra for the Standard Model. *Universe* 9, 222. [doi:10.3390/universe9050222](https://doi.org/10.3390/universe9050222). Not read in full.
- Wilson, R. A. (2024). Uniqueness of an E₈ model of elementary particles. [arXiv:2407.18279](https://arxiv.org/abs/2407.18279). Not read in full.
