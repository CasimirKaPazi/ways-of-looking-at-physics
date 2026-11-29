---
extracted_from: "[[shape-of-a-distinction]]"
---
# Aggregating perspectives: the social choice connection

If existence requires a reference, then there is no single privileged view from which everything is the case. But then a question follows immediately, and it is not a side issue: given many perspectives, each partial, can their views be combined into one?

This is the ontological question in its practical form, and it happens to be the exact subject of a mature mathematical field. Social choice theory asks whether individual preferences can be aggregated into a collective one without bias or manipulability. Arrow's theorem answers that with three or more alternatives, any aggregation satisfying two mild conditions is a dictatorship. The Gibbard-Satterthwaite theorem gives the corresponding result for voting rules: with three or more alternatives, the only non-manipulable rules are dictatorships. Gibbard's later results extend this to game forms and to rules that use randomisation.

The reason to take this seriously as ontology, rather than as an application, is the *threshold* noted in [[shape-of-a-distinction]]. Two alternatives aggregate cleanly. Three generate the cycle in which A beats B beats C beats A, locally coherent and globally unresolvable. That is the same local-to-global shape as the contextuality obstruction, which likewise switches on at dimension three: pairwise-consistent assignments that admit no global extension. And it is the same shape again as the argument of the linked note: local views each perfectly consistent, no view of the whole. The shape is shared. The kind of obstruction is not the same, and the difference can now be stated exactly.

