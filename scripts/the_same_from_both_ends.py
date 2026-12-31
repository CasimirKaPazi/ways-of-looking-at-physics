"""
The same from both ends: exact checks
=====================================

Companion to the note "The Same from Both Ends". Parts 1 to 3 are computed with whole numbers and
fractions, so zero means exactly zero. Part 4 uses measured values and is rounded.

The tables of the octonions and the hidden turns are taken from hidden_from_below.py and
a_space_of_ones_own.py, which have to lie in the same folder. Nothing has to be installed. Run it with

    python3 the_same_from_both_ends.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* A relation psi leads from your end to mine. It is an 8 x 8 table with 64 entries, and its entry in
  row r and column c has the position 8 r + c.
* A turn is a pair (a, b), one table for each end. It changes a relation by  a psi - psi b.
* A change of all relations is written as {position: {position: number}}: which entries of the old
  relation make up each entry of the new one.
* The equation of motion is  d psi / dt = - (sum of LEFT[x] d psi / dx) i + N psi.  Here N is the
  mass, a change of all relations.
"""

from fractions import Fraction
from itertools import combinations, product
from math import sqrt

import hidden_from_below as octonions
from hidden_from_below import (
    COMPLEX, LEFT, QUATERNIONS, check, compatible_pairs, doubled_product, flat, hidden_rotations,
    hypercharge, identity, is_zero, left_multiplication, plus, projection_onto, rank, times,
    transposed, unit, zero,
)
from a_space_of_ones_own import pairs_that_keep

LINE = COMPLEX                      # 1, i
MY_SPACE = QUATERNIONS              # 1, i, j, k
SIZE = 64
POSITIONS = list(product(range(8), repeat=2))


# ---------------------------------------------------------------------------
# Changes of all relations
# ---------------------------------------------------------------------------

def without_zeros(numbers):
    return {position: number for position, number in numbers.items() if number}


def change_by_turn(a, b):
    """psi -> a psi - psi b"""
    change = {}
    for r, c in POSITIONS:
        parts = {}
        for n in range(8):
            parts[8 * n + c] = parts.get(8 * n + c, 0) + a[r][n]
            parts[8 * r + n] = parts.get(8 * r + n, 0) - b[n][c]
        change[8 * r + c] = without_zeros(parts)
    return change


def change_by_steps(at_my_end, at_your_end):
    """psi -> at_my_end psi at_your_end"""
    return {8 * r + c: without_zeros({8 * n + m: at_my_end[r][n] * at_your_end[m][c]
                                      for n, m in POSITIONS}) for r, c in POSITIONS}


def after(second, first):
    """Do the first change and then the second."""
    result = {}
    for position, parts in second.items():
        total = {}
        for middle, factor in parts.items():
            for source, number in first[middle].items():
                total[source] = total.get(source, 0) + factor * number
        result[position] = without_zeros(total)
    return result


def as_change(table):
    """A 64 x 64 table, given as {(row, column): number}, as a change."""
    change = {position: {} for position in range(SIZE)}
    for (row, column), number in table.items():
        if number:
            change[row][column] = number
    return change


def applied(change, psi):
    entries = flat(psi)
    new = [sum(number * entries[source] for source, number in change[position].items())
           for position in range(SIZE)]
    return [new[8 * r:8 * r + 8] for r in range(8)]


def can_be_exchanged(first, second):
    return after(first, second) == after(second, first)


STILL, ONE = zero(), identity()
MOTIONS = [change_by_steps(LEFT[x], LEFT[1]) for x in (1, 2, 3)]    # what stands with d/dx


# ---------------------------------------------------------------------------
# All masses that are possible
# ---------------------------------------------------------------------------
# With the mass N the energy is given by  E E = p p + m m  if N changes its sign when it is exchanged
# with each of the three MOTIONS and if N N = - m m. So that nothing gets lost in the course of time,
# N has to be antisymmetric. That a turn does not notice N means that the two can be exchanged.

UNKNOWN = {pair: number for number, pair in enumerate(combinations(range(SIZE), 2))}


def entry_of_mass(row, column):
    """The number of the unknown that stands in this place of N, and its sign."""
    if row == column:
        return None, 0
    return (UNKNOWN[row, column], 1) if row < column else (UNKNOWN[column, row], -1)


