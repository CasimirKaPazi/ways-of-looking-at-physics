# From Votes to Relations

*Working note on a step the [[outline]] names as missing: the passage from votes to relations that vary continuously. It takes the smallest case, three alternatives and one who ranks them. What it says about voting, and the two theorems, are proved here. What it says about loop quantum gravity is known from there, and only the way to it is added. Readings are marked.*

## The point

Put three alternatives and the one who ranks them on the four corners of a tetrahedron. A ranking is how this tetrahedron looks from one of six directions. All voters look at the same tetrahedron, each from a direction of their own, and the majority looks from the mean of these directions. From there it can look like nothing that any voter sees: the three alternatives stand all around the one who ranks them. That is the majority cycle.

Voters know six directions, along three axes. Suppose that no direction is special, that every one of them shows a ranking, and that the view turns smoothly from each to the next. Then there can be no voters behind it any more. What is left is the smallest quantum tetrahedron of loop quantum gravity.

With two perspectives a second thing is lost. If they share a question and each looks from a direction of its own, they cannot share the answer. Each has its own copy, and the relation between the two copies is a turn in space, which is a quaternion. This relation varies continuously, it has two ends, and it holds four values in the sense of [[how-much-can-be-glued]].

So the passage from votes to relations has two steps. First no direction is special, then none is common.

## A ranking is a view

Let a, b and c be three alternatives and v the one who ranks them. Place the four on corners of a cube so that no two are neighbours. They are then the corners of a regular tetrahedron that fits into the cube.

Look straight at one side of the cube. The tetrahedron fills the square, and its four corners are those of the square. Go around counterclockwise, starting from v. The three alternatives follow one after the other, and this is a ranking. The six sides of the cube show the six rankings, and opposite sides show opposite rankings. The three axes say which alternative is in the middle. They are the three ways to divide the four corners into two pairs.

![One tetrahedron, seen by three voters and by their majority](figures/views-of-a-tetrahedron.svg)

Any two alternatives x and y form a triangle with v. Give it its area as it is seen, positive if v, x, y run counterclockwise and negative if not, in a unit in which half the square is 1. Then a voter sees 1 if x is ranked above y, and −1 if not.

**The majority is a view too.** Let w be the mean of the directions the voters look from. The area seen from a direction is a linear function of the direction. So the area seen from w is the mean of the areas that the voters see, and this is the margin by which x is ranked above y. The majority looks at the same tetrahedron from w. (The more the voters disagree, the shorter is w, and the smaller are all areas.)

From w there are two cases. If v lies on the outline, the alternatives are seen within a half turn, one after the other, and the majority is a ranking. If v lies inside the triangle a, b, c, they stand all around, and the majority is a cycle.

In Condorcet's example three voters rank a over b over c, b over c over a, and c over a over b. They look at the three sides of the cube that meet at the corner v, and the mean of their directions points straight at this corner.

If some alternative is in the middle for no voter, one axis is not used. All directions then lie in a plane, the mean lies in it too, and from no direction in this plane is v seen inside the triangle. This is one of the known conditions that exclude a cycle (Sen 1966).

*Reading.* No voter is wrong, and no view contradicts another. All are views of one thing. The cycle is how this thing looks from a direction in which nobody stands.

**Closure.** Give every face of the tetrahedron the sign + if its outside is turned towards the direction one looks from, and − if it is turned away. In a ranking two faces have + and two have −, so the four signs add up to zero. The converse holds as well. In a cycle the three faces at v have the same sign, and no fourth sign can balance three. So **that a ranking is transitive and that the four faces of a tetrahedron add up to zero are one statement**. It carries over to any number of alternatives: signs for all triangles among them and v that add up to zero on every tetrahedron are exactly the rankings.

## Smooth relations have no voters

Between the six directions nobody stands. Could there be voters there as well, one for every direction? A voter answers every question with yes or no, and this sets a limit.

**Theorem 1.** Let a yes/no question change gradually into its opposite, and let the share of voters who answer differently at two stages be at most C·s², where s is the distance between the stages and the whole way is 1. No electorate, of any size, answers in this way.

*Proof.* Divide the way into N equal steps. At its end every voter answers the opposite of what they answered at the beginning, so every voter has changed at least once. The shares that change in the single steps add up to at least 1. But together they are at most N·C/N² = C/N, and this is less than 1 if N is large. ∎

If two questions agree with the margin cos θ, where θ is an angle between them, the share of different answers is (1 − cos θ)/2. For small angles this grows with the square of the angle. So a relation that varies smoothly is not an agreement between the answers of voters. With voters the share can at best grow in proportion to the angle.

*Reading.* This is the Liar in a continuous form. On the way around, yes becomes no, and there is no step at which it happens.

The argument is known from Bell's theorem, where the inequalities of Pearle (1970) and of Braunstein and Caves (1990) are chains of this kind.

## Every direction shows a ranking

Now let no direction be special. From every direction the four faces answer with + or −, always two with + and two with −, and between directions that are close to each other the answers rarely differ.

