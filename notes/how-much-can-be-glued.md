# How Much Can Be Glued

*Working note on a gap named in the [[outline]]: one definition of how much can be glued, under which all four thresholds of the ladder come out. It proposes a definition and shows that they do. The proofs are short, and their steps are checked in the Lean proof assistant. That there are exactly these four cases is a theorem of Hurwitz from 1898. The section on other work says what else is known. Readings are marked.*

## The point

Take three perspectives that are related in pairs. A relation can hold several values that can be told apart, and every mixture of them. Ask for one thing only: whichever two of the three relations are given, there is one in the third place with which all three fit together. Then nothing is lost when relations are put together.

It follows that a relation can hold one value, or two, four or eight, and no other number. Every step has its price.

- With more than one value, some triangles contradict themselves, however the values are named.
- With more than two, it matters in which order relations are put together.
- With more than four, it matters how they are grouped. What fits together as seen from one perspective can contradict itself as seen from another.
- More than eight is not possible.

These are the four losses on the ladder from the real numbers to the octonions. Here they follow from one condition, and each is forced in the same way, by a loop with an odd number of reversals. This is the shape of the Liar.

The third step says something about space. What fits together from every place at once holds at most four values.

## Three relations that close

Let A, B and C be three perspectives, and think of their relations as the sides of a triangle. What a relation on one side can be is a direction in a space of n dimensions. Directions at right angles can be told apart completely. So a relation holds n *values*, one for each of n directions at right angles to each other. Every direction has an opposite, and all other directions are mixtures of the values and their opposites. A relation varies continuously, and two relations on the same side differ by degree.

How well three relations x, y and z on the three sides fit together is a number t(x, y, z) between 1 and −1. At 1 the triangle *closes*: the three relations are what one view of all three perspectives would show. At −1 it *contradicts* itself completely. If a relation is replaced by its opposite, the number changes its sign. If it is a mixture, the number is the same mixture of the numbers for its parts.

> **Nothing is lost** if for any relations on two of the sides there is one on the third with which the triangle closes.

For given x and y there is then exactly one such relation. Call it xy. The number t(x, y, z) is the inner product of xy and z. Mixtures go to mixtures, and two relations of length one give a relation of length one. So the definition asks for a product that keeps lengths. The products of the real numbers, the complex numbers, the quaternions and the octonions are of this kind, with one, two, four and eight values.

## Contradiction keeps mixtures from vanishing

**The law of the square.** Let x and x′ be two relations on one side that can be told apart, and let y and y′ on another side be such that xy = x′y′. Then x′y and xy′ are opposite to each other.

*Proof.* Lengths are kept for all mixtures, so putting the same relation in front of two others, or behind them, does not change the angle between them. The angle between y and y′ is therefore that between xy and xy′. Since xy = x′y′, it is also that between x′ and x, a right angle. Now take the mixtures x + x′ and y − y′. Both have the length √2, so together they give the length 2. Of the four terms xy, −xy′, x′y and −x′y′ the first and the last cancel, and x′y − xy′ is left. Two relations of length one differ by 2 only if they are opposite. ∎

Two values on one side meet two on another in four ways, so the law is about four triangles. It says that an odd number of them contradicts. This is no defect of the description. If the number were even, the four terms could be made to cancel in pairs, and two mixtures would together give nothing.

For any four relations the law reads ⟨xy, x′y′⟩ + ⟨xy′, x′y⟩ = 2⟨x, x′⟩⟨y, y′⟩, where ⟨ , ⟩ is the inner product.

## Four limits

**Theorem.** Let nothing be lost, and let the relations hold n values.

1. If the values on the three sides can be named so that no triangle of named values contradicts, then n = 1.
2. If the relations on two sides are of one kind and their order does not matter, xy = yx, then n is at most 2.
3. If the relations on all sides are of one kind and their grouping does not matter, (xy)z = x(yz), then n is at most 4.
4. In any case n is at most 8.

No other numbers than 1, 2, 4 and 8 are possible.

