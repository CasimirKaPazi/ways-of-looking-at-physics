# Forgetting and Gluing

*Working note, November 2026. It collects literature on two operations between perspectives, forgetting and gluing, on the order that forgetting defines, and on recovery, with the weight on physics. It continues [[shape-of-a-distinction]], which treats the failure of gluing (contextuality, the diagonal arguments) and does not treat the order. Statements are marked as theorem, reading, sketch or open. Sources marked † are cited from memory. All others were looked up, but only their abstracts or short excerpts were read.*

## 1. Status

This note is one way of looking. It keeps the pattern that several fields share and drops what makes them different, so it is itself a coarsening in the sense it describes. It is a common shape noticed in several places and is not offered as their common ground.

## 2. Two operations

Take perspectives in the sense of [[shape-of-a-distinction]]: each is consistent because it has an outside. Two things can be done with them.

- **Forgetting.** Passing from a perspective to a coarser one: marginalising, pooling, adding noise, restricting to a subsystem or a subalgebra, lowering the resolution. This is always possible.
- **Gluing.** Finding one perspective from which several given ones all arise by forgetting. This can fail.

The asymmetry between the two is the content of this note. Any family of perspectives has a common coarsening, which may hold little and at the bottom holds nothing: no distinction, pure symmetry. A common refinement, one view that contains all of them as they are, need not exist.

When gluing fails there are two responses. One is a **break**: one perspective is taken and the others are dropped, as in a measurement that selects a context. The other is a **descent**: each perspective forgets until what remains fits together. What is called objective, the part that translates between perspectives, is a common coarsening in this sense. *(Reading.)*