Quantum theory has such questions. A yes/no question that can be asked from every direction, none of which is special, is a spin ½. Four of them together have 16 dimensions. In one fixed direction their answers add up to zero in six ways, the six rankings. If they are to add up to zero in all directions at once, two dimensions are left. It is enough to ask for this in two directions, the others follow. The result is the smallest quantum tetrahedron of loop quantum gravity (Barbieri 1998, Baez and Barrett 1999). There the condition is called closure as well. It says that four areas, each with a direction, are the faces of a tetrahedron. So the condition that makes a voter's ranking transitive is the one that makes four areas a piece of space.

There are no voters behind this. Because the four add up to zero, three faces tell from a direction u what the fourth answers from there. What they tell from u and what the fourth itself answers from another direction u′ agree with the margin cos θ, where θ is the angle between u and u′. This holds in every state, and by Theorem 1 no voters answer like this.

What the two dimensions hold can be read off the rankings. A state gives an amplitude to each of the six rankings, and a ranking and its opposite get the same. So there are three amplitudes, for a, for b and for c in the middle, and they add up to zero. From every direction one finds a ranking. Which one is not settled before.

Two states stand out. In them the three amplitudes have equal size, and from a to b to c the phase moves on by a third of a turn each time, forwards in the one state and backwards in the other. These are the two states in which the tetrahedron has a definite orientation. So the two directions of the majority cycle are still there. No view shows a cycle any more, but the tetrahedron itself is right-handed or left-handed. This needs the complex numbers. With real amplitudes both orientations are equally strong.

## Two perspectives with a common question

One tetrahedron is one perspective. Let a second one share a face with it.

As long as there is one direction for all, this is no difficulty. Four alternatives and v have ten triangles and five tetrahedra, every triangle belongs to two of them, and the signs that add up to zero on all five are the 24 rankings of four alternatives.

**Theorem 2.** Let two tetrahedra have exactly one face in common, and let this face give one answer that counts for both. Let the first be looked at from u and the second from u′. If u and u′ are neither equal nor opposite, there is no state in which both show a ranking with certainty.

*Proof.* Let A be the sum of the four answers of the first from u, and B that of the second from u′. Both are operations on the state ψ, and to show a ranking with certainty means Aψ = 0 and Bψ = 0. Then (AB − BA)ψ = 0 as well. Answers of different faces can be exchanged, so what is left of AB − BA comes from the common face alone. For a spin ½ it is a number times the question from the direction at right angles to u and u′, and the number is zero only if u and u′ are equal or opposite. That question has the answers + and − and never 0, so it turns no state into zero. ∎

So there are two possibilities. Either all look from one direction, and then the answers can be those of voters. Or each perspective has its own copy of the common face.

Loop quantum gravity is built in the second way. Its states are made of tetrahedra and larger pieces, and a face between two of them is described from both sides, with a direction as seen from the one and a direction as seen from the other (Freidel and Speziale 2010). Between the two stands a turn, which says how the directions of the one perspective are turned against those of the other. Such a turn is given by a quaternion x of length one. Each of the two can choose its own directions, and x then becomes a x b̄, with one factor for each end.

This is a relation in the sense of [[how-much-can-be-glued]], with four values. It is a point on a sphere in four dimensions, it varies continuously, it has an opposite, and two relations differ by degree. Three perspectives are related by three turns, and their triangle closes if the three together are no turn at all.

The two things that have been asked for limit each other. A face whose answers fit from every direction with those of its own tetrahedron is completely entangled with the other three. Then it has no definite relation to its copy on the other side, only an amplitude for every possible relation. For a spin ½ this amplitude is a linear map from the one end to the other. In [[hidden-from-below]] a relation between two perspectives is such a map as well, there with eight values at each end.

*Reading.* A relation is what stands between two perspectives that have a question in common and no direction.

## What is reached and what is not

- The passage leads from one value to four. As long as there is a common direction, a relation is a sign. If there is none, it is a quaternion. There is no stop in between, because closure in two directions gives closure in all.
- It does not lead to eight values. A relation with eight values has no ends that could be turned one by one ([[how-much-can-be-glued]]). What asks for eight is that space itself belongs to the one who looks ([[a-space-of-ones-own]]). Another way there is to count. The relations here are those between two tetrahedra. The four corners of a single one, with all that they have between them, already have eight values ([[four-perspectives]]).
- The directions are put in. They are those of the space in which four corners span a tetrahedron. Penrose (1971) went the other way. He started from spins and the ways to combine them, without any directions, and found the angles between directions in three dimensions as the relations between large systems (proof in Szabados 2022). For votes this would mean voters who know who agrees with whom and have no common word for yes. [[what-stands-between]] takes the simplest case, in which two are the same or different in one way. The directions then follow, and so does that they have three dimensions.
- That amplitudes take the place of the voters is taken from quantum theory. Shown here is only that the voters have to go if the view turns smoothly.
- With more than three alternatives closure stays the same, and for any three of them there is a tetrahedron as above. But the signs of a ranking of four alternatives are no longer the areas of one flat picture.