*Proof of 1.* Take two named values u and u′ on one side and two, v and v′, on another. Measured by the named values of the third side, the four relations uv, uv′, u′v and u′v′ have no negative parts, so no inner product among them is negative. By the law, ⟨uv, u′v′⟩ and ⟨uv′, u′v⟩ add up to zero, so both are zero. Combinations that share a value, such as uv and uv′, can be told apart in any case, because angles are kept. Hence all combinations of a value on the one side with a value on the other can be told apart. There are n·n of them, and the third side holds n values. So n·n is at most n.

In other words, without contradiction the third relation would need room for every combination. Contradiction is what lets n·n combinations share n values. In a multiplication table with two values, a choice of names can free at most 3 of the 4 entries from contradiction, with four values 12 of 16, and with eight 42 of 64 *(computed)*.

*Proof of 2.* Let x and x′ be told apart. Since xx′ = x′x, the law of the square says that xx and x′x′ are opposite. So any two values that can be told apart have opposite squares. Three things cannot be opposite to each other in pairs, so there are not three values.

For the rest a reference is needed. Choose a relation on each of two sides, call both of them 1, and name all relations so that closing with 1 changes nothing: 1x = x1 = x. This is a choice of names and changes nothing about which triangles close. If the grouping does not matter, there is such a relation already and nothing has to be renamed. A relation of length one that can be told apart from 1 is called a *unit*. The law of the square gives two rules.

- A unit applied twice gives the opposite: aa = −1, and a(ax) = −x for every x.
- Exchanging two units that can be told apart changes the sign: ab = −ba, and a(bx) = −b(ax). This is the first rule for the mixture of a and b, which is again a unit.

Because angles are kept, ab is then a further unit, told apart from a and from b. Three units a, b and c are *independent* if they are told apart from each other and c is told apart from ab. A fourth, d, has to be told apart from everything that is made of a, b and c.

*Proof of 3.* If n is larger than 4, there are three independent units, because 1, a, b and ab take up only four directions. Take c past ab. In one go this changes the sign once: c(ab) = −(ab)c. If the grouping does not matter, c can also be taken past a and then past b, and this changes the sign twice: c(ab) = (ca)b = −(ac)b = −a(cb) = a(bc) = (ab)c. Both cannot be.

*Proof of 4.* If the grouping matters, the same exchanges say that regrouping three independent units changes the sign: (ab)c = −c(ab) = a(cb) = −a(bc). If n is larger than 8, there is a fourth independent unit d, because what is made of a, b and c takes up only eight directions. From one grouping of the four to another there are two ways.

> ((ab)c)d → (ab)(cd) → a(b(cd))
>
> ((ab)c)d → (a(bc))d → a((bc)d) → a(b(cd))

Every arrow regroups three independent units, the first one for instance ab, c and d. So the sign changes twice along the first way and three times along the second. Both cannot be.

*The numbers.* One unit makes two values, 1 and a. A second one makes four, 1, a, b and ab, and a third makes eight. As long as a direction is left over, there is a further independent unit. ∎

A relation that loses nothing can therefore hold up to three yes/no distinctions.

| Distinctions | Values | Given up | What forces it |
|---|---|---|---|
| 0 | 1 | nothing | |
| 1 | 2 | freedom from contradiction | four triangles, of which an odd number contradicts |
| 2 | 4 | free order | three squares that would be opposite in pairs |
| 3 | 8 | free grouping | one exchange on the one way, two on the other |
| 4 | 16 | not possible | two regroupings on the one way, three on the other |

*Reading.* What is given up at each step is where the contradiction goes. It is first in the sign of a triangle, then in the order, then in the grouping. With four distinctions nothing is left that could take it up. [[one-after-another]] has a formula for this, in which each difference is the one before it, taken on what lies outside.

## Gluing from one place

With more than three perspectives the last two limits can be seen directly.

Let one perspective be related to three others by x, y and z, and let all triangles that it takes part in close. This fixes how the three are related to each other: the first to the second by x and then y backwards, and so on. Backwards means seen from the other end, and for a unit this is the opposite. Does the triangle of these three close as well?

