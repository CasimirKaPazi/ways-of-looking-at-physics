# Fixed Points Seen from Inside the Flow

*Working note. It looks at a point where a flow comes to rest from the frame of the flow itself, and at what follows for the three kinds of behaviour, for cycles of contexts and for the four division algebras. Each section holds certain things fixed (smooth flows, holomorphic flows on a sphere, loops of contexts with moves in a group, algebras over the reals) and reports what appears under those constraints. None of it is offered as a foundation. The mathematics is elementary or cited, and readings are marked.*

## The starting remark

"A fixed point is not a hole" is true only from a bird's-eye view. This is the author's observation. In the frame of the vector field itself, the field vanishes at the fixed point, the approach slows without end, and the point is never reached. Looking at the field from outside, as a picture on a plane, already assumes a second perspective.

This can be made exact by measuring with the field instead of with an outside ruler.

## The fixed point is at infinity in the field's own measure

Take a smooth vector field v that vanishes at a point p. No trajectory reaches p in finite time; this is the uniqueness of solutions. Now measure distance by the time the flow needs, so that a step of length |dx| counts as |dx|/|v|. In this measure p is infinitely far from everything. The world of the flow is the space with p removed, and it is complete: nothing is missing from it.

In one dimension, take the field −x on the line. Its own coordinate is t = −log|x|. The line without the origin becomes two infinite lines, one for each sign. A single fixed point seen from outside is, from inside, two separate unbounded directions. Rescaling x becomes shifting t, so the inside view has no scale.

In two dimensions, take the plane without the origin and the measure |dz|/|z|. It is an infinite cylinder. The origin sits infinitely far down, and a loop around the cylinder cannot be contracted. So in the field's own frame the fixed point is a hole in the full topological sense, with a loop around it, while in the outside frame it is an ordinary point. Both descriptions are correct and they belong to different frames. The cylinder's two coordinates are the logarithm of the radius and the angle, which are the radial and angular directions of [[strange-loop]].

## Three kinds of end

A direction field on a two-dimensional sphere must vanish somewhere. A sky that is complete and a direction that is defined everywhere cannot both be had. From outside, the cost appears as fixed points. From inside, it appears as a sky that is not closed. This is one place where the excluded uncertainty has to go somewhere.

For the flows that Lorentz transformations induce on an observer's sky, the picture is completely explicit. The field has two zeros, which may coincide, and its own measure is flat everywhere. Two cases occur.

If the zeros are distinct, the sky without them is an infinite flat cylinder. The flow moves along the axis, around the circle, or along a spiral. Along the axis is a boost: one runs from one end toward the other and arrives at neither. Around the circle is a rotation: one returns. The spiral is the general case and is the spiral worldline of [[strange-loop]].

If the zeros coincide, the sky without that one point is a flat plane and the flow is uniform straight motion. This is the null rotation.

So the three kinds differ in how one's own path meets the points at infinity. It runs between two of them, or it closes around a hole and meets none, or it is a straight line with a single one. The third is the limit of both others, where the cylinder's circumference grows without bound. This is the standard classification by trace, read from inside. *Reading:* it also agrees with the author's reading of the trilemma of justification: foundation as fixed point, circularity as loop, regress as the line with one point at infinity.

Two things follow. The three kinds are obtained without any appeal to curvature. And the frame of the flow is flat in every case, which matches the statement that the perspective itself is flat while what it relates to closes or diverges ([[three-aspects]]).

One coordinate on the cylinder carries both directions: its real part is the time of the flow and its imaginary part is the angle around the hole. Time and phase appear as the two perpendicular parts of a single quantity.

Which of the three kinds is time for an observer has an answer in known theorems of quantum field theory. For an observer with a horizon it is the first kind (Bisognano and Wichmann), with the circumference of the cylinder as the inverse temperature. The third kind, ordinary translation, is the difference of two flows of the first kind that share one end (Borchers; Wiesbrock).

## A fixed point below is a loop above

A rotation of the sky fixes two points. In the spinor description, where each point of the sky carries a circle of phase, the same rotation fixes nothing. Above each of the two fixed points the motion runs around the phase circle. What is a point at rest when phase is not resolved is a closed loop when it is.

This is the sense in which a fixed point and a loop are the same item at two resolutions. Seen from outside, the same relation is the mapping torus of a map: a space fibred over a circle, in which the fixed points of the map are the closed paths that wind once around.

The spheres on which no end is forced, because they carry a full set of directions that vanish nowhere, are those of dimension one, three and seven.

## A cycle of contexts around the fixed point

