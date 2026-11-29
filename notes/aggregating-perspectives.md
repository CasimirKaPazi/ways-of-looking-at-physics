---
extracted_from: "[[shape-of-a-distinction]]"
---
# Aggregating perspectives: the social choice connection

If existence requires a reference, then there is no single privileged view from which everything is the case. But then a question follows immediately, and it is not a side issue: given many perspectives, each partial, can their views be combined into one?

This is the ontological question in its practical form, and it happens to be the exact subject of a mature mathematical field. Social choice theory asks whether individual preferences can be aggregated into a collective one without bias or manipulability. Arrow's theorem answers that with three or more alternatives, any aggregation satisfying two mild conditions is a dictatorship. The Gibbard-Satterthwaite theorem gives the corresponding result for voting rules: with three or more alternatives, the only non-manipulable rules are dictatorships. Gibbard's later results extend this to game forms and to rules that use randomisation.

The reason to take this seriously as ontology, rather than as an application, is the *threshold* noted in [[shape-of-a-distinction]]. Two alternatives aggregate cleanly. Three generate the cycle in which A beats B beats C beats A, locally coherent and globally unresolvable. That is the same local-to-global shape as the contextuality obstruction, which likewise switches on at dimension three: pairwise-consistent assignments that admit no global extension. And it is the same shape again as the argument of the linked note: local views each perfectly consistent, no view of the whole. The shape is shared. The kind of obstruction is not the same, and the difference can now be stated exactly.