Most of what follows is worked out in a separate repository, [Impossibility, Self-Reference and Collective Choice](https://github.com/CasimirKaPazi/contextuality-voting-paradox), with proofs, computations on small cases and checks in the Lean proof assistant. This note records where that work stands as far as it bears on [[shape-of-a-distinction]]. Each statement is marked as cited from the literature, proved in that repository, or interpretation. Apart from one paper, everything in that repository is a draft.

## Cited results

Lawvere showed that the diagonal arguments (Cantor, Russell, Gödel, Tarski, the halting problem) are instances of one categorical fixed-point theorem. Abramsky and Zvesper extended the Lawvere framework into interactive settings, treating the Brandenburger-Keisler impossibility result as a two-person version of Russell's paradox. Kishida has shown that logical paradoxes arising from circular reference (the Gödel fixed-point and diagonalisation family) share the same topological structure as the quantum paradoxes, by recasting the topological model of contextuality as a semantics of logical paradoxes. By Vorob'ev's theorem, local data on a family of contexts can fail to fit one global assignment only where the contexts overlap in a cycle.

Tanaka proved that Arrow's impossibility theorem is equivalent to the Brouwer fixed-point theorem in the case of two individuals and three alternatives. Baryshnikov gave a homological proof of Arrow's theorem. Livson and Prokopenko introduce a general object called a "Self-Reference System" and use it to set Arrow's theorem and Gödel's incompleteness side by side. In both, what carries the impossibility is self-referential: in social choice, profiles that aggregate to complete Condorcet paradoxes, where every alternative is strictly preferred to itself; in arithmetic, the Gödel sentences. Their own conclusion is that the mechanisms behind the two results differ in subtle ways. Two follow-up papers by the same group complete the social choice side. Whenever Arrow's conditions other than transitivity hold, some profile aggregates to a cycle through all alternatives, with indifference allowed. And the contradiction in Condorcet's paradox corresponds to the non-orientability of a surface (a Klein bottle or a real projective plane), so that Arrow's theorem can be restated as an orientability condition: given the other axioms, non-dictatorship holds exactly when the social choices are non-orientable.

Abramsky gave a categorical account of Arrow's theorem, motivated explicitly by the wish to expose common structure with no-go theorems in quantum foundations. Independence of irrelevant alternatives turns out to be exactly the statement that the social welfare function is a *natural transformation*, the Pareto condition becomes diagonal-preservation, and the theorem reads "the only diagonal-preserving natural transformations from ballots to preferences are the projections". His own assessment is cautious: the arguments, he notes, are substantially different, and the categorical language puts the results in a common framework in a way that is suggestive and may prove fruitful. The identified point of contact is that independence of irrelevant alternatives plays the role that independence assumptions play in quantum foundations.

On the side of strategy, game theory has halting-type results: players modelled as Turing machines that simulate one another cannot in general compute correct best responses (Binmore; Anderlini; Nachbar and Zame; Canning). With infinitely many voters, non-dictatorial Arrovian rules exist, but none is computable (Mihara).

## Arrow's theorem is symmetry breaking, one step from contextuality

A reduction of Arrow's theorem to the contextuality obstruction was missing. The result found is that Arrow's theorem is not a case of contextuality, and that what separates the two is exactly a symmetry ([Contextuality and Symmetry](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/contextuality-and-symmetry.md); draft [Four Levels of Obstruction in Social Choice](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/papers/drafts/levels-of-obstruction.md)).

Write aggregation as a scenario in the sheaf-theoretic sense. There is a variable for each pair of alternatives together with each pattern of how the voters rank that pair: the social decision on the pair when the voters stand that way. A context is a profile, and it holds one such variable per pair. The constraint in a context is that the social decisions form a ranking. Requiring a variable to have one value whatever profile it appears in is independence of irrelevant alternatives. So Abramsky's point of contact becomes an identity: in this scenario, independence of irrelevant alternatives is non-contextuality.

The global solutions of the scenario are the dictatorships, which is Arrow's theorem. The empirical models, that is, the lottery-valued rules that agree wherever two profiles share a variable, are exactly the mixtures of dictatorships, for any number of alternatives and voters *(proved there and checked in Lean)*. So the scenario is not contextual. Its hidden variable is the dictator. What fails is something else: no global solution treats the voters alike. If only objects that are symmetric under permutations of the voters are allowed, random dictatorship is the one model left, and it is strongly contextual. Its hidden variable is the symmetry break.

This gives four levels in place of the three of sheaf-theoretic contextuality:

1. no locally consistent model at all;
2. locally consistent models and no global solution, which is contextuality;
3. global solutions, none of them symmetric, which is symmetry breaking;
4. a symmetric global solution.

Arrow's theorem and the Gibbard-Satterthwaite theorem sit at the third level, and dividing by the voters' permutations moves them to the second. The incompatibility of the Condorcet principle with consistency across electorates (Young and Levenglick), read for jointly drawn winners, sits at the first level, and so does the no-show theorem. For three alternatives the electorate scenario passes through all four levels as the number of voters grows: the fourth level up to two voters, the third from three to seven, the second at eight, the first from nine *(proved there; the impossibilities at eight and nine are checked in Lean for anonymous rules)*.

For loops of contexts the step between the second and third level also runs the other way ([Covers and Division](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/covers-and-division.md)). Every empirical model of a loop with finite value sets is the division of a non-contextual model on a finite cover, the loop run several times. The combinatorial core of this is known (Kharoof, Okay and Ipek), and the reading as a cover is added there. On a loop, then, a contextual model is a consistent history over several rounds in which the rounds have been identified as one.

## One cycle in three value spaces

Encode a Condorcet cycle in the sheaf-theoretic framework, with alternatives as measurements and their positions as outcomes ([Two Kinds of Loop](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/two-kinds-of-loop.md); draft [Cycles and Twists](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/papers/drafts/cycles-and-twists.md)). If the positions form a finite line, no valid model exists at all: whatever occupies the top would need something above it. If they form a circle, the cycle is simply consistent. Only on an unbounded line is the cycle contextual, and there only possibilistically: no probabilistic model realises a cycle on the line. Probabilistic contextuality appears on the circle with four alternatives, for a candidate that beats every member of a cycle. These are the first, second and fourth level in one example.

The machinery that detects contextuality (cohomology invariants, logical Bell inequalities) is built for finite outcome sets and does not see the Condorcet obstruction directly. That obstruction is a winding number: lifting the cycle from the circle to the line, one returns one level higher. It counts in integers, where the Liar counts mod 2. The Klein bottle of Livson, Pritam and Prokopenko sits between them. Its seam is the contradictory cycle, where the two windings +1 and −1 are identified, and a loop of social preferences reverses orientation exactly when it crosses the seam an odd number of times. Forgetting the direction of winding turns the integer obstruction into a mod-2 one. For more alternatives the parity persists, while the space is non-orientable only when the number of pairwise comparisons is odd *(proved there; the statements for three alternatives are checked in Lean)*.

## One frame for the Liar, the cycle and strategy

A single frame for the two kinds of obstruction now exists in a first form ([Loops of Relations](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops-of-relations.md)). Take a loop of contexts, each allowing a relation between two neighbouring variables. Composing the relations once around the loop gives the monodromy, and the global sections of the loop are the fixed points of the monodromy. If the relations are moves by elements of a group that acts freely, going around the loop multiplies them to a holonomy, and three cases follow. If the holonomy is the identity there is a section. If it has finite order k there is none, but there is one on the loop run k times. If it has infinite order there is none on any finite cover *(proved there and checked in Lean)*.

The Liar is the case of order two, with negation as the move. The Condorcet cycle is the case of infinite order, with a step down an unbounded order as the move. Reduction mod 2 is a homomorphism from the integers to the group of two elements. It turns a Condorcet cycle of n unit steps into a Liar cycle with n negations, whose obstruction survives exactly when n is odd. So the two obstructions are instances of one statement, with the reduction as a map between them. That this settles the question of a common frame is a judgement, and the frame covers single loops only.

Two consequences. On finite value sets every contextual loop closes on some finite cover, so an obstruction that survives every finite cover needs an infinite value set. This is the exact form of the remark that finite methods do not see the Condorcet obstruction. And the three ways in which an obstruction can be absent become visible together: there is no loop (Vorob'ev), the loop closes when run several times, or a value is added that the holonomy leaves fixed. The truth-value gap is fixed by negation, the centre of a disc by rotation, the uniform lottery by renaming the alternatives.

Strategy enters the same frame as a loop of length two in which one edge is chosen by an adversary. One edge is a player's requirement to reply best. The other is whatever the opponents do in response to the player's strategy. A fixed point can then exist in two senses: for some choice of the opponents, or for every choice. *Reading:* aggregation paradoxes fail in the first sense, since no consistent global answer exists. The strategic barrier fails in the second, where answers may exist and none survives every admissible choice of the others.

## Strategy as a halting problem

Gibbard is the result that matters most for the ontological reading, because it is about *manipulation*, about a system whose participants can anticipate and exploit its own operation, which is self-reference in the most literal available sense. Strategy lives on the walls between profiles with a Condorcet winner and profiles with a cycle, and Gibbard-Satterthwaite guarantees that such walls exist for every non-dictatorial rule. Arrow then appears as a static diagonal, yielding a contradiction, and Gibbard as a dynamic one, yielding a halting-type problem *(interpretation)*.

The exact statement (draft [Walls and Strategy](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/papers/drafts/walls-and-strategy.md)): every game form with at least three outcomes is either dictatorial or leaves some player, at some preference, without any program that always computes a best reply against programs that read its code. The diagonal step is in substance Canning's, and the depth lies in Gibbard's 1973 theorem *(the combination is checked in Lean from Gibbard's definitions)*.

The stronger version, in which the opponents must themselves be rational, is no longer simply open. It holds for every two-player game form that is not tight, for every totally tight form and for every game of perfect information. It fails on some tight forms in which either player can impose the same outcome, and for three outcomes an exact criterion decides *(proved there, partly by exhaustive search, partly checked in Lean)*. For sequential procedures with visible moves the diagonal disappears. With lotteries as outcomes, Gibbard's 1978 theorem gives the price of escape: a non-dictatorial procedure either keeps the computability barrier or is inefficient before the draw. Open: forms with four or more outcomes, and strategists who randomise.

## Where the symmetry goes

*Reading, from [Where the Symmetry Goes](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/where-the-symmetry-goes.md).* The profile of a Condorcet cycle has a symmetry without a fixed point: renaming the alternatives cyclically exchanges the ballots among the voters. A ranking has no symmetry at all. Aggregation into a ranking therefore has to put that symmetry somewhere, and there are three places. It can stay in the output, as a paradox: the cycle itself. It can go into the rule, as a dictator, a tie-breaker or an agenda. Or it can go into a fixed point that is not a single alternative, a lottery.

One exact form of this is a degree ([The Global Form](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/global-form.md)). For three alternatives the six rankings form a hexagon, and each voter has a degree: how often the social ranking winds around the hexagon while that voter goes around once. Unanimity makes the degrees sum to one. Independence of irrelevant alternatives makes each degree −1, 0 or 1 and turns a non-zero degree into a dictatorship or its reverse. This is a short form of Baryshnikov's proof. If the voters are treated alike, all n degrees are equal and n times the degree must be one, which has no solution in integers. The three placements are the three ways out: give up equal treatment (a dictator), give up the integers (a lottery, with degree 1/n for random dictatorship), or give up the circle, so that the output can be a cycle or a tie *(proved there for three alternatives and checked in Lean; that these are the three placements is interpretation)*.

## The constructive consequence

All of the above characterises what fails. If impossibility is an obstruction of this kind, then mechanisms that avoid closure (that do not attempt a total function from profiles to outcomes) are not covered by the theorems. This is the point at which the ontology becomes prescriptive: the escape from incompleteness is not a cleverer complete system but an open-ended process, and the same conclusion holds whether one arrives at it from Gödel, from Gibbard, or from the argument of [[shape-of-a-distinction]].

Randomness enters in a specific role. A random fallback is a point no participant can steer, so nobody needs to simulate anyone in order to face it. It cuts the strategic regress rather than resolving it. By the theorem on lotteries above, the price is efficiency before the draw, and deliberation is what wins that efficiency back while carrying the regress. CORE, a consensus mechanism developed Hiveism (in the same repository, see [CORE](https://github.com/CasimirKaPazi/contextuality-voting-paradox/paper/CORE.md)), is a proposal of this kind: it declines to be a total function, keeps deliberation open, and answers with a random fallback the cases that cannot be resolved from within. In the simplest procedure of this type, approval with a veto and a lottery on ties, approving what one prefers to the fallback is right against every rational opponent *(proved there and checked in Lean)*.

## Where this meets the other notes

*This section is interpretation.*

The two responses to failed gluing in [[forgetting-and-gluing]] are a break, where one view is taken and the others dropped, and a descent, where each view forgets until what remains fits. A dictator is a break. Random dictatorship is a break made by chance, and its draw is the hidden variable of the model. The four levels add that a break is needed only where the perspectives are required to be treated alike: with the perspectives named, the scenario has global solutions.

The reading given in *Covers and Division* fits the account of time in [[shape-of-a-distinction]], where a conflict is resolved in a wider view that is again a perspective. On a loop, a contextual model is consistent once the rounds are told apart. The paradox is not in the data. It is in identifying the passes as one, and carried through time it has a definite state at every moment.

The working assumption of [[outline]], that a cycle of perspectives and a hole are the same thing, has on the side of the cycles an exact form to compare with: sections of a loop are fixed points of its monodromy, and the obstruction is a holonomy, of order two for the Liar and of infinite order for the Condorcet cycle. The second needs an unbounded space of values, as the hole of [[fixed-points-from-inside]] lies infinitely far away in the flow's own measure. Whether these are one construction has not been examined.

The list of four algebras appears here as well ([A Ladder of Lost Properties](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/ladder-of-lost-properties.md)). Ballots on m alternatives, written as utilities, form a sphere of dimension m − 2. For two, three, five and nine alternatives this is the sphere of unit elements of the real numbers, the complex numbers, the quaternions and the octonions. For continuous rules the theorem behind the list decides what exists: with an even number of alternatives from four on, every unanimous continuous rule has one voter who alone carries the degree, and with three, five or nine alternatives the multiplication gives rules with any degrees that sum to one *(proved there; the scope is continuous rules, and rules with independence of irrelevant alternatives are not helped by the multiplication)*. This is one more set of constraints under which the same list is met ([[four-algebras]]).

## What remains open

The conjecture of [[shape-of-a-distinction]], that the social choice impossibility results are instances of the same obstruction as contextuality and incompleteness, now reads differently. They belong in one hierarchy, and what separates them is stated: Arrow's theorem is one symmetry away from contextuality, and the Liar and the Condorcet cycle are one loop with holonomies of different order. What is not in hand:

- a statement beyond single loops. The contexts of Arrow's scenario are triples, and they do not form one loop. Whether the four levels reduce to loops is open;
- a cohomology for the Condorcet cycle on the line, whose holonomy is a set of moves and not a single element;
- whether contextuality that survives every cover exists in these settings. If it does, it is of another kind than symmetry breaking;
- the relation between the two directions of the problem, across alternatives (independence of irrelevant alternatives) and across electorates (consistency);
- the rational diagonal for four or more outcomes, and randomised strategists.

## Status of the claims

Cited as theorems: Arrow; Gibbard-Satterthwaite; Gibbard's theorems of 1973 and 1978; Young and Levenglick; Lawvere; Vorob'ev; Tanaka's equivalence of Arrow and Brouwer; Baryshnikov's homological proof; the orientability formulation of Arrow's theorem by Livson, Pritam and Prokopenko; the non-computability of best responses for players modelled as Turing machines; the description of models of cycle scenarios by Kharoof, Okay and Ipek; Adams' theorem.

Proved in the companion repository, with the checks named there: that the empirical models of Arrow's scenario are the mixtures of dictatorships; the placement of the theorems in four levels; the three value spaces of a Condorcet cycle, its integer winding number and the seam of the Klein bottle; the loop frame with its three cases of holonomy and the reduction mod 2; the dichotomy between dictatorship and non-computable best replies, and the cases of the rational version; Arrow's theorem as a degree for three alternatives; the statements on continuous rules and the sphere of ballots. None of these was re-checked for this note. They are reported from the repository's notes, drafts and roadmap.

Interpretation, and to be held as such: the parallel between the dimension-three threshold in contextuality and the three-alternative threshold in social choice; the reading of Arrow as a static and Gibbard as a dynamic diagonal; the three placements of the symmetry; that the loop frame answers the question of a common frame; the prescriptive reading of the constructive consequence; and the whole of the section on the other notes.

## References

Papers cited only through the companion repository are listed there in full.

**Social choice**

- Arrow, K. J. (1963). *Social Choice and Individual Values*, 2nd ed. Yale University Press.
- Baryshnikov, Y. (1993). Unifying impossibility theorems: a topological approach. *Advances in Applied Mathematics* 14, 404-415.
- Gibbard, A. (1973). Manipulation of voting schemes: a general result. *Econometrica* 41(4), 587-601.
- Gibbard, A. (1977). Manipulation of schemes that mix voting with chance. *Econometrica* 45(3), 665-681.
- Gibbard, A. (1978). Straightforwardness of game forms with lotteries as outcomes. *Econometrica* 46, 595-614.
- Satterthwaite, M. A. (1975). Strategy-proofness and Arrow's conditions. *Journal of Economic Theory* 10(2), 187-217.
- Tanaka, Y. (2005/2008). On the equivalence of Arrow's impossibility theorem and the Brouwer fixed point theorem. (Several related papers; see also *Applied Mathematics and Computation*.)
- Abramsky, S. (2014). Arrow's theorem by arrow theory. arXiv:1401.4585.
- Livson, O. and Prokopenko, M. (2025). Comparing and contrasting Arrow's impossibility theorem and Gödel's incompleteness theorem. arXiv:2504.06589.
- Livson, O. and Prokopenko, M. (2025). Arrow's impossibility theorem as a generalisation of Condorcet's paradox. arXiv:2510.09076.
- Livson, O., Pritam, S. and Prokopenko, M. (2026). The non-orientable topology of Condorcet's paradox. arXiv:2601.07283.
- Mihara, H. R. (1997). Arrow's theorem and Turing computability. *Economic Theory* 10, 257-276.
- Young, H. P. and Levenglick, A. (1978). A consistent extension of Condorcet's election principle. *SIAM Journal on Applied Mathematics* 35, 285-300.

**Strategy and computability**

- Binmore, K. (1987). Modeling rational players, part I. *Economics and Philosophy* 3, 179-214.
- Anderlini, L. (1990). Some notes on Church's thesis and the theory of games. *Theory and Decision* 29, 19-52.
- Canning, D. (1992). Rationality, computability, and Nash equilibrium. *Econometrica* 60, 877-888.
- Nachbar, J. H. and Zame, W. R. (1996). Non-computable strategies and discounted repeated games. *Economic Theory* 8, 103-122.

**Contextuality and self-reference**

- Abramsky, S. and Brandenburger, A. (2011). The sheaf-theoretic structure of non-locality and contextuality. *New Journal of Physics* 13(11), 113036.
- Abramsky, S. and Zvesper, J. (2012). From Lawvere to Brandenburger-Keisler: interactive forms of diagonalization and self-reference. arXiv:1006.0992.
- Kharoof, A., Okay, C. and Ipek, S. (2024). Extremal simplicial distributions on cycle scenarios with arbitrary outcomes. arXiv:2406.19961.
- Kishida, K. (2023). Gödel, Escher, Bell: contextual semantics of logical paradoxes. In A. Palmigiano and M. Sadrzadeh (eds.), *Samson Abramsky on Logic and Structure in Computer Science and Beyond*, Springer, 531-572.
- Lawvere, F. W. (1969). Diagonal arguments and Cartesian closed categories. *Lecture Notes in Mathematics* 92, 134-145.
- Vorob'ev, N. N. (1962). Consistent families of measures and their extensions. *Theory of Probability and its Applications* 7, 147-163.