The outline takes a cycle of perspectives that agree pairwise and do not glue, and a hole in the sense above, to be the same thing. For one class of cycles this can be said exactly. The class is narrow, and where it stops is listed at the end of the section.

**The frame for cycles.** Take a loop of contexts, each allowing a relation between two neighbouring variables. Composing the relations once around the loop gives a map of the values of the first variable to themselves, the monodromy. A global assignment is a fixed point of the monodromy. If the relations are moves by elements of a group that acts freely on the values, the monodromy is one group element, the holonomy, and an assignment exists exactly when the holonomy is the identity. These statements are proved, and checked in the Lean proof assistant, in [Loops of Relations](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops-of-relations.md); [[aggregating-perspectives]] reports them. This is the mapping torus of the previous section with the loop of contexts as its circle.

**The flow's own frame is such a set of values.** Take the plane with the origin removed, the cylinder of the second section. The non-zero complex numbers act on it by multiplication, and the action is free: a multiplication other than by 1 moves every point. Scalings shift the cylinder along its axis and rotations turn it around the hole.

Let the values of every variable be points of the cylinder and let each context allow a move by multiplication. The holonomy is multiplication by one number λ, the product of the moves. Then:

- if λ = 1, a global assignment exists;
- if λ is a rotation that returns to the start after k applications and not before, none exists, and one exists on the loop run k times;
- if λ is a scaling, or a rotation that never returns to the start, none exists on any finite cover.

In each case without an assignment, the map of the whole plane given by λ does have fixed points. They are 0 and the point at infinity and no others. These are the zeros of the field, the two ends of the cylinder, which lie infinitely far away in the field's own measure. *(Elementary.)*

So within this class the obstruction of the cycle and the hole coincide in a definite sense: the assignment that the cycle lacks sits exactly at the point that the flow cannot reach. Seen from outside, the cycle has a solution, the degenerate one in which every variable takes the value at the fixed point. Seen from inside, that value does not exist, and the cycle is obstructed.

**The two known cycles.** The cycle of the Liar has two values and negation as its move. Place the values at +1 and −1. Negation is multiplication by −1, a half turn around the hole, and a cycle with an odd number of negations has holonomy −1. It closes on the double cover: going around the contexts twice is one full turn around the hole. On the line alone, the picture of the second section applies: the fixed point separates the two signs, and no path leads from one to the other.

A majority cycle, in which each alternative lies one step below the previous one, has a step down an unbounded line as its move. In the coordinate t of the second section a step down is a shift, which from outside is a scaling. The holonomy is the shift by all the steps together, a scaling, and it has no fixed point short of the end of the cylinder. This is motion of the first kind in the classification above: it runs toward an end and does not arrive. If the line is closed by a single point at infinity instead of two ends, the same shift is motion of the third kind, with that one point as its only fixed point. Either way the fixed points are the points at infinity. A cycle on a bounded line has no model at all, and from inside there is no bounded line: the flow's own coordinate is unbounded in both directions.

The three ways in which the obstruction can be absent, as they are listed in *Loops of Relations*, read as follows here. There is no loop of contexts. The holonomy has finite order, so the loop closes on a cover. Or a value is added that the holonomy leaves fixed, which here means adding the fixed point itself to the space of values: taking the bird's-eye view.

*Reading.* The step from the line to the plane, from sign to phase, appears in this picture as follows. On the line the two signs are separate worlds and the Liar's move has to jump between them. In the plane the same move is a half turn, and the obstruction becomes a count of turns. The cycle of contexts and the loop around the hole are then two different circles, the base and the fibre of the mapping torus, and the holonomy says how far one trip around the first carries along the second. For the Liar the count is the same as for a spinor, which one full turn takes to its negative and two restore. Whether more than the count is shared has not been examined.

**Where this stops.**

- The class is small. The moves must come from a group that acts freely. For general relations an assignment is still a fixed point of the monodromy, but the monodromy is then a relation and not one element of a group, as for a majority cycle whose steps may have any size.
- A single loop is not the general case. By Vorob'ev's theorem gluing can fail only where contexts overlap in a cycle, but the contexts of most scenarios, those of Arrow's theorem among them, do not form one loop.
- Within the class the holonomy is the whole obstruction, and it is a cohomology class of the loop with values in the group. Outside it, the cohomological test is sufficient and not necessary, and nothing here bears on that.
- Probabilities are not treated. In the cited work every probabilistic model of a loop with finite values comes from consistent assignments on a finite cover, so the finite-order case extends. The infinite-order case has no probabilistic model.
- The picture has one hole. Several holes, and flows in more dimensions than two, are not considered.