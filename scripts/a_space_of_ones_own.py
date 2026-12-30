"""
A space of one's own: exact checks
==================================

Companion to the note "A Space of One's Own". The statements of the note that rest on a
computation are recomputed here. All numbers are whole numbers or fractions, except for the two
energies at the end.

The tables of the octonions and the exact linear algebra are taken from hidden_from_below.py,
which has to lie in the same folder. Nothing has to be installed. Run it with

    python3 a_space_of_ones_own.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* An octonion is a list of 8 numbers, the coefficients of 1, i, j, k, l, il, jl, kl.
* p is the one who looks and stands at the first end of a relation, o stands at the second.
  In the comments the first end is "my end" and the second is "your end".
* p's space has the directions i, j, k and o's space the directions i, l, il.
  The line that both have in common is the direction i.
* Seen from the line, the octonions have four parts: both (1, i), mine (j, k), yours (l, il) and
  neither (jl, kl).
* A relation psi is an 8 x 8 table that turns octonions at your end into octonions at my end.
"""

from fractions import Fraction
from itertools import combinations, product
from math import exp, log, pi
import random

import hidden_from_below as octonions
from hidden_from_below import (
    COMPLEX, LEFT, QUATERNIONS, REALS, OTHER_QUATERNIONS,
    automorphisms_fixing, check, combination, commutator, compatible_pairs, conjugate,
    doubled_product, flat, hidden_rotations, hypercharge, is_zero, left_multiplication, plus,
    projection_onto, rank, scaled, solutions, third_weak_generator, times, transposed, unit, zero,
)

MY_SPACE = QUATERNIONS              # 1, i, j, k
YOUR_SPACE = OTHER_QUATERNIONS      # 1, i, l, il
LINE = COMPLEX                      # 1, i

PARTS = {"both": (0, 1), "mine": (2, 3), "yours": (4, 5), "neither": (6, 7)}

# The seven spaces along the units, each given by the numbers of its three directions.
SEVEN_SPACES = ((1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6))

half, third = Fraction(1, 2), Fraction(1, 3)


# ---------------------------------------------------------------------------
# 1. How much two spaces have in common
# ---------------------------------------------------------------------------

def inner(x, y):
    return sum(a * b for a, b in zip(x, y))


def space_through(u, v):
    """
    The space that contains two given directions: three directions at right angles, u, a part of v
    and their product. They are not brought to length one, so that all entries stay whole numbers.
    """
    v = [inner(u, u) * b - inner(u, v) * a for a, b in zip(u, v)]
    return [u, v, doubled_product(u, v)]


def cosines_between(first, second):
    """
    The table M of the numbers inner(x, y) / (|x| |y|), multiplied with its transpose.
    Its eigenvalues are the squares of the cosines of the three angles between the spaces.
    """
    def entry(x, z):
        return sum(Fraction(inner(x, y) * inner(z, y), inner(y, y)) for y in second)
    return [[entry(x, z) / inner(x, x) for z in first] for x in first]


