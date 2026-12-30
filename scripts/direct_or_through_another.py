"""
Direct, or through another: checks
==================================

Companion to the note "Direct, or Through Another". Parts 1 to 3 are computed with whole numbers
and fractions, so zero means exactly zero. Part 4 compares with measured values and is rounded.

The tables of the octonions and the exact linear algebra are taken from hidden_from_below.py,
which has to lie in the same folder. Nothing has to be installed. Run it with

    python3 direct_or_through_another.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* An octonion is a list of 8 numbers, the coefficients of 1, i, j, k, l, il, jl, kl.
* I stand at the first end and see i, j, k. The others stand at the second end, each with octonions
  of its own. Of each of them I see the line, i.
* My relation to the other with number n is an 8 x 8 table psi[n]. A hidden turn a at my end
  together with a turn b[n] at the other end changes it by  a psi[n] - psi[n] b[n].
* A map between two others is an 8 x 8 table that keeps the rule of multiplication and leaves the
  line in place.
"""

from cmath import exp, phase, pi
from fractions import Fraction
from itertools import product
from math import degrees, sqrt
import random

import hidden_from_below as octonions
from hidden_from_below import (
    COMPLEX, LEFT, QUATERNIONS, automorphisms_fixing, check, combination, commutator,
    doubled_product, flat, hidden_rotations, identity, is_zero, plus, projection_onto, rank, scaled,
    solutions, times, transposed, unit, units_outside, zero,
)

LINE = COMPLEX                      # 1, i
MY_SPACE = QUATERNIONS              # 1, i, j, k
PARTS = {"both": (0, 1), "mine": (2, 3), "yours": (4, 5), "neither": (6, 7)}
OFF_THE_LINE = units_outside(LINE)


# ---------------------------------------------------------------------------
# Maps between the others
# ---------------------------------------------------------------------------

def map_with_images(image_of_j, image_of_l):
    """
    The map that keeps the rule of multiplication, leaves i in place and takes j and l to the given
    octonions. The images of k, il, jl and kl follow, because these units are products.
    """
    one, i, j, l = unit(0), unit(1), image_of_j, image_of_l
    k = doubled_product(i, j)
    return transposed([one, i, j, k, l] + [doubled_product(x, l) for x in (i, j, k)])


def keeps_the_rule(table):
    """Tests whether the image of a product is the product of the images."""
    image = lambda x: [sum(entry * x[n] for n, entry in enumerate(row)) for row in table]
    return all(image(doubled_product(unit(a), unit(b))) == doubled_product(image(unit(a)), image(unit(b)))
               for a, b in product(range(8), repeat=2))


# Leads from my space on to yours, from there to neither, and back to mine:  j -> l -> jl -> j.
AROUND_THE_LINE = map_with_images(unit(4), unit(6))

# Leaves my space in place and turns what lies outside it by the quaternion (1 + 2i + 2j + 4k) / 5.
TILTED = map_with_images(unit(2), [0] * 4 + [Fraction(n, 5) for n in (1, 2, 2, 4)])


def back(table):
    """The map in the opposite direction. All maps keep lengths, so this is the transposed table."""
    return transposed(table)


def hidden_from_me(number_of_others, maps):
    """
    The dimension of all turns (a, b[0], b[1], ...) that I do not notice:
        a P = P b[n]          for every other, with P the projection onto the line,
        b[end] U = U b[start]  for every map U between two others, given as (start, end, U).
    """
    at_my_end, at_their_end = hidden_rotations(MY_SPACE), hidden_rotations(LINE)
    onto_the_line = projection_onto(LINE)
    nothing = [0] * 64
    columns = []
    for a in at_my_end:
        columns.append(flat(times(a, onto_the_line)) * number_of_others + nothing * len(maps))
    for number, b in product(range(number_of_others), at_their_end):
        column = []
        for n in range(number_of_others):
            column += flat(scaled(-1, times(onto_the_line, b))) if n == number else nothing
        for start, end, table in maps:
            change = zero()
            if number == end:
                change = plus(change, times(b, table))
            if number == start:
                change = plus(change, times(table, b), -1)
            column += flat(change)
        columns.append(column)
    return len(columns) - rank(transposed(columns))


