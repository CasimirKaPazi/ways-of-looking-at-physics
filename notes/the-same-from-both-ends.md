# The Same from Both Ends

*Working note on a question to the picture of [[hidden-from-below]] and [[a-space-of-ones-own]]: is a neutrino its own antiparticle? What is said about the relations is exact. That they are particles is a guess, here as there.*

## The point

The picture points to yes. The right-handed neutrino is the relation that says that there is a line between us, and nothing else. This relation is the same from both ends. It is also the only one of the sixteen kinds that can have a mass without the Higgs field, and this mass makes it its own antiparticle. What would forbid that is lepton number. Here lepton number is no symmetry, because the two ends would have to disagree about the line.

The picture allows this mass and does not derive it. It also predicts nothing that can be measured soon. If the lightest neutrino has hardly any mass, the experiments that look for it will not be sensitive enough for a long time.

## What an antiparticle is here

Every relation has a clock, the step i along the line at your end. For its antiparticle the clock runs backwards, i becomes −i. Whatever a hidden turn does to a relation, it does the opposite to its antiparticle. So all charges are reversed, and only a relation without any charge can be its own antiparticle.

Of the sixteen kinds one is without any charge. It is the only one that no hidden turn changes *(computed)*. These relations have the form yP, where P is the projection onto the line and y is a step in my space. This is the right-handed neutrino. The four components of y are the two components of its spin, each a complex number.

## A mass that needs no mark

In [[hidden-from-below]] mass is a step along the marked direction φ, which leads out of my space. Is there a mass that does without the mark?

> **Statement.** Without a mark exactly one mass is possible that no hidden turn notices. It belongs to the right-handed neutrino alone and takes yP to yqP, where q is a direction of my space at right angles to the line. Its size and a phase are free.

*Proof.* One of the weak turns reverses everything outside my space and nothing inside it. It does not notice the mass only if the mass ties right-handed to right-handed and left-handed to left-handed. Within such a half every step at my end is also a rotation. No direction in space is preferred, so the mass can be exchanged with these steps. For the energy to come out right it then has to turn the line over. So it ties two relations whose clocks run in opposite directions, and their charges have to cancel. The hypercharges of the right-handed kinds are 0, −2, 4/3 and −2/3, and those of the left-handed kinds are −1 and 1/3. Only 0 cancels with one of them, and that is itself. On yP the mass can be exchanged with all steps in my space, so it acts on y from the right by some q. It turns the line over exactly if q is at right angles to 1 and i. Two dimensions are left for q. ∎ (All masses in the 64 dimensions were also computed, and there are no others.)

With this mass a relation goes over into its own reverse and back, as with the mark it goes over from one half to the other. The energy is E² = p² + m² in both cases. *Reading.* The mark says where you are, and mass along the mark leads there. The other mass needs no such place. A line between two has no direction of its own, so the relation that says there is one can be turned around.

Neither an electron nor a quark can have such a mass, with a mark or without one. With a mark the left-handed neutrino can as well *(computed)*.

## What could forbid it

A mass of this kind mixes a neutrino with an antineutrino. If something told the two apart and stayed the same, it would be excluded. This would be lepton number, or more exactly the number of quarks, a third each, less that of leptons. In the picture it is the turn of the line at your end alone, together with the third that the quarks give back.

This turn is not hidden. If it is done at one end only, the two ends no longer agree about the line, and P changes. That is the condition from which the group of the Standard Model came. **What cuts down the hidden turns to the three known forces is also what allows the neutrino to be its own antiparticle.** If the two ends did not have to agree about anything, all turns would be hidden, and no mass without a mark would be possible *(computed)*.

So nothing in the picture forbids this mass. That it is there is not derived. It fits the way of arguing in the [[outline]], by which what is possible is not left out without a reason.

## What follows