The direct way from the first to the third and the way through the second are the same product in two groupings. So if the grouping does not matter, the triangle closes, and what is glued from one place is glued from every place. In general it closes to the degree

> 1 − ½ |(xy)z − x(yz)|².

For three independent units this is −1, a complete contradiction. The same comes out if one starts from any other of the four. So with eight values there can be **four perspectives, each of which fits together with the three others and finds that these three contradict each other**. Whatever the signs of the six relations are, the number of contradicting triangles is odd. Which triangle contradicts depends on the place from which the four are glued. The eight values are just what four perspectives have between them ([[four-perspectives]]).

In the voting project, four claims on the faces of a tetrahedron of which any three can be met and never all four are called the Liar of the sphere ([More than Loops](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops/more-than-loops.md), Section 2). With up to four values such claims cannot be met. Relations with eight values meet them.

**What closes for everyone.** Let any number of perspectives be related by at most eight values, and let all triangles close. Then the relations, as seen from any one perspective, lie in one copy of the quaternions. *Proof.* All triangles close, so for any three of the relations the grouping does not matter. Let x and y be two of them for which the order matters. The mixtures of 1, x, y and xy form a copy of the quaternions. For a relation z at right angles to this copy, (xy)z and x(yz) differ as xy and yx do. So everything that can be grouped freely with x and y lies in the copy. If there are no such x and y, all relations lie in a copy of the complex numbers, and this is contained in one of the quaternions. ∎ So at most four of the eight dimensions can be glued from every place at once.

**Five perspectives.** The fourth limit is now a matter of counting. Four independent units would give five perspectives, any four of which are related in the way just described. There are five sets of four, and in each the number of contradicting triangles would be odd. But every triangle lies in two of the five sets, so the five numbers add up to an even number. Five odd numbers do not.

## What each perspective can choose

Which relation is called 1 is a choice, and each perspective can make it for itself as long as the others do not notice. Let B stand between A and C, related to them by x and y. If B turns its reference by a relation u of length one, x becomes xu, and y becomes ūy, where ū is u backwards. A and C notice nothing if this still gives the same, (xu)(ūy) = xy for all x and y.

If the grouping does not matter, this holds for every u. So with one, two or four values every perspective has a reference of its own and can turn it without the others. With one value it is what counts as yes, with two it is where an angle begins, and with four it is a frame of three directions.

With eight values it holds only for u = 1 and u = −1. *Proof.* Put y = uy′. The condition is then (xu)y′ = x(uy′) for all x and y′. For every unit a there are units b and c such that b, a and c are independent. Take x = b and y′ = c, and compare both sides with (ba)c. The left side gives the part of u in the direction of a, because angles are kept. The right side gives the opposite of it, because (ba)c = −b(ac). So this part is zero, for every unit a. ∎

A relation with eight values therefore has no ends that could be turned one by one. What has two ends again is a chain of several such relations. This is where [[hidden-from-below]] begins.

In physics the freedom to turn one's own reference is called a gauge symmetry. With two values it is that of electromagnetism, with four values that of the weak force, and in loop quantum gravity also that of directions in space ([[from-votes-to-relations]]). With eight values there is no such symmetry in the usual sense. A proposal that changes what is meant by it is due to Ootsuka, Tanaka and Loginov (2005).

## What separate observers can hold

One can also ask who could find such relations. Let three observers share a system. Each is asked about one relation on a side of its own and answers with + or −, and the product of the three answers should on average be t(x, y, z). That the observers are separate means that it makes no difference in which order they are asked.

With one value they can agree on their answers beforehand. With two values they cannot. In the four triangles of a square every answer is used twice, so the four products together give +, and the law of the square asks for −. Quantum theory can do it. This is the paradox of Greenberger, Horne and Zeilinger (1989, see also Mermin 1990), and their state gives t for all mixtures, as the cosine of a sum of three angles.