Both responses appear in CORE, a consensus mechanism developed by Hiveism ([repository](https://github.com/CasimirKaPazi/contextuality-voting-paradox)). Its fallback enacts one participant's view, chosen by chance. Agreement is reached to the extent that participants hold their positions less tightly. The mechanism prescribes neither. That work is not used below. [[aggregating-perspectives]] reports where the social choice side stands.

## 3. The order that forgetting defines

"A can be obtained from B by forgetting" is an order between perspectives. It has been found several times, and each time it comes with a duality: a construction exists exactly when no test in some class tells the two sides apart.

**Classical.** *(Theorems.)*

- Blackwell (1953): one experiment can be produced from another by adding noise exactly when the other is at least as useful in every decision problem.
- Strassen (1965): one distribution arises from another by pooling mass at its centres exactly when every concave test prefers it.
- Majorization (Hardy, Littlewood and Pólya †) is the finite case.

**Quantum.** *(Theorems.)*

- Buscemi (2012) extends Blackwell's theorem to families of density operators.
- Nielsen (1999) †: an entangled pure state can be turned into another by local operations and classical communication exactly when their Schmidt coefficients are related by majorization.
- Horodecki and Oppenheim (2013) †, Brandão and others (2015) †: thermal operations are governed by a variant of majorization, and a family of "second laws" follows.
- Buscemi (2015) derives second-law-like statements directly from the theory of statistical comparison.
- Petz (1986) †: sufficiency of a subalgebra of a von Neumann algebra, with a recovery map. This is the form the order takes in the setting of local algebras.

**What this adds to [[shape-of-a-distinction]].** *(Reading.)*

- That note says a perspective relates to everything by degree, and that a structure which recedes below the resolving boundary becomes potential, not fainter. The order is a precise form of "by degree": it compares perspectives by what one can recover from the other, with no reference to an underlying exact state.
- The second law is this order. "A can become B" is the primary statement, and entropy is one number that respects it.
- Restricting a state to a region is forgetting, and relative entropy does not increase under it (Uhlmann †). In type III₁ local algebras there are no pure normal states, so every local perspective is already a coarsening of something and there is no finest one. The order has a bottom and no top.
- Renormalization is forgetting along scale. The c-theorem (Zamolodchikov †) and its entropic form (Casini and Huerta †) give quantities that only decrease along the flow. Whether the flow is an instance of the order in the strict sense is not settled here (gap 5).

## 4. Where gluing fails in physics

- **Contextuality.** Abramsky and Brandenburger (2011): measurement contexts whose data agree on overlaps and have no joint distribution. Bell inequalities are the tests that detect the failure (Fine 1982 †). *(Theorem.)*
- **Only around cycles.** Vorob'ev (1962): if the contexts overlap without cycles, a joint distribution always exists. *(Theorem.)*
- **Disagreement.** Abramsky and Carù (2019) show that non-locality and contextuality are equivalent to a general notion of disagreement between information sources, formulated in valuation algebras. A valuation algebra has two operations, projection and combination, which correspond to the forgetting and gluing of Section 2. The framework is not tied to probability. *(Theorem; the correspondence with Section 2 is a reading.)*
- **Paradox.** Abramsky, Barbosa, Kishida, Lal and Mansfield (2015): contradictory cycles of reference have the same form of local consistency and global inconsistency, and an important class of contextuality proofs is witnessed by cohomology. *(Theorem.)*
- **Quantum marginal problem** (Klyachko 2006 †): which states of the parts fit one state of the whole. Monogamy of entanglement is a failure of gluing. *(Theorems.)*
- **Incompatible measurements.** Two measurements with no joint measurement have no common refinement. Buscemi, Kobayashi, Minagawa, Perinotti and Tosini (2023) arrange the notions of incompatibility into a strict hierarchy of resource theories. Here the obstruction is itself what the order ranks. *(Theorem.)*

## 5. Agreement

[[shape-of-a-distinction]] says the objective is what perspectives can agree on. There is a literature that treats this as a physical statement. Its results differ, and the differences lie in what the observers are taken to know.

- Aumann (1976): two observers with a common prior cannot have common knowledge that their probabilities for an event differ.
- Contreras-Tejada, Scarpa, Kubicki, Brandenburger and La Mura (2021): the theorem extends to observers of quantum systems, while some post-quantum no-signalling boxes allow agreeing to disagree. They propose the impossibility of agreeing to disagree as a principle that physical theories should satisfy. Their setting is one of correlations between inputs and outputs, with common certainty in the place of common knowledge.
- García Díaz, Brandenburger and Scarpa (2025): for two observers who measure locally, agreement holds when their measurements commute with each other and with the property in question. When one observer's measurement does not commute with the property, common certainty of disagreement can occur within quantum mechanics. The mechanism is coherence between branches that one observer's measurement distinguishes and the other's does not. Storing the outcomes in a classical record removes it and restores agreement.
- Leifer and Duarte (2026): with knowledge modelled classically, as in Aumann, and probabilities replaced by quantum states or by the states of a generalised probability theory, agreeing to disagree is excluded in all of them. The result follows from the rule of conditioning: it holds whenever conditioning satisfies a generalised law of total probability. They conclude that agreement cannot serve as a principle that separates quantum theory from other theories, and they attribute the difference from the 2021 result to its weaker notion of certainty and its setting of correlations.
- Zurek's quantum Darwinism †: what many observers can find out independently is the information that the environment records redundantly, which is coarse.

*Reading.* Quantum theory is contextual, so its perspectives do not glue. What the three recent results agree on is where agreement is guaranteed: on what has been made common, by commuting measurements or by a classical record. A record is a forgetting, since it drops the coherence. So observers cannot stably disagree about a common coarsening, and beyond it disagreement is possible even with full mutual certainty. The two facts together describe a theory in which no view of the whole exists and a common coarsening always does.

## 6. Recovery: the limit seen from below

The order says what forgetting loses. Error correction asks the converse: for which part of a perspective does a given forgetting lose nothing, so that it can be undone? The author's suggestion is that optimal error correction is the same limit seen from below, at the point where recovery is just still possible. The literature supports this at several places.

- **Recovery is the equality case of the order.** Relative entropy cannot increase under a channel. Petz showed that it stays equal exactly when a recovery map restores both states. Junge, Renner, Sutter, Wilde and Winter (2018) strengthen the inequality with a remainder term: the smaller the loss of relative entropy, the better some recovery map restores the state. Reversible forgetting is therefore the edge of the order, and near the edge recovery is approximate by a controlled amount. *(Theorems.)*
- **What can be recovered is what nothing else has learned.** A noise can be corrected on a code exactly when the environment of the noise ends up with no information about what was encoded (Knill and Laflamme 1997 †; as an information-disturbance trade-off in Kretschmann, Schlingemann and Werner 2006; in approximate form Bény and Oreshkov 2010 †). This is the equality of the two sides' ignorance from Section 7, used as a condition. *(Theorems.)*
- **The parts hold nothing and the whole holds everything.** In a code that survives the loss of any few parts, those few parts carry no information about the encoded content (quantum secret sharing, Cleve, Gottesman and Lo 1999 †). The same content can be recovered from several different sets of parts, and no set is the place where it sits. Two disjoint sets can never both recover it, since that would clone it. *(Theorems.)* A code is in this sense a region where gluing succeeds redundantly, bounded by the monogamy that makes gluing fail elsewhere. *(Reading.)*
- **Bounds and their saturation.** The quantum Singleton bound † limits how much can be protected against how much loss. Codes that meet it are exceptional objects. Perfect tensors, which meet such a bound in every direction, are the building blocks of the holographic codes of Pastawski, Yoshida, Harlow and Preskill (2015) †. *(Theorems; that saturation is "the limit seen from below" is the reading proposed here.)*
- **Holography.** Almheiri, Dong and Harlow (2015) connect the emergence of bulk locality in the correspondence between anti-de Sitter space and conformal field theory (AdS/CFT) with quantum error correction: locality in the bulk is a statement about certain subspaces of boundary states, and position in the radial direction and the entropy bound have readings in the language of codes. The version that fits best is error correction for operator algebras. *(Proposal within an established duality.)* This is a worked instance of the statement that a boundary carries what can be known of what it encloses, with the addition that it carries it redundantly.
- **Symmetry against exactness.** By the Eastin-Knill theorem †, a code on finitely many finite systems that corrects the loss of each part cannot be covariant under a continuous symmetry. Faist, Nezami, Albert, Salton, Pastawski, Hayden and Preskill (2020) make this quantitative: with a continuous symmetry, the recovery error after losing one part has a lower bound, which goes to zero as the number of parts or their size grows. *(Theorems.)* Exact distinction and continuous symmetry exclude each other at finite size, and exactness is approached only in a limit. This is a waypoint for "nothing is exact" in [[shape-of-a-distinction]]. *(Reading.)*

**A lead towards the algebras.** *(Sketch.)* Where classical error correction is exactly optimal, the list of solutions is short and exceptional. The non-trivial perfect codes are the Hamming codes and the two Golay codes (Tietäväinen 1973 †). The densest sphere packings are known in dimensions 8 and 24, where they are the E₈ lattice and the Leech lattice (Viazovska 2017 †; Cohn, Kumar, Miller, Radchenko and Viazovska 2017 †). The 240 shortest vectors of E₈ are the units of the integral octonions, treated in [[units-of-the-octonions]], and the Leech lattice is built from the Golay code. Packing is the continuous form of the question how many perspectives can be told apart. So the structures that are met elsewhere in these notes as what is stable among relations also appear as limiting cases of recovery. Whether this is one selection seen twice has not been examined (gap 7).

## 7. Entropy belongs to a perspective

- For any unknown X and any partial information Z about it: H(X) = I(X; Z) + H(X | Z). A break moves part of the total from unrevealed to revealed. Seen from before, randomness is created. Seen from after, a distinction now exists. *(Identity.)*
- For a pure whole divided in two, the entropies of the two parts are equal, and the whole has entropy zero. What one side does not know of the whole is exactly what the other side does not know. This is the formal counterpart of the statement that a perspective exists by its lack of knowledge. *(Theorem.)*
- Fritz and Chaves (2013): Shannon inequalities on the marginals are necessary for a joint distribution and not sufficient. Entropy sees a shadow of the gluing condition, as it sees a shadow of the order. *(Theorem.)*

Two statements can seem to conflict: that entropy rises with each symmetry break, and that forgetting raises entropy. They describe the two sides of the first identity. *(Reading.)*

## 8. The picture in one table

| | Classical | Quantum | In [[shape-of-a-distinction]] |
|---|---|---|---|
| Forgetting | noise, pooling, marginals | partial trace, restriction to a subalgebra, coarse-graining | a structure receding below resolution |
| The order | Blackwell, Strassen, majorization | Buscemi, Nielsen †, thermal operations † | relating "by degree" |
| Recovery | sufficient statistics, codes, packings | Petz map, error-correcting codes, holographic codes | a boundary carrying what it encloses |
| Gluing fails | marginal problem with cycles | contextuality, monogamy, incompatibility | a boundary asked to have no outside |
| Break | one outcome | measurement in one context | choosing a direction |
| Descent | common marginal | redundant records, compatible coarse observables | what translates between perspectives |
| Bottom | no information | maximally mixed, trivial algebra | no distinction |

## 9. Gaps

1. **No single statement.** The order, the gluing obstruction and the diagonal are joined pairwise. Obstruction and diagonal: Abramsky and others (2015), Kishida (2023) †, and for single loops of contexts the frame reported in [[aggregating-perspectives]], in which the Liar and the majority cycle are one loop with holonomies of different order. Order and obstruction: the incompatibility hierarchy, and contextuality as a resource (Abramsky, Barbosa and Mansfield 2017; Abramsky, Barbosa, Karvonen and Mansfield 2019 †). Order and diagonal: nothing found. Whether a single statement should be expected is itself unclear, since it would be a common refinement of three frames.
2. **The order assumes convexity.** Blackwell, Strassen and majorization are stated for probabilities and states. Valuation algebras give forgetting and gluing without that assumption. An order of comparable strength without it was not found.
3. **Two arrows.** [[shape-of-a-distinction]] reads time as incompleteness that regenerates, and takes modular flow as its formal waypoint. The order gives a different arrow, the second law. Modular flow is reversible and the order is not. How the two relate is open. Three leads. The recovery maps of Section 6 are built from modular theory, and the universal recovery map of Junge and others is an average of Petz maps rotated along the modular flow †. A 2026 preprint, "Subsystem Flow: Quantum Error Correction, Petz Recovery, and Ergodic Inclusions" (arXiv:2611.15887), appears to treat recovery and flows of subalgebras together; only a fragment of its appendix was seen. And in the theorems used in [[inner-time]], one algebra lies inside another, which is a forgetting, and the flow of the larger carries the smaller into itself in one direction only. The two reversible flows then generate a translation whose generator is positive. A one-way relation between two reversible flows is there the source of a direction.
4. **The threshold of three.** [[shape-of-a-distinction]] asks whether the threshold at three in contextuality and in majority cycles is structural. Vorob'ev's theorem gives a lead: gluing fails only around a cycle of contexts, and the shortest cycle of pairwise contexts has three members. This covers the Condorcet cycle and Specker's triangle †. It does not by itself explain the dimension three in Gleason and Kochen-Specker.
5. **Scale.** Whether renormalization flow is an instance of the order, with a duality of its own, is not established here.
6. **Which notion of agreement.** The agreement results of Section 5 differ because they model what observers know in different ways: common knowledge on a classical model of knowledge, or common certainty in a setting of correlations or of local measurements. Which of these fits a perspective in the sense of these notes is open. For the 2026 paper a summary of the full text was read, for the others only the abstracts.
7. **Contact with the division algebras.** Nothing found connects the order itself to the selection of the four algebras. The lead at the end of Section 6 connects them through recovery: optimal codes and packings single out E₈ and the Leech lattice. It is a coincidence of lists until an argument shows why the constraints of optimal recovery and the constraints behind the four algebras select the same objects. The quantum side has no counterpart yet: no relation was found between optimal quantum codes and the algebras.
8. **Optimality.** "Just still possible" has at least three formal meanings in Section 6: equality in the monotonicity of relative entropy, saturation of a bound such as the Singleton bound, and a vanishing lower bound in a limit of large size. They were not compared.
9. **The inside.** The formal picture contains relations between perspectives. What a perspective is from within is not in it.

## References

Verified by search (abstracts or short excerpts only):

- Abramsky, S. and Brandenburger, A. (2011). The sheaf-theoretic structure of non-locality and contextuality. *New Journal of Physics* 13, 113036.
- Abramsky, S. (2014). Arrow's theorem by arrow theory. arXiv:1401.4585.
- Abramsky, S., Barbosa, R. S., Kishida, K., Lal, R. and Mansfield, S. (2015). Contextuality, cohomology and paradox. *CSL 2015*, LIPIcs, 211-228. arXiv:1502.03097.
- Abramsky, S., Barbosa, R. S. and Mansfield, S. (2017). Contextual fraction as a measure of contextuality. *Physical Review Letters* 119, 050504.
- Abramsky, S. and Carù, G. (2019). Non-locality, contextuality and valuation algebras: a general theory of disagreement. *Philosophical Transactions of the Royal Society A* 377, 20190036. arXiv:1911.03521.
- Almheiri, A., Dong, X. and Harlow, D. (2015). Bulk locality and quantum error correction in AdS/CFT. *Journal of High Energy Physics* 2015(4), 163. arXiv:1411.7041.
- Aumann, R. J. (1976). Agreeing to disagree. *Annals of Statistics* 4, 1236-1239.
- Blackwell, D. (1953). Equivalent comparisons of experiments. *Annals of Mathematical Statistics* 24, 265-272.
- Buscemi, F. (2012). Comparison of quantum statistical models: equivalent conditions for sufficiency. *Communications in Mathematical Physics* 310, 625-647. arXiv:1004.3794.
- Buscemi, F. (2015). Fully quantum second-law-like statements from the theory of statistical comparisons. arXiv:1505.00535.
- Buscemi, F., Kobayashi, K., Minagawa, S., Perinotti, P. and Tosini, A. (2023). Unifying different notions of quantum incompatibility into a strict hierarchy of resource theories of communication. *Quantum* 7, 1035. arXiv:2211.09226.
- Carlen, E. A. and Vershynina, A. (2017). Recovery map stability for the data processing inequality. arXiv:1710.02409. (Source for the statement of Petz's equality condition.)
- Contreras-Tejada, P., Scarpa, G., Kubicki, A. M., Brandenburger, A. and La Mura, P. (2021). Observers of quantum systems cannot agree to disagree. *Nature Communications* 12, 7021. arXiv:2102.08966.
- Faist, P., Nezami, S., Albert, V. V., Salton, G., Pastawski, F., Hayden, P. and Preskill, J. (2020). Continuous symmetries and approximate quantum error correction. *Physical Review X* 10, 041018. arXiv:1902.07714.
- Fritz, T. and Chaves, R. (2013). Entropic inequalities and marginal problems. *IEEE Transactions on Information Theory* 59, 803-817. arXiv:1112.4788.
- García Díaz, M., Brandenburger, A. and Scarpa, G. (2025). The quantum agreement theorem. arXiv:2511.21258.
- Junge, M., Renner, R., Sutter, D., Wilde, M. M. and Winter, A. (2018). Universal recovery maps and approximate sufficiency of quantum relative entropy. *Annales Henri Poincaré* 19, 2955-2978. arXiv:1509.07127.
- Kretschmann, D., Schlingemann, D. and Werner, R. F. (2006). The information-disturbance tradeoff and the continuity of Stinespring's representation. arXiv:quant-ph/0605009.
- Leifer, M. and Duarte, C. (2026). Generalising Aumann's agreement theorem. *Quantum* 10, 2210. arXiv:2202.02156.
- Strassen, V. (1965). The existence of probability measures with given marginals. *Annals of Mathematical Statistics* 36, 423-439.
- Subsystem flow: quantum error correction, Petz recovery, and ergodic inclusions (2026). arXiv:2611.15887. Authors not recorded; only a fragment seen.
- Vorob'ev, N. N. (1962). Consistent families of measures and their extensions. *Theory of Probability and its Applications* 7, 147-163. (Statement taken from a 2021 review of Kochen-Specker contextuality, arXiv:2102.13036.)

Cited from memory, not checked (†):

- Abramsky, S., Barbosa, R. S., Karvonen, M. and Mansfield, S. (2019). A comonadic view of simulation and quantum resources. *LICS 2019*.
- Bény, C. and Oreshkov, O. (2010). General conditions for approximate quantum error correction and near-optimal recovery channels. *Physical Review Letters* 104, 120501.
- Brandão, F., Horodecki, M., Ng, N., Oppenheim, J. and Wehner, S. (2015). The second laws of quantum thermodynamics. *PNAS* 112, 3275-3279.
- Casini, H. and Huerta, M. (2004). A finite entanglement entropy and the c-theorem. *Physics Letters B* 600, 142-150.
- Cleve, R., Gottesman, D. and Lo, H.-K. (1999). How to share a quantum secret. *Physical Review Letters* 83, 648-651.
- Cohn, H., Kumar, A., Miller, S. D., Radchenko, D. and Viazovska, M. (2017). The sphere packing problem in dimension 24. *Annals of Mathematics* 185, 1017-1033.
- Eastin, B. and Knill, E. (2009). Restrictions on transversal encoded quantum gate sets. *Physical Review Letters* 102, 110502.
- Fine, A. (1982). Hidden variables, joint probability, and the Bell inequalities. *Physical Review Letters* 48, 291-295.
- Horodecki, M. and Oppenheim, J. (2013). Fundamental limitations for quantum and nanoscale thermodynamics. *Nature Communications* 4, 2059.
- Kishida, K. (2023). Gödel, Escher, Bell: contextual semantics of logical paradoxes. In *Samson Abramsky on Logic and Structure in Computer Science and Beyond*, Springer.
- Klyachko, A. (2006). Quantum marginal problem and N-representability. *Journal of Physics: Conference Series* 36, 72-86.
- Knill, E. and Laflamme, R. (1997). Theory of quantum error-correcting codes. *Physical Review A* 55, 900-911. (Also the source of the quantum Singleton bound.)
- Nielsen, M. A. (1999). Conditions for a class of entanglement transformations. *Physical Review Letters* 83, 436-439.
- Pastawski, F., Yoshida, B., Harlow, D. and Preskill, J. (2015). Holographic quantum error-correcting codes: toy models for the bulk/boundary correspondence. *Journal of High Energy Physics* 2015(6), 149.
- Petz, D. (1986). Sufficient subalgebras and the relative entropy of states of a von Neumann algebra. *Communications in Mathematical Physics* 105, 123-131.
- Specker, E. (1960). Die Logik nicht gleichzeitig entscheidbarer Aussagen. *Dialectica* 14, 239-246.
- Tietäväinen, A. (1973). On the nonexistence of perfect codes over finite fields. *SIAM Journal on Applied Mathematics* 24, 88-96.
- Uhlmann, A. (1977). Relative entropy and the Wigner-Yanase-Dyson-Lieb concavity in an interpolation theory. *Communications in Mathematical Physics* 54, 21-32.
- Zamolodchikov, A. B. (1986). Irreversibility of the flux of the renormalization group in a 2D field theory. *JETP Letters* 43, 730-732.
- Zurek, W. H. (2009). Quantum Darwinism. *Nature Physics* 5, 181-188.