def determinant(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def in_common(first, second):
    """The squares of the three cosines, added up and multiplied."""
    table = cosines_between(first, second)
    return sum(table[n][n] for n in range(3)), determinant(table)


def check_spaces():
    print("\n1. How much two spaces have in common")
    check("each of the seven spaces is closed under multiplication",
          all(abs(inner(doubled_product(unit(a), unit(b)), unit(c))) == 1
              for space in SEVEN_SPACES
              for a, b, c in ((space[0], space[1], space[2]), (space[1], space[2], space[0]),
                              (space[2], space[0], space[1]))))
    check("two of them share exactly one direction, and each direction lies in three of them",
          all(len(set(s) & set(t)) == 1 for s, t in combinations(SEVEN_SPACES, 2))
          and all(sum(n in s for s in SEVEN_SPACES) == 3 for n in range(1, 8)))
    check("no eighth space fits in: every two directions lie in exactly one of the seven",
          all(sum(a in s and b in s for s in SEVEN_SPACES) == 1
              for a, b in combinations(range(1, 8), 2)))
    triples = list(combinations(SEVEN_SPACES, 3))
    lines_of = lambda triple: [set(s) & set(t) for s, t in combinations(triple, 2)]
    with_one_line = [t for t in triples if set.intersection(*map(set, t))]
    without = [t for t in triples if t not in with_one_line]
    check(f"of the {len(triples)} ways to choose three of the seven, {len(with_one_line)} have a line in "
          f"common; in the other {len(without)} every two share a different line",
          (len(triples), len(with_one_line), len(without)) == (35, 7, 28)
          and all(len(set.union(*lines_of(t))) == 3 for t in without))
    left = [len(automorphisms_fixing(fixed)) for fixed in (REALS, LINE, MY_SPACE, MY_SPACE + (4,))]
    check("the turns that keep the rule of multiplication have 14 dimensions; 8 are left if the line is "
          "held fixed, 3 if my space is, none if a direction of your space is as well",
          left == [14, 8, 3, 0])
    check("the product of two directions outside a space lies in the space",
          all(not any(doubled_product(unit(a), unit(b))[4:])
              for a, b in product(range(4, 8), repeat=2)))

    # Spaces in general position, with small whole numbers as coordinates.
    generator = random.Random(1)
    direction = lambda: [0] + [generator.randint(-3, 3) for _ in range(7)]
    mine = [unit(1), unit(2), unit(3)]
    found = []
    while len(found) < 300:
        u, v = direction(), direction()
        if inner(u, u) * inner(v, v) != inner(u, v) ** 2:       # two different directions
            found.append(in_common(mine, space_through(u, v)))
    check("the third angle between two spaces is the sum or the difference of the two others, up to "
          "half a turn (300 pairs)",
          all((1 - total) ** 2 == 4 * product_of_all for total, product_of_all in found))
    check("the squares of the three cosines add up to at least 3/4 (300 pairs)",
          all(total >= Fraction(3, 4) for total, _ in found))

    # The least: i, j and k tilted by 60 degrees each. The tilt is by three directions outside.
    tilt = [0, 0, 0, 0, 1, 1, 1, 0]
    u = [a + b for a, b in zip(unit(1), tilt)]
    v = [a + b for a, b in zip(unit(2), doubled_product(tilt, unit(3)))]
    total, product_of_all = in_common(mine, space_through(u, v))
    check("exactly 3/4 occurs, for three angles of 60 degrees",
          inner(u, v) == 0 and total == Fraction(3, 4) and product_of_all == Fraction(1, 64))

    # One doubling further, in sixteen dimensions, two spaces can avoid each other. The spaces are
    # given by the numbers of their units. The unit 0 is the number 1.
    def is_closed(numbers):
        products = (doubled_product(unit(a, 16), unit(b, 16)) for a, b in product(numbers, repeat=2))
        return all(n in numbers for x in products for n, entry in enumerate(x) if entry)

    check("in sixteen dimensions there are two spaces at right angles without a common direction",
          is_closed((0, 1, 2, 3)) and is_closed((0, 4, 8, 12)))

    # How many spaces there are, and how many of them share a direction with mine. A space is given
    # by the projection onto it. An infinitesimal automorphism D changes the projection Q by [D, Q].
    onto_yours, onto_mine = projection_onto(YOUR_SPACE), projection_onto(MY_SPACE)
    automorphisms = automorphisms_fixing(REALS)
    keeping_mine = [combination(solution, automorphisms) for solution in
                    solutions(transposed([flat(commutator(d, onto_mine)) for d in automorphisms]),
                              len(automorphisms))]
    changes = lambda maps: [flat(commutator(d, onto_yours)) for d in maps]
    all_spaces = rank(changes(automorphisms))
    with_a_common_line = rank(changes(automorphisms_fixing(LINE)) + changes(keeping_mine))
    check(f"all spaces form a family of dimension {all_spaces}, those that share a line with mine "
          f"one of dimension {with_a_common_line}", (all_spaces, with_a_common_line) == (8, 6))


# ---------------------------------------------------------------------------
# 2. What each of the two sees
# ---------------------------------------------------------------------------

def acting(at_my_end, at_your_end):
    """The map psi -> A psi B as one table with 64 rows, for psi written as one list."""
    b = transposed(at_your_end)
    return [[x * y for x in row_a for y in row_b] for row_a in at_my_end for row_b in b]


ONE = octonions.identity()


def step(direction):
    """A step along a direction, given as ("my end" or "your end", number of the unit)."""
    end, number = direction
    return acting(LEFT[number], ONE) if end == "my end" else acting(ONE, LEFT[number])


def applied_to(table, psi):
    """Apply a table with 64 rows to a relation, and write the result as a relation again."""
    entries = flat(psi)
    image = [sum(x * y for x, y in zip(row, entries) if x and y) for row in table]
    return [image[8 * r:8 * r + 8] for r in range(8)]


def products_of_two(directions):
    return [times(step(a), step(b)) for a, b in combinations(directions, 2)]


def closed_under_brackets(tables):
    """All tables that arise from the given ones by commutators, as a basis."""
    basis, waiting = [], list(tables)
    while waiting:
        candidate = waiting.pop()
        if rank([flat(t) for t in basis + [candidate]]) > len(basis):
            waiting += [commutator(candidate, t) for t in basis]
            basis.append(candidate)
    return basis


SEEN_BY_P = [("my end", 1), ("my end", 2), ("my end", 3), ("your end", 1)]
SEEN_BY_O = [("your end", 1), ("your end", 4), ("your end", 5), ("my end", 1)]


def phases_on_parts(table):
    """The number q on each of the four parts for which the table acts there as q times i."""
    return dict(zip(PARTS, octonions.phases_on_complex_lines(table)))


def check_views():
    print("\n2. What each of the two sees")
    sizes = {name: len(compatible_pairs(MY_SPACE, shared, shared))
             for name, shared in (("everything", MY_SPACE), ("a line", LINE), ("nothing", REALS))}
    check("hidden from p, if the two spaces have everything, a line or nothing in common: "
          "dimension 9 = 3+3+3, 12 = 3+8+1, 17 = 3+14",
          sizes == {"everything": 9, "a line": 12, "nothing": 17})

    by_p, by_o = products_of_two(SEEN_BY_P), products_of_two(SEEN_BY_O)
    count = lambda tables: rank([flat(t) for t in tables])
    in_both = count(by_p) + count(by_o) - count(by_p + by_o)
    along_the_line = times(step(("my end", 1)), step(("your end", 1)))
    check("p and o each see six rotations and boosts, and have exactly one in common",
          (count(by_p), count(by_o), in_both) == (6, 6, 1))
    check("this is the boost along the line",
          count(by_p + [along_the_line]) == 6 and count(by_o + [along_the_line]) == 6
          and times(along_the_line, along_the_line) == octonions.identity(64))
    together = closed_under_brackets(by_p + by_o)
    six_directions = SEEN_BY_P[:3] + SEEN_BY_O[:3]
    check("together they generate the rotations and boosts of 3 + 3 dimensions, 15 in all",
          len(together) == 15 and count(products_of_two(six_directions)) == 15
          and count(products_of_two(six_directions) + together) == 15)
    check("hidden from p 12 dimensions, from o 12, from both 7 = 3 + 3 + 1",
          [len(compatible_pairs(*views)) for views in
           ((MY_SPACE, LINE, LINE), (LINE, YOUR_SPACE, LINE), (MY_SPACE, YOUR_SPACE, LINE))]
          == [12, 12, 7])

    # p's turn about the line, looked at from o. At my end o knows only the line.
    turn = scaled(half, times(LEFT[2], LEFT[3]))
    hidden_from_o = [flat(t) for t in hidden_rotations(LINE)]
    is_hidden = lambda table: rank(hidden_from_o + [flat(table)]) == len(hidden_from_o)
    check("of p's three rotations the one about the line is hidden from o, the others are not",
          [is_hidden(times(LEFT[a], LEFT[b])) for a, b in ((2, 3), (3, 1), (1, 2))]
          == [True, False, False])
    # Half a hypercharge as o sees it at my end: 1/2 on the line, -1/6 on the three other parts.
    _, charge_from_the_line = hypercharge()
    rest = plus(turn, charge_from_the_line, -half)
    colour = [flat(t) for t in automorphisms_fixing(LINE)]
    check("for o this turn is half a hypercharge and a turn of colour that singles out p's space",
          rank(colour + [flat(rest)]) == 8
          and phases_on_parts(rest) == {"both": 0, "mine": 2 * third, "yours": -third,
                                        "neither": -third})


# ---------------------------------------------------------------------------
# 3. What both agree on
# ---------------------------------------------------------------------------

def mixture(parts):
    """An octonion from a dictionary {number of the unit: coefficient}."""
    return [Fraction(parts.get(n, 0)) for n in range(8)]


def common_relations(a, b):
    """
    The dimension of all psi with  a psi = psi i  (p: the step a here is worth the step i there)
    and  i psi = psi b  (o: the step b there is worth the step i here).
    """
    step_a, step_b = left_multiplication(a), left_multiplication(b)
    equations = plus(acting(step_a, ONE), acting(ONE, LEFT[1]), -1)
    equations += plus(acting(LEFT[1], ONE), acting(ONE, step_b), -1)
    return 64 - rank(equations)


def check_agreement():
    print("\n3. What both agree on")
    # Steps of length one. Along the line p moves with 3/5 of the speed of light, the rest of the
    # step leads partly across the line and partly out of p's space. For o likewise.
    a = mixture({1: Fraction(3, 5), 2: Fraction(4, 15), 4: Fraction(8, 15), 6: Fraction(8, 15)})
    same = mixture({1: Fraction(3, 5), 4: Fraction(8, 15), 2: Fraction(8, 15), 7: Fraction(4, 15)})
    other = mixture({1: Fraction(4, 5), 4: Fraction(3, 5)})
    assert all(inner(x, x) == 1 for x in (a, same, other))
    check("both descriptions hold together if the parts of the motion along the line are equal: "
          "16 dimensions", common_relations(a, same) == 16)
    check("and not if they differ", common_relations(a, other) == 0)
    light = mixture({1: 1})
    check("for light along the line: 32 dimensions", common_relations(light, light) == 32)
    x = [2, -1, 3, 5, -4, 1, 0, 2]                                 # any octonion will do
    both_orders = [p + q for p, q in
                   zip(doubled_product(a, doubled_product(same, x)),
                       doubled_product(same, doubled_product(a, x)))]
    check("two steps in both orders add up to -2 times the cosine of the angle between them",
          both_orders == [-2 * inner(a, same) * entry for entry in x])


# ---------------------------------------------------------------------------
# 4. Both, mine, yours, neither
# ---------------------------------------------------------------------------

def part_of(number):
    return next(name for name, units in PARTS.items() if number in units)


def combine(first, second):
    """Klein's four-group, with "both" as the element that changes nothing."""
    if first == second:
        return "both"
    if "both" in (first, second):
        return first if second == "both" else second
    return next(name for name in ("mine", "yours", "neither") if name not in (first, second))


def check_parts():
    print("\n4. Both, mine, yours, neither")
    check("the parts multiply like both, mine, yours and neither",
          all(any(doubled_product(unit(a), unit(b))[n] for n in PARTS[combine(part_of(a), part_of(b))])
              for a, b in product(range(8), repeat=2)))

    # The spaces around the line that can be turned into each other without p noticing it.
    onto_yours = projection_onto(YOUR_SPACE)
    changed = lambda turns: rank([flat(commutator(d, onto_yours)) for d in turns])
    colour, weak = automorphisms_fixing(LINE), automorphisms_fixing(MY_SPACE)
    check("at your end colour turns your space into a family of dimension 4, the lines of three "
          "complex dimensions", changed(colour) == 4)
    check("at my end the weak force turns it into a family of dimension 2, the lines of two "
          "complex dimensions", changed(weak) == 2)
    check("the weak turns of my end belong to what o calls colour at this end",
          rank([flat(d) for d in colour + weak]) == len(colour) == 8 and len(weak) == 3)


# ---------------------------------------------------------------------------
# 5. What comes along the line
# ---------------------------------------------------------------------------

def electric_charge():
    """The pair (a, b) that acts on a relation as  a psi - psi b."""
    y_first, y_second = hypercharge()
    return plus(third_weak_generator(), y_first, half), scaled(half, y_second)


def relations_from_part_to_part(start, arrival, direction):
    """
    The two relations that lead from one part at your end to one part at mine and satisfy
    i psi = psi i (direction 1, towards me) or i psi = -psi i (direction -1, away from me).
    """
    first_unit = {part: units[0] for part, units in PARTS.items()}
    s, t = unit(first_unit[start]), unit(first_unit[arrival])
    i_s, i_t = (doubled_product(unit(1), x) for x in (s, t))
    outer = lambda column, row: [[x * y for y in row] for x in column]
    psi = plus(outer(t, s), outer(i_t, i_s), direction)
    return psi, times(LEFT[1], psi)


def charge_of(psi, pair):
    """The number q with  a psi - psi b = q psi i."""
    a, b = pair
    change, target = plus(times(a, psi), times(psi, b), -1), times(psi, LEFT[1])
    q = Fraction(inner(flat(change), flat(target)), inner(flat(target), flat(target)))
    assert change == scaled(q, target)
    return q


def check_sixteen():
    print("\n5. What comes along the line")
    pair = electric_charge()
    table = {}
    for direction in (1, -1):
        for start, arrival in product(PARTS, repeat=2):
            charges = {charge_of(psi, pair)
                       for psi in relations_from_part_to_part(start, arrival, direction)}
            assert len(charges) == 1
            table[direction, start, arrival] = charges.pop()
    print("        towards me     " + "".join(f"{'from ' + start:>16s}" for start in PARTS))
    for arrival in PARTS:
        print(f"        into {arrival:10s}" + "".join(f"{str(table[1, start, arrival]):>16s}"
                                                       for start in PARTS))
    along = [flat(psi) for start, arrival in product(PARTS, repeat=2)
             for psi in relations_from_part_to_part(start, arrival, 1)]
    check("what comes along the line has 32 real or 16 complex dimensions, one for each pair of parts",
          rank(along) == 32 == common_relations(mixture({1: 1}), mixture({1: 1})))

    def expected(start, arrival, direction):
        in_mine, in_yours = arrival in ("both", "mine"), arrival in ("both", "yours")
        my_end = half if (in_mine == in_yours) == (direction == 1) else -half
        your_end = half if start == "both" else -half * third
        return my_end - your_end

    check("towards me: electric charge 0 and 2/3 if the arrival lies in both spaces or in neither, "
          "-1 and -1/3 if it lies in exactly one",
          all(table[1, s, a] == expected(s, a, 1) for s, a in product(PARTS, repeat=2)))
    check("away from me it is the other way round",
          all(table[-1, s, a] == expected(s, a, -1) for s, a in product(PARTS, repeat=2)))


# ---------------------------------------------------------------------------
# 6. Where your space lies
# ---------------------------------------------------------------------------

def pairs_that_keep(mark):
    """The hidden pairs (a, b) that leave a marked step at my end in place."""
    pairs = compatible_pairs(MY_SPACE, LINE, LINE)
    moved = [flat(commutator(a, LEFT[mark])) for a, _ in pairs]
    return [(combination(solution, [a for a, _ in pairs]), combination(solution, [b for _, b in pairs]))
            for solution in solutions(transposed(moved), len(pairs))]


def check_mark():
    print("\n6. A marked direction outside my space")
    mark = 4                                                        # the unit l
    space = {n for a, b in product((0, 1, mark), repeat=2)
             for n, entry in enumerate(doubled_product(unit(a), unit(b))) if entry}
    check("together with the line it spans a second space around the line", space == set(YOUR_SPACE))

    left = pairs_that_keep(mark)
    at_my_end = [flat(a) for a, _ in left]
    only_turn = times(LEFT[6], LEFT[7])
    check("9 of the 12 dimensions leave the mark in place, and at my end one of them is left: "
          "the turn of the two directions that lie in neither space",
          len(left) == 9 and rank(at_my_end) == 1 and rank(at_my_end + [flat(only_turn)]) == 1)
    check("neither my space nor the marked one notices this turn",
          all(is_zero(commutator(only_turn, LEFT[n])) for n in (1, 2, 3, 4, 5)))
    check("on the parts it has one sign on both and neither, and the other on mine and yours",
          phases_on_parts(only_turn) == {"both": -1, "mine": 1, "yours": 1, "neither": -1})

    third_generator = third_weak_generator()
    weak = automorphisms_fixing(MY_SPACE)
    onto = {name: projection_onto(units) for name, units in PARTS.items()}
    # The weak turns that keep "yours" in itself, and those that lead from "yours" to "neither".
    from_yours_to_neither = [flat(times(times(onto["neither"], d), onto["yours"])) for d in weak]
    check("two of the three weak turns lead from yours to neither and back, the third does not",
          rank(from_yours_to_neither) == 2
          and is_zero(times(times(onto["neither"], third_generator), onto["yours"])))


def check_masses():
    """
    A map M on the relations that acts like a step out of my space gives (p + M)(p + M) psi =
    -(|p|^2 + m^2) psi, so E^2 = |p|^2 + m^2. It may weigh the four kinds of relation differently.
    """
    everything = octonions.identity(64)
    mark = acting(LEFT[4], ONE)
    # psi -> (jl)((kl) psi) i. For what comes along the line this is psi if the arrival lies in both
    # spaces or in neither, and -psi if it lies in exactly one.
    agreement = times(acting(times(LEFT[6], LEFT[7]), ONE), acting(ONE, LEFT[1]))
    from_the_line = acting(ONE, projection_onto(LINE))
    kinds = [times(scaled(half, plus(everything, agreement, sign)), start)
             for sign in (1, -1)
             for start in (from_the_line, plus(everything, from_the_line, -1))]
    amounts = (2, 3, 5, 7)                                          # any four numbers will do
    step_outwards = times(mark, combination(amounts, kinds))

    signs_fit = all(
        applied_to(agreement, psi) == scaled(1 if agrees else -1, psi)
        for start, arrival in product(PARTS, repeat=2)
        for agrees in [arrival in ("both", "neither")]
        for psi in relations_from_part_to_part(start, arrival, 1))
    check("the relations fall into four kinds: from the line or not, arrival in agreement or not",
          signs_fit and times(agreement, agreement) == everything
          and [rank(kind) for kind in kinds] == [8, 24, 8, 24])

    turns_across = all(is_zero(plus(times(step_outwards, step(("my end", n))),
                                    times(step(("my end", n)), step_outwards))) for n in (1, 2, 3))
    keeps_the_clock = is_zero(commutator(step_outwards, step(("your end", 1))))
    squares = times(step_outwards, step_outwards) == scaled(
        -1, combination([amount * amount for amount in amounts], kinds))
    check("a step out of my space may have a different length for each of the four kinds",
          turns_across and keeps_the_clock and squares)
    check("and what is hidden once your space is marked does not notice this",
          all(is_zero(commutator(step_outwards, plus(acting(a, ONE), acting(ONE, b), -1)))
              for a, b in pairs_that_keep(4)))


# ---------------------------------------------------------------------------
# 7. What comes back
# ---------------------------------------------------------------------------

def forms_that_colour_leaves_alone(number_of_factors):
    """
    The number of independent forms in one, two or three vectors off the line that no turn of
    colour changes. Each is a list of 6^n numbers, one for every choice of units.
    """
    off_the_line = range(2, 8)
    choices = list(product(off_the_line, repeat=number_of_factors))
    position = {choice: n for n, choice in enumerate(choices)}
    equations = []
    for turn in automorphisms_fixing(LINE):
        for choice in choices:
            row = [0] * len(choices)
            for place, old in enumerate(choice):
                for new in off_the_line:
                    if turn[new][old]:
                        row[position[choice[:place] + (new,) + choice[place + 1:]]] += turn[new][old]
            equations.append(row)
    return len(choices) - rank(equations)


def check_what_comes_back():
    print("\n7. What comes back into my space or onto the line")
    weak = automorphisms_fixing(MY_SPACE)
    apply = lambda table, x: [sum(row[n] * x[n] for n in range(8)) for row in table]
    add = lambda x, y: [a + b for a, b in zip(x, y)]
    outside = [unit(n) for n in range(4, 8)]
    check("two steps outside my space multiply into my space",
          all(not any(doubled_product(conjugate(phi), y)[4:]) for phi, y in product(outside, repeat=2)))
    check("and the product does not change if the weak force turns both",
          all(not any(add(doubled_product(conjugate(apply(d, phi)), y),
                          doubled_product(conjugate(phi), apply(d, y))))
              for d in weak for phi, y in product(outside, repeat=2)))

    colour = automorphisms_fixing(LINE)
    off_the_line = [unit(n) for n in range(2, 8)]
    on_the_line = lambda x: x[:2]
    pairs_stay = all(
        not any(on_the_line(add(doubled_product(conjugate(apply(d, x)), y),
                                doubled_product(conjugate(x), apply(d, y)))))
        for d in colour for x, y in product(off_the_line, repeat=2))
    triples_stay = all(
        not any(on_the_line(add(add(doubled_product(apply(d, x), doubled_product(y, z)),
                                    doubled_product(x, doubled_product(apply(d, y), z))),
                                doubled_product(x, doubled_product(y, apply(d, z))))))
        for d in colour for x, y, z in product(off_the_line, repeat=3))
    check("off the line, the parts of x y and of x (y z) that lie on the line do not change if "
          "colour turns all factors", pairs_stay and triples_stay)
    counts = [forms_that_colour_leaves_alone(n) for n in (1, 2, 3)]
    check(f"these are all: {counts[0]} for one factor, {counts[1]} for two, {counts[2]} for three "
          "(two real numbers make one complex number)", counts == [0, 2, 2])
    mine, yours, neither = unit(2), unit(4), unit(6)
    check("one factor from each of mine, yours and neither leads back to the line",
          not any(doubled_product(mine, doubled_product(yours, neither))[2:]))

    pair = electric_charge()
    charges_from = {start: [charge_of(relations_from_part_to_part(start, arrival, 1)[0], pair)
                            for arrival in PARTS] for start in PARTS}
    colours = ("mine", "yours", "neither")
    lepton = charges_from["both"]
    quark_and_antiquark = [p - q for c in colours for p, q in product(charges_from[c], repeat=2)]
    three_quarks = [sum(three) for three in product(*(charges_from[c] for c in colours))]
    check("whatever comes back to the line has a whole charge: leptons, a quark with an antiquark, "
          "three quarks", all(q.denominator == 1 for q in lepton + quark_and_antiquark + three_quarks)
          and all(q.denominator == 3 for c in colours for q in charges_from[c]))


# ---------------------------------------------------------------------------
# 8. If the two ends count alike
# ---------------------------------------------------------------------------

def check_strengths():
    print("\n8. If the two ends count alike")
    size = lambda table: -sum(table[r][c] * table[c][r] for r in range(8) for c in range(8))
    y_first, y_second = hypercharge()
    phase = size(scaled(half, y_first)) + size(scaled(half, y_second))
    weak = size(third_weak_generator())
    # 1/g'^2 : 1/g^2 = phase : weak, and the squared sine is g'^2 / (g^2 + g'^2)
    squared_sine = Fraction(weak) / (weak + phase)
    check(f"the squared sine of the weak mixing angle is {squared_sine}", squared_sine == Fraction(3, 8))

    # How the strengths change with the energy if there are only the known particles, to lowest
    # order. Start: values measured at the mass of the Z boson, 91.19 GeV.
    electromagnetic, measured_sine, strong = 1 / 127.95, 0.2312, 0.118
    inverse = {"phase": 0.6 * (1 - measured_sine) / electromagnetic,
               "weak": measured_sine / electromagnetic, "strong": 1 / strong}
    change = {"phase": 41 / 10, "weak": -19 / 6, "strong": -7}

    def energy_where_equal(first, second):
        """In GeV. The inverse strengths fall by change / (2 pi) for each unit of log(energy)."""
        steps = 2 * pi * (inverse[first] - inverse[second]) / (change[first] - change[second])
        return 91.19 * exp(steps)

    at_three_eighths = energy_where_equal("phase", "weak")
    weak_is_strong = energy_where_equal("weak", "strong")
    check(f"with the known particles 3/8 is reached at about {at_three_eighths:.0e} GeV, and the weak "
          f"and the strong force are equal at about {weak_is_strong:.0e} GeV",
          12.8 < log(at_three_eighths, 10) < 13.2 and 16.8 < log(weak_is_strong, 10) < 17.2)


if __name__ == "__main__":
    check_spaces()
    check_views()
    check_agreement()
    check_parts()
    check_sixteen()
    check_mark()
    check_masses()
    check_what_comes_back()
    check_strengths()
    print("\nAll checks passed." if octonions.all_checks_passed else "\nSome checks FAILED.")