## Relation to other work

That the margins of three alternatives lie in a cube, with the rankings at six of its corners and the cycles at the two others, is Saari's representation cube (1995). Zwicker (1991) divides the margins into a part that ranks and a part that goes around, and calls the second one spin. Here it is the part of the direction w that points along the diagonal of the cube through v. The one who ranks as a fourth corner, and with it the majority as a view, was not found in what was read, and neither was a connection between rankings and the quantum tetrahedron. This does not show that they are new.

Everything said about the quantum tetrahedron is known: closure, the two dimensions for four spins ½, the two states of definite orientation (see Ling, Xiao and Wu 2019), and the turn between the two sides of a face.

In the voting project the circulations of the triples of four alternatives add up to zero on a tetrahedron ([More than Loops](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops/more-than-loops.md), Section 7). With the one who ranks as a further corner, a comparison is such a triple too, and Proposition 7 there is the closure used here. That a circle seen from one of its points is a line is the first step of [The Line and the Circle](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops/line-and-circle.md).

## What is checked

The script `scripts/from_votes_to_relations.py` recomputes the statements about rankings, the majority in all electorates of up to seven voters, the signs for three and four alternatives, the four spins with everything said about their two dimensions, and Theorem 2 for several directions. It uses whole numbers and fractions, except for one cosine. It needs only Python and runs in about a second. Twelve errors were put into copies of the script on purpose, one at a time, and the checks noticed each of them, one only after a check had been added. The figure is drawn by `scripts/draw_views_of_a_tetrahedron.py` from the same corners.

The file `lean/FromVotesToRelations.lean` holds the proofs that transitivity and closure are one statement (`ranking_iff_closes`, `transitive_if_closed`), of Theorem 1 (`everyone_changes`, `no_voters_if_smooth`) and of Theorem 2 (`nothing_in_common`, `spin_half`), checked in Lean without a library.

## References

*How far each was read is noted. "Not read" means cited for a well-known result.*

- Baez, J. C. and Barrett, J. W. (1999). The quantum tetrahedron in 3 and 4 dimensions. *Advances in Theoretical and Mathematical Physics* 3, 815-850. [doi:10.4310/ATMP.1999.v3.n4.a3](https://doi.org/10.4310/ATMP.1999.v3.n4.a3). Not read in full.
- Barbieri, A. (1998). Quantum tetrahedra and simplicial spin networks. *Nuclear Physics B* 518, 714-728. [doi:10.1016/S0550-3213(98)00093-5](https://doi.org/10.1016/S0550-3213%2898%2900093-5). Not read.
- Braunstein, S. L. and Caves, C. M. (1990). Wringing out better Bell inequalities. *Annals of Physics* 202, 22-56. [doi:10.1016/0003-4916(90)90339-P](https://doi.org/10.1016/0003-4916%2890%2990339-P). Only the abstract was read.
- Freidel, L. and Speziale, S. (2010). Twisted geometries: A geometric parametrization of SU(2) phase space. *Physical Review D* 82, 084040. [doi:10.1103/PhysRevD.82.084040](https://doi.org/10.1103/PhysRevD.82.084040). Not read in full.
- Ling, Y., Xiao, Y. and Wu, M.-H. (2019). Note on quantum entanglement and quantum geometry. *Physics Letters B* 798, 135023. [doi:10.1016/j.physletb.2019.135023](https://doi.org/10.1016/j.physletb.2019.135023). Not read in full.
- Pearle, P. M. (1970). Hidden-variable example based upon data rejection. *Physical Review D* 2, 1418-1425. [doi:10.1103/PhysRevD.2.1418](https://doi.org/10.1103/PhysRevD.2.1418). Not read.
- Penrose, R. (1971). Angular momentum: an approach to combinatorial space-time. In T. Bastin (ed.), *Quantum Theory and Beyond*, Cambridge University Press, 151-180. Not read in full.
- Saari, D. G. (1995). *Basic Geometry of Voting*. Springer. [doi:10.1007/978-3-642-57748-2](https://doi.org/10.1007/978-3-642-57748-2). Not read.
- Sen, A. K. (1966). A possibility theorem on majority decisions. *Econometrica* 34, 491-499. [doi:10.2307/1909947](https://doi.org/10.2307/1909947). Not read.
- Szabados, L. B. (2022). A note on Penrose's spin-geometry theorem and the geometry of 'empirical quantum angles'. *Foundations of Physics* 52, 96. [doi:10.1007/s10701-022-00616-3](https://doi.org/10.1007/s10701-022-00616-3). Only the abstract and introduction were read.
- Zwicker, W. S. (1991). The voters' paradox, spin, and the Borda count. *Mathematical Social Sciences* 22, 187-227. [doi:10.1016/0165-4896(91)90023-K](https://doi.org/10.1016/0165-4896%2891%2990023-K). Only the abstract was read.