With four values quantum theory cannot do it either. Let a and b be two units that can be told apart, and take these six triangles.

| | First | Second | Third | |
|---|---|---|---|---|
| 1 | a | b | ab | closes |
| 2 | b | a | ab | contradicts |
| 3 | b | 1 | b | closes |
| 4 | a | 1 | a | closes |
| 5 | 1 | a | a | closes |
| 6 | 1 | b | b | closes |

In quantum theory a question with two answers is an operation on the shared state that changes nothing if it is applied twice in a row, and the operations of different observers can be exchanged. A triangle that comes out right with certainty leaves the state as it is if it closes, and turns it into its opposite if it contradicts. Suppose that all six come out right with certainty, and apply them one after the other. The first observer applies a, b, b, a, 1, 1. The two b in the middle cancel, then the two a, then the two 1. The same happens for the second with b, a, 1, 1, a, b, and for the third with ab, ab, b, a, a, b. So all six together change nothing. But one of them contradicts, and they should have turned the state into its opposite.

The six triangles are the rows and columns of a square of nine questions. It is the magic square of Mermin (1990) and Peres (1990), which a single quantum system can hold. The nine questions then do not belong to three separate observers.

*Reading.* What separate observers can hold ends with the complex numbers, because there is no order between them. What goes beyond that does not lie in what is found side by side. It lies in how one relation follows on another.

## The same tables in voting

A table in which nothing contradicts describes voters. Take k yes/no questions and 2ᵏ voters, one for each way to answer all of them. The questions, their products, and the question to which all say yes are 2ᵏ directions at right angles, and they combine without any sign. (The product of two questions asks whether both get the same answer.) Mixtures lose something then: what only those hold who say yes and what only those hold who say no give nothing together. By the first limit this cannot be avoided with more than one voter. In the tables of ℂ, ℍ and 𝕆 signs have taken the place of the voters.

For single values a table of signs says which triangles close. Among the units it can be read as a majority relation: a beats b if ab is one of the named units, and b beats a if ab is the opposite of one. Because ab = −ba, always exactly one of the two holds.

With four values the three units form a majority cycle. With eight values the seven units form the tournament of seven, in which every two alternatives have a common superior ([How Cycles Compose](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops/how-cycles-compose.md), Section 3). This does not depend on the names.

The other way round, the seven units lie on seven lines of three, and every line can be made a cycle in two directions. In 16 of the 128 cases nothing is lost, and these are the 16 in which every two units have a common superior. The 14 cycles of the tournament of seven fall into two classes that contain every pair once, and each class gives a table of the octonions. *(Computed.)*

So the smallest majority cycle is the multiplication table of the quaternions, and the smallest tournament in which every two alternatives have a common superior is that of the octonions.

## With fewer assumptions

The definition speaks of mixtures and lengths. For the four numbers less is enough. Let relations be the points of a sphere, and ask only that any two of the three determine the third and that it varies continuously with them. With a reference this is a multiplication on a sphere, and the limits stay the same: at most eight values in any case (Adams 1960), at most four if the two groupings can be deformed into each other (James 1957b), at most two if the two orders can (James 1957a). The proofs are then much harder. The first limit takes another form. With one value a relation and its opposite are separate points, and with more one can pass from the one to the other without a break.

## A reading

That the values cannot be named without contradiction is not put in here. It follows from asking that nothing be lost. A description in which nothing contradicts holds a single value and tells nothing apart, or it has lost something.

What can be glued from every place at once has at most four dimensions. The others are there for each perspective, but not in a way on which all can agree. This may be what the [[outline]] means by dimensions that are folded away.

It also bears on [[hidden-from-below]], where ℍ and ℂ are the two places to look from. ℍ is the most that can be glued from every place. A perspective then has only a part of the eight dimensions as its space, and different perspectives can have different ones. ℂ is what two different spaces have in common, if they have anything in common ([[a-space-of-ones-own]]). It is also the most that separate observers can hold. Whether the two are connected is not clear.

## Relation to other work