- **Light neutrinos.** The mass m along the mark is tied to the length of the mark, like that of all other particles. The mass M of its own is not, and it can be much larger. Two masses come out then, and their product is m². So the heavier the one, the lighter the other. This would be a reason why the neutrinos we see are so much lighter than everything else. How large M is remains open.
- **The mixing of leptons.** What is its own antiparticle does not tell one end of a relation from the other. In [[direct-or-through-another]] this is the reason why leptons mix strongly.
- **An experiment.** Some nuclei can decay by emitting two electrons and no neutrinos if neutrinos are their own antiparticles, and the decay would prove that they are (Schechter and Valle 1982). It has not been seen. What is measured is a mean of the three masses, weighted with their shares in the electron, in which the parts can also cancel. It is below 28 to 122 meV (KamLAND-Zen 2025). Suppose that ν₃ is the heaviest, which the data prefer, and that the lightest has hardly any mass. Then the value lies between 1.4 and 3.7 meV. The next generation of experiments aims at 9 to 24 meV (Saleh 2025). So not finding the decay will not speak against the picture for some time. It would if the masses turned out to be large enough and the decay still stayed away.

## What this does not settle

- Whether the mass is there, and how large it is. The phases of the neutrinos are open too.
- The number of quarks alone is not protected by a hidden turn either. No mass can change it, because quarks have colour. Whether something else can is not looked at here. Protons are not observed to decay.

## Relation to other work

In the Standard Model with a right-handed neutrino it is well known that its own mass is the only one the forces allow without the Higgs field, and that it makes the other neutrinos light if it is large (Minkowski 1977, and several others soon after). What the picture adds is where this comes from: the shared line picks out this one relation, and the same line excludes the turn that would forbid the mass.

Todorov (2023) obtains the group of the Standard Model as the part of a larger group that leaves the right-handed neutrino in place, which is the condition used here. He also notes that this neutrino and its antiparticle can then mix. Singh's program, which is also built on the octonions, has neutrinos that are their own antiparticles too. It predicts 18 meV for the decay and the opposite order of the masses (Singh 2026).

## What is checked

The script `scripts/the_same_from_both_ends.py` recomputes with whole numbers and fractions which relations no hidden turn changes; all masses that are possible without a mark, with a mark, and if all turns were hidden; what the one mass does; and that the turn of the line at one end is not hidden and would forbid it. The range for the decay is computed from the measured values in Beccaria and others (2026). The script needs only Python and `scripts/hidden_from_below.py` and `scripts/a_space_of_ones_own.py` in the same folder, and it runs in about five seconds. Fourteen errors were put into copies of it on purpose, one at a time, and the checks noticed each of them. There are no proofs in Lean for this note.

## References

*How far each was read is noted. "Not read" means cited for a well-known result.*

- Beccaria, M. and others (2026). Global fit analysis of neutrino oscillations in the JUNO era. [arXiv:2612.18488](https://arxiv.org/abs/2612.18488). Only the table of results was used.
- KamLAND-Zen Collaboration (2025). Search for Majorana neutrinos with the complete KamLAND-Zen dataset. *Physical Review Letters* 135, 262501. [doi:10.1103/jkf6-48j8](https://doi.org/10.1103/jkf6-48j8). Only the abstract was read.
- Minkowski, P. (1977). μ → eγ at a rate of one out of 10⁹ muon decays? *Physics Letters B* 67, 421-428. [doi:10.1016/0370-2693(77)90435-X](https://doi.org/10.1016/0370-2693%2877%2990435-X). Not read.
- Saleh, G. (2025). First results from LEGEND-200 on the search for neutrinoless double beta decay. [arXiv:2509.21166](https://arxiv.org/abs/2509.21166). Only excerpts were read.
- Schechter, J. and Valle, J. W. F. (1982). Neutrinoless double-β decay in SU(2) × U(1) theories. *Physical Review D* 25, 2951-2954. [doi:10.1103/PhysRevD.25.2951](https://doi.org/10.1103/PhysRevD.25.2951). Not read.
- Singh, T. P. (2026). Experimental predictions of the E₈ × ωE₈ octonionic unification program: a falsification-oriented catalogue for quantum foundations, particle physics, gravitation, and cosmology. [arXiv:2604.06288](https://arxiv.org/abs/2604.06288). Only the abstract was read.
- Todorov, I. (2023). Octonion internal space algebra for the Standard Model. *Universe* 9, 222. [doi:10.3390/universe9050222](https://doi.org/10.3390/universe9050222). Only excerpts were read.