def equations(change, sign):
    """N change = sign * change N, as equations for the entries of N."""
    by_source = {source: {} for source in range(SIZE)}
    for position, parts in change.items():
        for source, number in parts.items():
            by_source[source][position] = number
    for row, column in product(range(SIZE), repeat=2):
        equation = {}
        terms = [(entry_of_mass(row, n), number) for n, number in by_source[column].items()]
        terms += [(entry_of_mass(n, column), -sign * number) for n, number in change[row].items()]
        for (unknown, its_sign), number in terms:
            if its_sign:
                equation[unknown] = equation.get(unknown, 0) + its_sign * number
        equation = without_zeros(equation)
        if equation:
            yield equation


def possible_masses(turns):
    """A basis of all masses that none of the turns notices."""
    all_equations = [e for motion in MOTIONS for e in equations(motion, -1)]
    all_equations += [e for a, b in turns for e in equations(change_by_turn(a, b), 1)]
    pivots = {}
    for equation in all_equations:
        while equation:
            lead = min(equation)
            if lead not in pivots:
                pivots[lead] = {n: Fraction(x) / equation[lead] for n, x in equation.items()}
                break
            factor = equation[lead]
            for n, x in pivots[lead].items():
                equation[n] = equation.get(n, 0) - factor * x
            equation = without_zeros(equation)
    basis = []
    for free in sorted(set(UNKNOWN.values()) - set(pivots)):
        solution = {free: Fraction(1)}
        for lead in sorted(pivots, reverse=True):       # every pivot row has only later unknowns
            value = -sum(x * solution.get(n, 0) for n, x in pivots[lead].items() if n != lead)
            if value:
                solution[lead] = value
        table = {}
        for (row, column), number in UNKNOWN.items():
            if number in solution:
                table[row, column], table[column, row] = solution[number], -solution[number]
        basis.append(as_change(table))
    return basis


HIDDEN = compatible_pairs(MY_SPACE, LINE, LINE)
ON_THE_LINE = projection_onto(LINE)
# The right-handed neutrino: a step y in my space after the relation that says there is a line.
NEUTRINO = [times(LEFT[y], ON_THE_LINE) for y in MY_SPACE]


def check_no_charge():
    print("\n1. What no hidden turn changes")
    # Every hidden turn gives 64 equations for the 64 entries of a relation that it does not change.
    rows = []
    for a, b in HIDDEN:
        change = change_by_turn(a, b)
        rows += [[change[position].get(source, 0) for source in range(SIZE)] for position in range(SIZE)]
    check("the relations that no hidden turn changes have 4 dimensions: the relation that says there is a "
          "line, and after it a step in my space",
          SIZE - rank(rows) == 4 == rank([flat(psi) for psi in NEUTRINO])
          and all(is_zero(applied(change_by_turn(a, b), psi)) for a, b in HIDDEN for psi in NEUTRINO))
    check("the relation that says there is a line is the same from both ends",
          transposed(ON_THE_LINE) == ON_THE_LINE)


def direction_of(mass):
    """What the mass makes of the relation that says there is a line, given as a step."""
    return [row[0] for row in applied(mass, ON_THE_LINE)]


def reverses(mass, step):
    return after(mass, step) == {position: {source: -number for source, number in parts.items()}
                                 for position, parts in after(step, mass).items()}


def number_that_reverse(step, masses):
    """How many independent mixtures of the masses change their sign if exchanged with the step?"""
    sums = []
    for mass in masses:
        one, other = after(mass, step), after(step, mass)
        sums.append([one[p].get(s, 0) + other[p].get(s, 0) for p in range(SIZE) for s in range(SIZE)])
    return len(masses) - rank(sums)


STEP_AT_YOUR_END = change_by_steps(ONE, LEFT[1])