def check_several_others():
    print("\n1. Several others behind one line")
    check("the maps used here keep the rule of multiplication and leave the line in place",
          all(keeps_the_rule(m) and times(m, projection_onto(LINE)) == projection_onto(LINE)
              for m in (AROUND_THE_LINE, TILTED)))
    leads_to = lambda number: {n for n in range(8) if AROUND_THE_LINE[n][number]}
    check("the way around the line leads from mine to yours, to neither and back to mine in three steps",
          times(AROUND_THE_LINE, times(AROUND_THE_LINE, AROUND_THE_LINE)) == identity()
          and all(leads_to(number) <= set(PARTS[after]) for before, after in
                  (("mine", "yours"), ("yours", "neither"), ("neither", "mine")) for number in PARTS[before]))
    check("one, two or three others who do not know each other: 12, 20, 28 dimensions are hidden from "
          "me, a colour for each", [hidden_from_me(n, []) for n in (1, 2, 3)] == [12, 20, 28])

    first, second = TILTED, times(AROUND_THE_LINE, TILTED)
    closing = back(times(second, first))
    ring = lambda last: [(0, 1, first), (1, 2, second), (2, 0, last)]
    check("three others who know each other, and the loop leads back: 12 dimensions, one colour",
          hidden_from_me(3, ring(closing)) == 12)
    missing = times(TILTED, times(AROUND_THE_LINE, times(TILTED, AROUND_THE_LINE)))
    dimension = hidden_from_me(3, ring(times(missing, closing)))
    check(f"if the loop leads elsewhere, part of colour is lost ({dimension} dimensions in the example)",
          dimension < 12)

    # Which maps can a loop make without any loss? Those that commute with all turns of colour.
    colour = automorphisms_fixing(LINE)
    restricted = [[[turn[r][c] for c in OFF_THE_LINE] for r in OFF_THE_LINE] for turn in colour]
    equations = []
    for turn in restricted:                             # X turn - turn X = 0 for a 6 x 6 table X
        for r, c in product(range(6), repeat=2):
            row = [0] * 36
            for n in range(6):
                row[6 * r + n] += turn[n][c]
                row[6 * n + c] -= turn[r][n]
            equations.append(row)
    check("off the line only multiplication by a number of the line commutes with all turns of colour",
          36 - rank(equations) == 2
          and all(is_zero(commutator(turn, times(LEFT[1], plus(identity(), projection_onto(LINE), -1))))
                  for turn in colour))
    # Let e be a number of the line of length one. For x and y in different spaces, off the line,
    # (e x)(e y) = e^-2 (x y). It should be e (x y), so e^3 = 1: a third of a turn, or none.
    e = [Fraction(3, 5), Fraction(4, 5)] + [0] * 6
    e_back = octonions.conjugate(e)
    different = [(x, y) for x, y in product(OFF_THE_LINE, repeat=2) if x // 2 != y // 2]
    turned = lambda x: doubled_product(e, unit(x))
    check("such a number e keeps the rule of multiplication only if e e e = 1",
          all(doubled_product(turned(x), turned(y))
              == doubled_product(doubled_product(e_back, e_back), doubled_product(unit(x), unit(y)))
              for x, y in different))


# ---------------------------------------------------------------------------
# 2. One time for all
# ---------------------------------------------------------------------------
# A change of all my relations at once, psi[n] -> A[n] psi[n] + B[n] psi[n] i, is written as the list
# of the pairs (A[n], B[n]). Steps at my end and the step i at the other end can be exchanged.

def one_after_the_other(first, second):
    return [(plus(times(a, c), times(b, d), -1), plus(times(a, d), times(b, c)))
            for (a, b), (c, d) in zip(first, second)]


def difference(first, second):
    return [(plus(a, c, -1), plus(b, d, -1)) for (a, b), (c, d) in zip(first, second)]


def entries(change):
    return [entry for pair in change for table in pair for entry in flat(table)]


def generated_by(changes):
    """The number of independent changes that arise from the given ones by commutators."""
    basis, waiting = [], list(changes)
    while waiting:
        candidate = waiting.pop()
        if rank([entries(c) for c in basis + [candidate]]) > len(basis):
            waiting += [difference(one_after_the_other(candidate, c), one_after_the_other(c, candidate))
                        for c in basis]
            basis.append(candidate)
    return len(basis)


def check_one_time():
    print("\n2. One time for all")

    def boosts(steps_at_the_other_end):
        """A step at my end together with a step at the other end, for those who take part in it."""
        return [[(zero(), LEFT[x] if takes_part else zero()) for takes_part in who]
                for x in (1, 2, 3) for who in steps_at_the_other_end]

    one_boost = boosts([(True,)])[0]
    check("a step at my end together with one at the other end is a boost: done twice it gives +1",
          one_after_the_other(one_boost, one_boost) == [(identity(), zero())])
    check("two others who do not know each other: 12 rotations and boosts, a spacetime with each",
          generated_by(boosts([(True, False), (False, True)])) == 12)
    check("if they know each other only the common step is left: 6 rotations and boosts, one spacetime",
          generated_by(boosts([(True, True)])) == 6)
    check("a map between two others takes the step of the one to the step of the other",
          all(is_zero(commutator(m, LEFT[1])) for m in (AROUND_THE_LINE, TILTED)))


# ---------------------------------------------------------------------------
# 3. Direct, one way, the other way
# ---------------------------------------------------------------------------

def check_three_ways():
    print("\n3. Direct, one way, the other way")
    maps = [TILTED, times(AROUND_THE_LINE, TILTED)]             # from other 0 to 1, from 1 to 2
    maps.append(back(times(maps[1], maps[0])))                  # and from 2 to 0

    def next_way(psi):
        """In place of my relation to each other, my relation to it through the next one."""
        return [times(psi[(n + 1) % 3], maps[n]) for n in range(3)]

    generator = random.Random(2)
    psi = [[[generator.randint(-3, 3) for _ in range(8)] for _ in range(8)] for _ in range(3)]
    around = next_way(next_way(next_way(psi)))
    check("three steps from one way to the next lead back", around == psi and next_way(psi) != psi)

    # Hidden turns: chosen at my end and at the first other, carried over to the two others.
    unnoticed = True
    for a, b in octonions.compatible_pairs(MY_SPACE, LINE, LINE):
        at_others = [b]
        for n in (0, 1):
            at_others.append(times(times(maps[n], at_others[n]), back(maps[n])))
        change = lambda relations: [plus(times(a, relations[n]), times(relations[n], at_others[n]), -1)
                                    for n in range(3)]
        unnoticed = unnoticed and next_way(change(psi)) == change(next_way(psi))
    check("a hidden turn changes the relation through another as it changes the direct one: all three "
          "ways have the same charges", unnoticed)
    check("they also see the same rotations and boosts",
          all(next_way([times(times(LEFT[x], table), LEFT[1]) for table in psi])
              == [times(times(LEFT[x], table), LEFT[1]) for table in next_way(psi)]
              for x in (1, 2, 3)))

    # Around the line there is room for three spaces at right angles, and they cover everything.
    spaces = [PARTS["both"] + PARTS[name] for name in ("mine", "yours", "neither")]
    check("three spaces at right angles around the line cover all eight dimensions, two do not",
          set().union(*spaces) == set(range(8)) and len(set(spaces[0]) | set(spaces[1])) == 6)

    # The changes of sign that leave one of the three spaces in place, and the way around the line.
    def sign_change(kept):
        return [[(1 if n in PARTS["both"] + PARTS[kept] else -1) * entry for entry in row]
                for n, row in enumerate(identity())]

    group = {str(identity()): identity()}
    waiting = list(group.values())
    generators = [sign_change("mine"), sign_change("yours"), AROUND_THE_LINE]
    while waiting:
        element = waiting.pop()
        for g in generators:
            new = times(g, element)
            if str(new) not in group:
                group[str(new)] = new
                waiting.append(new)
    check("with the changes of sign that leave one space in place, the way around the line generates a "
          "group of 12 elements that keep the rule, the rotations of a tetrahedron",
          len(group) == 12 and all(keeps_the_rule(m) for m in generators))


# ---------------------------------------------------------------------------
# 4. Compared with what is measured
# ---------------------------------------------------------------------------

THIRD_OF_A_TURN = exp(2j * pi / 3)

# Masses in MeV, Particle Data Group. The error of the tau mass is the only one that matters.
CHARGED_LEPTONS = (0.51099895069, 105.6583755, 1776.93)
ERROR_OF_TAU = 0.09
# Couplings to the Higgs field at the mass of the Z boson, which are proportional to the masses
# (Antusch, Hinze and Saad 2025, values from the data of 2024).
D_S_B = (1.54e-5, 3.06e-4, 1.630e-2)
U_C_T = (7.04e-6, 3.56e-3, 0.967)
# Sines of the mixing angles of the quarks (same source) and squared sines for the neutrinos with
# their errors (Beccaria and others 2026, normal ordering).
QUARK_SINES = {"12": 0.2251, "23": 0.04193, "13": 0.0037}
NEUTRINO_SQUARES = {"12": (0.3033, 0.0057), "13": (0.02212, 0.00055), "23": (0.546, 0.024)}


def direct_and_around(masses):
    """
    Writes the square roots of three masses as  alpha + beta w^k + conj(beta) w^-k  with
    w = a third of a turn and k = 0, 1, 2. Returns alpha (direct) and beta (one way around).
    """
    roots = [sqrt(m) for m in masses]
    alpha = sum(roots) / 3
    beta = sum(root * THIRD_OF_A_TURN ** -k for k, root in enumerate(roots)) / 3
    assert all(abs(alpha + 2 * (beta * THIRD_OF_A_TURN ** k).real - root) < 1e-9 * sum(roots)
               for k, root in enumerate(roots))
    return alpha, beta


def around_against_direct(masses):
    alpha, beta = direct_and_around(masses)
    return 2 * abs(beta) ** 2 / alpha ** 2


def check_masses():
    print("\n4. Compared with what is measured")
    e, mu, tau = CHARGED_LEPTONS
    ratio = around_against_direct(CHARGED_LEPTONS)
    error = around_against_direct((e, mu, tau + ERROR_OF_TAU)) - ratio
    check(f"charged leptons: both ways around against the direct way {ratio:.6f} +- {error:.6f}",
          abs(ratio - 1) < error < 2e-5)
    check(f"the same for d, s, b: {around_against_direct(D_S_B):.2f}, and for u, c, t: "
          f"{around_against_direct(U_C_T):.2f}",
          round(around_against_direct(D_S_B), 2) == 1.24 and round(around_against_direct(U_C_T), 2) == 1.66)
    check("if all three ways count alike the ratio is 2, and only one of the three has a mass",
          abs(around_against_direct((9, 0, 0)) - 2) < 1e-12)
    alpha, beta = direct_and_around(CHARGED_LEPTONS)
    rest = (alpha + 2 * beta.real) / alpha
    check(f"for the electron the ways around cancel the direct way up to {100 * rest:.0f} percent",
          0.035 < rest < 0.045)
    check("without a phase two of the three masses would be equal, whatever the weights",
          abs((alpha + 2 * abs(beta) * THIRD_OF_A_TURN.real)
              - (alpha + 2 * abs(beta) * (THIRD_OF_A_TURN ** 2).real)) < 1e-12
          and degrees(phase(beta)) % 120 > 1)


def check_mixing():
    # Kinds of relation, each given by its parts (direct, one way, the other way).
    w = THIRD_OF_A_TURN
    follows_the_ring = {"electron": (1, 1, 1), "muon": (1, w, w ** 2), "tau": (1, w ** 2, w)}
    without_a_sense = {"nu 1": (0, 1, 1), "nu 2": (1, 0, 0), "nu 3": (0, 1, -1)}

    def share(first, second):
        length = lambda x: sum(abs(entry) ** 2 for entry in x)
        overlap = sum(complex(a).conjugate() * b for a, b in zip(first, second))
        return abs(overlap) ** 2 / (length(first) * length(second))

    table = {(lepton, nu): share(follows_the_ring[lepton], without_a_sense[nu])
             for lepton in follows_the_ring for nu in without_a_sense}
    expected = {"electron": (2 / 3, 1 / 3, 0), "muon": (1 / 6, 1 / 3, 1 / 2), "tau": (1 / 6, 1 / 3, 1 / 2)}
    check("shares of the three neutrinos: 2/3, 1/3, 0 in the electron and 1/6, 1/3, 1/2 in muon and tau",
          all(abs(table[lepton, nu] - expected[lepton][n]) < 1e-12
              for lepton in expected for n, nu in enumerate(without_a_sense)))
    check("two particles that both follow the ring do not mix",
          all(abs(share(follows_the_ring[a], follows_the_ring[b]) - (a == b)) < 1e-12
              for a in follows_the_ring for b in follows_the_ring))

    (s12, error12), (s13, _), (s23, error23) = (NEUTRINO_SQUARES[n] for n in ("12", "13", "23"))
    measured = {"nu 1": (1 - s12) * (1 - s13), "nu 2": s12 * (1 - s13), "nu 3": s13}
    print("        measured in the electron: " + ", ".join(f"{nu} {x:.3f}" for nu, x in measured.items()))
    furthest = max(abs(measured[nu] - table["electron", nu]) for nu in measured)
    away = (1 / 3 - measured["nu 2"]) / (error12 * (1 - s13))
    check(f"none of the three is off by more than 0.04, but nu 2 is off by {away:.1f} times the error",
          0.03 < furthest < 0.04 and 6 < away < 7)
    in_mu, in_tau = s23 * (1 - s13), (1 - s23) * (1 - s13)
    check(f"nu 3 has the shares {in_mu:.2f} in the muon and {in_tau:.2f} in the tau, equal shares would "
          f"be {abs(0.5 - s23) / error23:.1f} errors away", abs(0.5 - s23) < 2 * error23)

    s12, s23, s13 = (QUARK_SINES[n] ** 2 for n in ("12", "23", "13"))
    staying = [(1 - s12) * (1 - s13), (1 - s12) * (1 - s23), (1 - s23) * (1 - s13)]
    check("quarks stay within their generation to " + ", ".join(f"{100 * x:.1f}" for x in staying)
          + " percent", [round(x, 3) for x in staying] == [0.949, 0.948, 0.998])


if __name__ == "__main__":
    check_several_others()
    check_one_time()
    check_three_ways()
    check_masses()
    check_mixing()
    print("\nAll checks passed." if octonions.all_checks_passed else "\nSome checks FAILED.")