Most of what follows is worked out in a separate repository, [Impossibility, Self-Reference and Collective Choice](https://github.com/CasimirKaPazi/contextuality-voting-paradox), with proofs, computations on small cases and checks in the Lean proof assistant. This note records where that work stands as far as it bears on [[shape-of-a-distinction]]. Each statement is marked as cited from the literature, proved in that repository, or interpretation. Apart from one paper, everything in that repository is a draft.

## Cited results

Lawvere showed that the diagonal arguments (Cantor, Russell, Gödel, Tarski, the halting problem) are instances of one fixed-point theorem, and Kishida that the paradoxes of circular reference share their topological structure with the quantum paradoxes. Livson and Prokopenko set Arrow's theorem and Gödel's incompleteness side by side. In both, what carries the impossibility is self-referential: profiles that aggregate to complete Condorcet paradoxes on one side, the Gödel sentences on the other. Their own conclusion is that the mechanisms differ in subtle ways. With Pritam they show that the contradiction in Condorcet's paradox corresponds to the non-orientability of a surface, a Klein bottle or a projective plane.

Abramsky gave a categorical account of Arrow's theorem in which independence of irrelevant alternatives is exactly the statement that the social welfare function is a natural transformation. His own assessment is cautious: the point of contact is that this independence plays the role that independence assumptions play in quantum foundations.

## Arrow's theorem is symmetry breaking, one step from contextuality

A reduction of Arrow's theorem to the contextuality obstruction was missing. The result found is that Arrow's theorem is not a case of contextuality, and that what separates the two is exactly a symmetry ([Contextuality and Symmetry](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/contextuality-and-symmetry.md); draft [Four Levels of Obstruction in Social Choice](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/papers/drafts/levels-of-obstruction.md)).

Write aggregation as a scenario in the sheaf-theoretic sense. There is a variable for each pair of alternatives together with each pattern of how the voters rank that pair: the social decision on the pair when the voters stand that way. A context is a profile. Requiring a variable to have one value whatever profile it appears in is independence of irrelevant alternatives. So in this scenario, independence of irrelevant alternatives is non-contextuality.

The global solutions of the scenario are the dictatorships, which is Arrow's theorem. The lottery-valued rules that agree wherever two profiles share a variable are exactly the mixtures of dictatorships, for any number of alternatives and voters *(proved there and checked in Lean)*. So the scenario is not contextual. Its hidden variable is the dictator. What fails is something else: no global solution treats the voters alike. If only objects that are symmetric under permutations of the voters are allowed, random dictatorship is the one model left, and it is strongly contextual. Its hidden variable is the symmetry break.

This gives four levels in place of the three of sheaf-theoretic contextuality:

1. no locally consistent model at all;
2. locally consistent models and no global solution, which is contextuality;
3. global solutions, none of them symmetric, which is symmetry breaking;
4. a symmetric global solution.

Arrow's theorem and the Gibbard-Satterthwaite theorem sit at the third level, and dividing by the voters' permutations moves them to the second. For loops of contexts the step also runs the other way ([Covers and Division](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/covers-and-division.md)): every model of a loop with finite value sets comes from a consistent assignment on the loop run several times. On a loop, a contextual model is a consistent history over several rounds in which the rounds have been identified as one.

## Two kinds of loop

A Condorcet cycle and the Liar are both loops that fail to close, in different ways ([Two Kinds of Loop](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/two-kinds-of-loop.md)). Place the alternatives of a cycle on a line. On a bounded line no model exists: whatever is on top would need something above it. On a circle the cycle is simply consistent. Only on an unbounded line is it contextual. Its obstruction is a winding number: going once around, one returns one level higher. It counts in integers, where the Liar counts mod 2.

Both fit one frame ([Loops of Relations](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/loops-of-relations.md)). Take a loop of contexts, each allowing a relation between two neighbouring variables. Composing the relations once around gives the monodromy, and the global assignments are its fixed points. If the relations are moves by elements of a group that acts freely, going around multiplies them to one element, the holonomy. With the identity as holonomy there is an assignment. With a holonomy of finite order k there is none, but there is one on the loop run k times. With infinite order there is none on any finite cover *(proved there and checked in Lean)*. The Liar is the case of order two, with negation as the move. The Condorcet cycle is the case of infinite order, with a step down an unbounded order as the move. Reduction mod 2 turns the second into the first.

An obstruction can be absent in three ways: there is no loop, the loop closes when run several times, or a value is added that the holonomy leaves fixed. The truth-value gap is fixed by negation, the centre of a disc by rotation, the uniform lottery by renaming the alternatives.

## Strategy

Gibbard's theorem is the one that matters most for the ontological reading, because it is about *manipulation*, about a system whose participants can anticipate and exploit its own operation. *Reading:* Arrow is a static diagonal, yielding a contradiction, and Gibbard a dynamic one, yielding a halting-type problem. The exact statement (draft [Walls and Strategy](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/papers/drafts/walls-and-strategy.md)): every game form with at least three outcomes is either dictatorial or leaves some player, at some preference, without any program that always computes a best reply against programs that read its code *(checked in Lean from Gibbard's definitions; the diagonal step is in substance Canning's)*. With lotteries as outcomes, a non-dictatorial procedure either keeps this barrier or is inefficient before the draw.

## Where the symmetry goes

*Reading, from [Where the Symmetry Goes](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/where-the-symmetry-goes.md).* The profile of a Condorcet cycle has a symmetry without a fixed point: renaming the alternatives cyclically exchanges the ballots among the voters. A ranking has no symmetry at all. Aggregation into a ranking therefore has to put that symmetry somewhere, and there are three places. It can stay in the output, as a paradox: the cycle itself. It can go into the rule, as a dictator, a tie-breaker or an agenda. Or it can go into a fixed point that is not a single alternative, a lottery.

One exact form of this is a degree ([The Global Form](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/notes/global-form.md)). For three alternatives the six rankings form a hexagon, and each voter has a degree: how often the social ranking winds around the hexagon while that voter goes around once. Unanimity makes the degrees sum to one, and independence of irrelevant alternatives makes each of them −1, 0 or 1. If the voters are treated alike, all n degrees are equal and n times the degree must be one, which has no solution in integers. The three placements are the three ways out: give up equal treatment (a dictator), give up the integers (a lottery), or give up the circle, so that the output can be a cycle or a tie *(proved there for three alternatives and checked in Lean; that these are the three placements is interpretation)*.

## The constructive consequence

All of the above characterises what fails. If impossibility is an obstruction of this kind, then mechanisms that avoid closure (that do not attempt a total function from profiles to outcomes) are not covered by the theorems. This is the point at which the ontology becomes prescriptive: the escape from incompleteness is not a cleverer complete system but an open-ended process.

Randomness enters in a specific role. A random fallback is a point no participant can steer, so nobody needs to simulate anyone in order to face it. It cuts the strategic regress rather than resolving it. The price is efficiency before the draw, and deliberation is what wins that efficiency back while carrying the regress. CORE, a consensus mechanism developed in the same repository ([CORE](https://github.com/CasimirKaPazi/contextuality-voting-paradox/blob/main/papers/CORE.md)), is a proposal of this kind: it declines to be a total function, keeps deliberation open, and answers with a random fallback the cases that cannot be resolved from within.

## Where this meets the other notes

*This section is interpretation.*

The two responses to failed gluing in [[forgetting-and-gluing]] are a break, where one view is taken and the others dropped, and a descent, where each view forgets until what remains fits. A dictator is a break. Random dictatorship is a break made by chance, and its draw is the hidden variable of the model. The four levels add that a break is needed only where the perspectives are required to be treated alike: with the perspectives named, the scenario has global solutions.

On a loop, a contextual model is consistent once the rounds are told apart. The paradox is not in the data. It is in identifying the passes as one, and carried through time it has a definite state at every moment. This fits the account of time in [[shape-of-a-distinction]], where a conflict is resolved in a wider view that is again a perspective.

[[fixed-points-from-inside]] takes the loop frame over to a flow around a point of rest: for moves along the flow, the assignment that a cycle lacks sits at the point the flow cannot reach.

## What remains open

The conjecture of [[shape-of-a-distinction]], that the social choice impossibility results are instances of the same obstruction as contextuality and incompleteness, now reads differently. They belong in one hierarchy, and what separates them is stated: Arrow's theorem is one symmetry away from contextuality, and the Liar and the Condorcet cycle are one loop with holonomies of different order. What is not in hand:

- a statement beyond single loops. The contexts of Arrow's scenario are triples, and they do not form one loop;
- whether contextuality that survives every cover exists in these settings. If it does, it is of another kind than symmetry breaking;
- the relation between the two directions of the problem, across alternatives (independence of irrelevant alternatives) and across electorates (consistency).

## Status of the claims

The results marked as proved are reported from the notes, drafts and roadmap of the companion repository and were not re-checked for this note. Interpretation, and to be held as such: the parallel between the dimension-three threshold in contextuality and the three-alternative threshold in social choice; the reading of Arrow as a static and Gibbard as a dynamic diagonal; the three placements of the symmetry; the prescriptive reading of the constructive consequence; and the section on the other notes.

## References

Papers cited only through the companion repository are listed there.

- Abramsky, S. (2014). Arrow's theorem by arrow theory. arXiv:1401.4585.
- Arrow, K. J. (1963). *Social Choice and Individual Values*, 2nd ed. Yale University Press.
- Canning, D. (1992). Rationality, computability, and Nash equilibrium. *Econometrica* 60, 877-888.
- Gibbard, A. (1973). Manipulation of voting schemes: a general result. *Econometrica* 41(4), 587-601.
- Gibbard, A. (1978). Straightforwardness of game forms with lotteries as outcomes. *Econometrica* 46, 595-614.
- Kishida, K. (2023). Gödel, Escher, Bell: contextual semantics of logical paradoxes. In A. Palmigiano and M. Sadrzadeh (eds.), *Samson Abramsky on Logic and Structure in Computer Science and Beyond*, Springer, 531-572.
- Lawvere, F. W. (1969). Diagonal arguments and Cartesian closed categories. *Lecture Notes in Mathematics* 92, 134-145.
- Livson, O. and Prokopenko, M. (2025). Comparing and contrasting Arrow's impossibility theorem and Gödel's incompleteness theorem. arXiv:2504.06589.
- Livson, O., Pritam, S. and Prokopenko, M. (2026). The non-orientable topology of Condorcet's paradox. arXiv:2601.07283.
- Satterthwaite, M. A. (1975). Strategy-proofness and Arrow's conditions. *Journal of Economic Theory* 10(2), 187-217.