def check_masses():
    print("\n2. Which masses are possible")
    own = possible_masses(HIDDEN)
    check("without a mark two numbers are free: the size and a phase of a single mass", len(own) == 2)
    outside_my_space = change_by_steps(plus(ONE, projection_onto(MY_SPACE), -1), ONE)
    not_from_the_line = change_by_steps(ONE, plus(ONE, ON_THE_LINE, -1))
    images = [applied(mass, psi) for mass in own for psi in NEUTRINO]
    check("this mass belongs to the right-handed neutrino and to nothing else",
          all(not any(after(mass, other).values()) for mass in own
              for other in (outside_my_space, not_from_the_line))
          and rank([flat(psi) for psi in NEUTRINO + images]) == 4 == rank([flat(psi) for psi in images]))
    steps_at_my_end = [change_by_steps(LEFT[x], ONE) for x in (1, 2, 3)]
    check("it can be exchanged with the steps at my end, and it turns the line over: it reverses the step i "
          "at yours", all(can_be_exchanged(mass, step) for mass in own for step in steps_at_my_end)
          and all(reverses(mass, STEP_AT_YOUR_END) for mass in own))
    directions = [direction_of(mass) for mass in own]
    check("it takes a step y in my space to y q, where q is a direction of my space at right angles to the "
          "line", all(q[0] == q[1] == 0 and not any(q[4:]) for q in directions)
          and all(applied(mass, psi) == times(left_multiplication(doubled_product(unit(y), q)), ON_THE_LINE)
                  for mass, q in zip(own, directions) for y, psi in zip(MY_SPACE, NEUTRINO)))
    size = lambda q: sum(entry * entry for entry in q)
    check("done twice it gives - m m, so that the energy is  E E = p p + m m",
          all(applied(mass, applied(mass, psi)) == [[-size(q) * entry for entry in row] for row in psi]
              for mass, q in zip(own, directions) for psi in NEUTRINO))

    everything = [(a, STILL) for a in hidden_rotations(MY_SPACE)] + [(STILL, b) for b in hidden_rotations(LINE)]
    check("if the two ends did not have to agree about the line, there would be no such mass",
          len(possible_masses(everything)) == 0)
    with_mark = possible_masses(pairs_that_keep(4))
    check("with a mark 12 numbers are free: 8 for the four masses along the mark, each with a phase, and 4 for "
          "masses that turn the line over, one for each of the two neutrinos",
          len(with_mark) == 12 and number_that_reverse(STEP_AT_YOUR_END, with_mark) == 4)


def check_lepton_number():
    print("\n3. What could forbid it")
    at_my_end, at_your_end = hypercharge()
    alone = (STILL, at_your_end)
    check("the turn of the line at your end alone can be exchanged with all hidden turns",
          all(is_zero(plus(times(at_your_end, b), times(b, at_your_end), -1)) for _, b in HIDDEN))
    check("but it is not hidden, because it changes the relation that says there is a line",
          not is_zero(applied(change_by_turn(*alone), ON_THE_LINE))
          and is_zero(applied(change_by_turn(at_my_end, at_your_end), ON_THE_LINE)))
    own = possible_masses(HIDDEN)
    notices = lambda turn: not all(can_be_exchanged(mass, change_by_turn(*turn)) for mass in own)
    check("it would notice the mass, and so would the turn at my end alone. Both together do not",
          notices(alone) and notices((at_my_end, STILL)) and not notices((at_my_end, at_your_end)))
    check("if this turn were hidden as well, there would be no mass without a mark",
          len(possible_masses(HIDDEN + [alone])) == 0)


# ---------------------------------------------------------------------------
# 4. Compared with what is measured
# ---------------------------------------------------------------------------

# Beccaria and others (2026), normal ordering: squared sines, and differences of the squared masses in
# eV^2, counted from the lightest neutrino.
SQUARED_SINE_12, SQUARED_SINE_13 = 0.3033, 0.02212
SQUARED_MASS_2, SQUARED_MASS_3 = 7.42e-5, 2.506e-3


def check_double_beta_decay():
    print("\n4. Compared with what is measured")
    in_nu_2 = SQUARED_SINE_12 * (1 - SQUARED_SINE_13) * sqrt(SQUARED_MASS_2) * 1000        # in meV
    in_nu_3 = SQUARED_SINE_13 * sqrt(SQUARED_MASS_3) * 1000
    least, most = in_nu_2 - in_nu_3, in_nu_2 + in_nu_3
    check(f"if the lightest neutrino has hardly any mass, the decay without neutrinos measures between "
          f"{least:.1f} and {most:.1f} meV", (round(least, 1), round(most, 1)) == (1.4, 3.7))
    # m along the mark and M of its own: the table ((0, m), (m, M)) has the determinant - m m.
    m, own = Fraction(3), Fraction(1000)
    root = sqrt(own * own + 4 * m * m)
    light, heavy = (root - own) / 2, (root + own) / 2
    check("with a mass m along the mark and an own mass M the two masses that come out multiply to m m",
          abs(light * heavy - m * m) < 1e-9 and light < heavy)


if __name__ == "__main__":
    check_no_charge()
    check_masses()
    check_lepton_number()
    check_double_beta_decay()
    print("\nAll checks passed." if octonions.all_checks_passed else "\nSome checks FAILED.")