A relation with three ends as defined here is called a normed triality (Baez 2002, Section 2.4). The note [A Ladder of Lost Properties](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops/ladder-of-lost-properties.md) in the voting project takes it up and suggests that its threes come from asking binary relations to close up. The present note follows that suggestion.

The law of the square for tables of single values comes from the study of sums of squares (Yuzvinsky 1981). A table that obeys it is called consistently signed there, so what is called a contradiction here goes by the name of consistency. For the octonions the condition is in Albuquerque and Majid (1999). Morier-Genoud and Ovsienko (2011) derive order and grouping in such tables from a single function, and the two ways between the groupings of four limit this function. For tables the essential steps of parts 3 and 4 are there.

The connection between the octonions and cycles on seven points is known (Costa and Pavone 2024). A theorem of Watts and Helton (2023) says that whatever three observers can hold with certainty in a task of this kind they can also hold with the state of Greenberger, Horne and Zeilinger. From this it follows as well that the six triangles are out of reach.

The proofs of the four limits by counting changes of sign, the statements on four and five perspectives, and the comparison with common superiors were not found in the works that were read. This does not show that they are new.

## What is open

- The step from votes to this definition. [[from-votes-to-relations]] leads from the rankings of three alternatives to relations with four values. Eight are needed if each perspective is to have a space of its own ([[a-space-of-ones-own]]), and four perspectives have eight between them. Votes and relations then differ in one sign, whether the way back is the same as the way there or its opposite ([[four-perspectives]]).
- What happens if something may be lost. Most gluing loses something. How little has to be lost with more than eight values is not treated here. If the grouping is to stay free instead, any number of perspectives is possible, and with four of them one has to stand apart like time ([[four-perspectives]]).
- Relations that hold different numbers of values, as between perspectives that resolve differently. The third relation then needs a certain minimum. A bound for it is due to Hopf and Stiefel, and the question as a whole is open (see Zhang and Zhu 2026). For perspectives that tell directions apart there is a similar minimum, and it is the difference between the two ([[what-stands-between]]).
- More than three distinctions without loss. Triangles are not enough for this. The contradiction would have to sit on something that relates triangles to each other. Whether this leads into the tower of relations of the [[outline]] is open.
- Fields. The amount by which small loops fail to close, added up over a lattice, is the quantity from which fields are calculated there (Wilson 1974). With two values this gives electromagnetism, and with four values the kind of field that belongs to the weak force. A field would then be gluing that fails by degree. With eight values the closing of a larger loop depends on how it is filled with triangles, so this does not simply carry over.

## What is checked

The file `lean/HowMuchCanBeGlued.lean` contains the law of the square (`square`); that without contradiction all combinations can be told apart (`apart_without_contradiction`); parts 2, 3 and 4 for units (`no_three_if_order_free`, `no_three_units_if_grouping_free`, `no_four_units`); the complete contradiction of the fourth triangle (`fourth_triangle`) and that it closes if the grouping is free (`fourth_triangle_closes`); that a perspective cannot turn its reference alone in the direction of a unit that has two further independent units (`no_reference_of_ones_own`); and the six triangles (`six_triangles`). It holds for relations and mixtures in general and not only for tables. The step from units to the number of values is made above by hand.

The script `scripts/how_much_can_be_glued.py` recomputes the examples and the counts with whole numbers. It covers that the four products keep lengths and that doubling once more does not; that the tables with 2, 4 and 8 values are unique up to names, and that there is none with 16; what can be arranged by a choice of names, and how many entries can be free of contradiction; the degree to which the fourth triangle closes; the four and the five perspectives; the references that can be turned alone; the state of Greenberger, Horne and Zeilinger; and the statements on voting. Seventeen errors were put into copies of the script on purpose, one at a time, and the checks noticed each of them, one only after a condition had been added. Three other changes were not noticed, because they do not alter any result.

## References

*How far each was read is noted. "Not read" means cited for a well-known result.*

- Adams, J. F. (1960). On the non-existence of elements of Hopf invariant one. *Annals of Mathematics* 72, 20-104. [doi:10.2307/1970147](https://doi.org/10.2307/1970147). Not read.
- Albuquerque, H. and Majid, S. (1999). Quasialgebra structure of the octonions. *Journal of Algebra* 220, 188-224. [doi:10.1006/jabr.1998.7850](https://doi.org/10.1006/jabr.1998.7850). Not read in full, only Section 3.
- Baez, J. C. (2002). The octonions. *Bulletin of the American Mathematical Society* 39, 145-205. [doi:10.1090/S0273-0979-01-00934-X](https://doi.org/10.1090/S0273-0979-01-00934-X). Not read in full, only Section 2.
- Bene Watts, A. and Helton, J. W. (2023). 3XOR games with perfect commuting operator strategies have perfect tensor product strategies and are decidable in polynomial time. *Communications in Mathematical Physics* 400, 731-791. [doi:10.1007/s00220-022-04615-3](https://doi.org/10.1007/s00220-022-04615-3). Not read in full, only the introduction.
- Costa, S. and Pavone, M. (2024). Orthogonal and oriented Fano planes, triangular embeddings of K₇, and geometrical representations of the Frobenius group F₂₁. *AIMS Mathematics*. [doi:10.3934/math.20241676](https://doi.org/10.3934/math.20241676). Not read in full.
- Greenberger, D. M., Horne, M. A. and Zeilinger, A. (1989). Going beyond Bell's theorem. In *Bell's Theorem, Quantum Theory, and Conceptions of the Universe*, 69-72. Kluwer. [arXiv:0712.0921](https://arxiv.org/abs/0712.0921). Not read.
- Hurwitz, A. (1898). Über die Composition der quadratischen Formen von beliebig vielen Variabeln. *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen*, 309-316. Not read.
- James, I. M. (1957a). Multiplication on spheres. I. *Proceedings of the American Mathematical Society* 8, 192-196. [doi:10.1090/S0002-9939-1957-0083726-6](https://doi.org/10.1090/S0002-9939-1957-0083726-6). Only the statements were read.
- James, I. M. (1957b). Multiplication on spheres. II. *Transactions of the American Mathematical Society* 84, 545-558. [doi:10.1090/S0002-9947-1957-0090812-8](https://doi.org/10.1090/S0002-9947-1957-0090812-8). Only the statements were read.
- Mermin, N. D. (1990). Simple unified form for the major no-hidden-variables theorems. *Physical Review Letters* 65, 3373-3376. [doi:10.1103/PhysRevLett.65.3373](https://doi.org/10.1103/PhysRevLett.65.3373). Not read.
- Morier-Genoud, S. and Ovsienko, V. (2011). A series of algebras generalizing the octonions and Hurwitz-Radon identity. *Communications in Mathematical Physics* 306, 83-118. [doi:10.1007/s00220-011-1279-9](https://doi.org/10.1007/s00220-011-1279-9). Not read in full, only Sections 3 and 6.
- Peres, A. (1990). Incompatible results of quantum measurements. *Physics Letters A* 151, 107-108. [doi:10.1016/0375-9601(90)90172-K](https://doi.org/10.1016/0375-9601%2890%2990172-K). Not read.
- Ootsuka, T., Tanaka, E. and Loginov, E. (2005). Non-associative gauge theory. [arXiv:hep-th/0512349](https://arxiv.org/abs/hep-th/0512349). Only the abstract and introduction were read.
- Wilson, K. G. (1974). Confinement of quarks. *Physical Review D* 10, 2445-2459. [doi:10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445). Not read.
- Yuzvinsky, S. (1981). Orthogonal pairings of Euclidean spaces. *Michigan Mathematical Journal* 28, 131-145. [doi:10.1307/mmj/1029002504](https://doi.org/10.1307/mmj/1029002504). Not read.
- Zhang, C. and Zhu, H. (2026). Intercalate matrices and the Hopf-Stiefel function. [arXiv:2612.43074](https://arxiv.org/abs/2612.43074). Only the introduction was read.
