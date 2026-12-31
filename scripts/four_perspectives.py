"""
Four perspectives: exact checks
===============================

Companion to the note "Four Perspectives". All numbers are whole numbers or fractions, so zero
means exactly zero and not a small rounding error.

The tables of the octonions and the exact linear algebra are taken from hidden_from_below.py,
which has to lie in the same folder. Nothing has to be installed. Run it with

    python3 four_perspectives.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* Perspectives are the numbers 0, 1, 2, ... A value is an even group of them: nobody, a pair, four
  of them, and so on. It is written as a frozenset.
* Two values combine to the group of all who belong to exactly one of the two, with a sign. So a
  rule for combining values is a function  rule(first, second)  that returns 1 or -1.
* A mixture of values is a dictionary {value: number}.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
import random

import hidden_from_below as octonions
from hidden_from_below import (
    COMPLEX, QUATERNIONS, REALS, automorphisms_fixing, check, conjugate, doubled_product,
    hidden_rotations, rank, unit,
)

NOBODY = frozenset()


def even_groups(number_of_perspectives):
    """All values that the perspectives have between them, small groups first."""
    return [frozenset(group) for size in range(0, number_of_perspectives + 1, 2)
            for group in combinations(range(number_of_perspectives), size)]


def pairs(number_of_perspectives):
    return [frozenset(pair) for pair in combinations(range(number_of_perspectives), 2)]


# ---------------------------------------------------------------------------
# Questions that can be asked of every rule
# ---------------------------------------------------------------------------

def grouping_is_free(rule, values):
    """(a b) c = a (b c) for all values"""
    return all(rule(a, b) * rule(a ^ b, c) == rule(b, c) * rule(a, b ^ c)
               for a, b, c in product(values, repeat=3))


def nothing_is_lost(rule, values):
    """
    The length of a product of mixtures is the product of the lengths. For a table of single values
    this is the law of the square: if a b and c d are the same up to a sign, then a d and c b are as
    well, and of the four signs an odd number is -1.
    """
    return all(rule(a, b) * rule(c, d) * rule(a, d) * rule(c, b) == -1
               for a, b, c in product(values, repeat=3) if a != c for d in [a ^ b ^ c])


def square(rule, value):
    return rule(value, value)


def can_be_exchanged(rule, first, second):
    return rule(first, second) == rule(second, first)


def silent_values(rule, values):
    """The values that can be exchanged with all others."""
    return [a for a in values if all(can_be_exchanged(rule, a, b) for b in values)]


def falls_apart(rule, values):
    """
    If a silent value c other than 1 has the square 1, then (1 + c)/2 and (1 - c)/2 divide everything
    into two halves that give nothing with each other. If there is none, the mixtures that can be
    exchanged with everything are the real or the complex numbers, and nothing divides the whole.
    """
    return any(c and square(rule, c) == 1 for c in silent_values(rule, values))


def renamed(rule, opposites):
    """The same rule if the values in the set `opposites` are given the names of their opposites."""
    sign = lambda value: -1 if value in opposites else 1
    return lambda a, b: sign(a) * sign(b) * sign(a ^ b) * rule(a, b)


def same_up_to_names(first, second, values):
    others = [value for value in values if value]
    for size in range(len(others) + 1):
        for opposites in combinations(others, size):
            trial = renamed(first, set(opposites))
            if all(trial(a, b) == second(a, b) for a, b in product(values, repeat=2)):
                return True
    return False


def multiplied(rule, x, y):
    """The product of two mixtures."""
    result = {}
    for (a, p), (b, q) in product(x.items(), y.items()):
        result[a ^ b] = result.get(a ^ b, 0) + rule(a, b) * p * q
    return {value: number for value, number in result.items() if number}


# ---------------------------------------------------------------------------
# 1. The ladder counts perspectives
# ---------------------------------------------------------------------------

# In all notes the octonions have the units 1, i, j, k, l, il, jl, kl. Here is the group that belongs
# to each of them.
ME, YOU, A, B = range(4)
GROUP_OF_UNIT = [NOBODY] + [frozenset(group) for group in (
    (A, B), (ME, A), (ME, B), (YOU, A), (YOU, B), (ME, YOU), (ME, YOU, A, B))]
UNIT_OF_GROUP = {group: number for number, group in enumerate(GROUP_OF_UNIT)}


def product_of_units(first, second):
    return doubled_product(unit(UNIT_OF_GROUP[first]), unit(UNIT_OF_GROUP[second]))


def octonion_rule(first, second):
    """The sign with which the octonions multiply the two units."""
    return sum(product_of_units(first, second))


def lines(values):
    """All sets of three values, each of which is the combination of the two others."""
    return sorted({frozenset((a, b, a ^ b)) for a, b in combinations([v for v in values if v], 2)},
                  key=lambda line: sorted(map(sorted, line)))


def rule_from_cycles(cycles):
    """The rule in which every cycle (a, b, c) multiplies like i, j, k."""
    signs = {}
    for a, b, c in cycles:
        for x, y in ((a, b), (b, c), (c, a)):
            signs[x, y], signs[y, x] = 1, -1
    return lambda x, y: 1 if not (x and y) else -1 if x == y else signs[x, y]


def lossless_rules(values):
    """
    All rules in which nothing is lost. Then every value but 1 has the square -1, and exchanging two
    of them changes the sign. What is left to choose is the direction of each line.
    """
    ordered = [tuple(line) for line in lines(values)]
    found = []
    for choice in product((False, True), repeat=len(ordered)):
        rule = rule_from_cycles([line[::-1] if reverse else line for line, reverse in zip(ordered, choice)])
        if nothing_is_lost(rule, values):
            found.append(rule)
    return 2 ** len(ordered), found


def check_ladder():
    print("\n1. The ladder counts perspectives")
    check("one, two, three and four perspectives have 1, 2, 4 and 8 values between them, five have 16",
          [len(even_groups(n)) for n in (1, 2, 3, 4, 5)] == [1, 2, 4, 8, 16])
    four = even_groups(4)
    check("the units of the octonions multiply like the groups of four perspectives: nobody, six pairs, "
          "and all four", set(GROUP_OF_UNIT) == set(four)
          and all(abs(product_of_units(a, b)[UNIT_OF_GROUP[a ^ b]]) == 1 for a, b in product(four, repeat=2)))
    check("in this rule nothing is lost, and the grouping matters",
          nothing_is_lost(octonion_rule, four) and not grouping_is_free(octonion_rule, four))
    tables = {n: lossless_rules(even_groups(n)) for n in (2, 3, 4)}
    check("rules in which nothing is lost: 1 of 1, 2 of 2 and 16 of 128 for two, three and four",
          [(len(found), tried) for tried, found in tables.values()] == [(1, 1), (2, 2), (16, 128)])
    check("up to names there is only one of them each time",
          all(same_up_to_names(found[0], rule, even_groups(n))
              for n, (_, found) in tables.items() for rule in found)
          and same_up_to_names(tables[4][1][0], octonion_rule, four))
    check("so an exchange of perspectives only changes names",
          all(same_up_to_names(octonion_rule, lambda a, b: octonion_rule(
              frozenset(order[n] for n in a), frozenset(order[n] for n in b)), four)
              for order in ((1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2))))

    # A step leads from one perspective to another. Each property that is lost speaks of as many
    # perspectives as there are: two steps lead past three of them, three steps past four.
    step = lambda n: frozenset((n, n + 1))
    check("two steps past three perspectives: the order changes the sign",
          octonion_rule(step(0), step(1)) == -octonion_rule(step(1), step(0)))
    first, second, third = step(0), step(1), step(2)
    check("three steps past four perspectives: the grouping changes the sign",
          octonion_rule(first, second) * octonion_rule(first ^ second, third)
          == -octonion_rule(second, third) * octonion_rule(first, second ^ third))


# ---------------------------------------------------------------------------
# 2. Me, you and two others
# ---------------------------------------------------------------------------

def sign_of_division(some_of_them, value):
    """
    Divide the perspectives into some of them and the rest. A pair gets the sign -1 if the division
    cuts it, and 1 if not. For larger groups the signs of the pairs in it are multiplied.
    """
    return (-1) ** len(value & frozenset(some_of_them))


def check_tetrahedron():
    print("\n2. Me, you and two others")
    four = even_groups(4)
    everyone = frozenset(range(4))
    spaces = lines(four)
    triangles = [s for s in spaces if everyone not in s]
    check("of the seven spaces four are triangles of three perspectives, and three consist of two pairs "
          "without a common member and of all four",
          len(spaces) == 7 and len(triangles) == 4
          and all(len(frozenset().union(*t)) == 3 for t in triangles)
          and all(sorted(map(len, s)) == [2, 2, 4] for s in spaces if s not in triangles))
    check("two triangles have exactly one side in common, and no side belongs to three",
          all(len(s & t) == 1 for s, t in combinations(triangles, 2))
          and all(sum(pair in t for t in triangles) == 2 for pair in pairs(4)))

    # Three spaces, every two of which share a line, but each pair a different one.
    in_pairs_only = [t for t in combinations(spaces, 3) if not frozenset.intersection(*t)]
    fourth = {}
    for three in in_pairs_only:
        shared = [s & t for s, t in combinations(three, 2)]
        fourth[three] = [s for s in spaces if s not in three
                         and len({s & t for t in three}) == 3 and not any(s & line for line in shared)]
    tetrahedra = {frozenset(three) | {rest[0]} for three, rest in fourth.items()}
    check("three spaces that share lines only in pairs: 28 choices, and each comes with exactly one fourth "
          "space that has a line of its own with each of them", len(in_pairs_only) == 28
          and all(len(rest) == 1 for rest in fourth.values()) and len(tetrahedra) == 7)

    parts = {"both": (0, 1), "mine": (2, 3), "yours": (4, 5), "neither": (6, 7)}
    named = {name: {GROUP_OF_UNIT[n] for n in units} for name, units in parts.items()}
    check("both: nobody, and the two others. mine: I with each of the others. yours: you with each of the "
          "others. neither: you and I, and all four",
          named == {"both": {NOBODY, frozenset((A, B))},
                    "mine": {frozenset((ME, A)), frozenset((ME, B))},
                    "yours": {frozenset((YOU, A)), frozenset((YOU, B))},
                    "neither": {frozenset((ME, YOU)), everyone}})

    positive = lambda some: {name for name, groups in named.items()
                             if all(sign_of_division(some, g) == 1 for g in groups)}
    negative = lambda some: {name for name, groups in named.items()
                             if all(sign_of_division(some, g) == -1 for g in groups)}
    check("the division into you and the rest tells whether something lies in my space, the division into me "
          "and the rest whether it lies in yours",
          (positive([YOU]), negative([YOU])) == ({"both", "mine"}, {"yours", "neither"})
          and (positive([ME]), negative([ME])) == ({"both", "yours"}, {"mine", "neither"}))
    check("the division into the two of us and the two others tells what has an electric charge",
          (positive([ME, YOU]), negative([ME, YOU])) == ({"both", "neither"}, {"mine", "yours"}))
    divisions = {tuple(sign_of_division(some, value) for value in four)
                 for size in range(5) for some in combinations(range(4), size)}
    check("there are eight divisions, counting the one that divides nothing, and they give eight different "
          "patterns of signs", len(divisions) == 8)
    known = [REALS, COMPLEX, QUATERNIONS, QUATERNIONS + (UNIT_OF_GROUP[frozenset((YOU, A))],)]
    check("what stays open if one, two, three or four perspectives are known: 14, 8, 3 and 0 dimensions",
          [len(automorphisms_fixing(units)) for units in known] == [14, 8, 3, 0])


# ---------------------------------------------------------------------------
# 3. Any four perspectives
# ---------------------------------------------------------------------------
# A perspective is somewhere: an octonion of length one. A step by u leads from x to u x. What does not
# change under the rotations after which a step is still a step is what the four have between them.

def inner(x, y):
    return sum(p * q for p, q in zip(x, y))


def somewhere(generator, size=8):
    """A point on the sphere of octonions of length one, with fractions as coordinates."""
    v = [Fraction(generator.randint(-4, 4), generator.randint(1, 3)) for _ in range(size - 1)]
    length = sum(entry * entry for entry in v)
    return [(length - 1) / (length + 1)] + [2 * entry / (length + 1) for entry in v] + [0] * (8 - size)


def sign_of_order(order):
    return (-1) ** sum(order[p] > order[q] for p, q in combinations(range(len(order)), 2))


def seventh_number(places):
    """The part of  x0 . ((x1 conj(x2)) x3)  that changes its sign with every exchange of two places."""
    total = 0
    for order in permutations(range(4)):
        x, y, z, w = (places[n] for n in order)
        total += sign_of_order(order) * inner(x, doubled_product(doubled_product(y, conjugate(z)), w))
    return Fraction(total) / 24


def determinant(table):
    if not table:
        return 1
    return sum((-1) ** column * table[0][column]
               * determinant([row[:column] + row[column + 1:] for row in table[1:]])
               for column in range(len(table)) if table[0][column])


def volume_squared(places):
    return determinant([[inner(x, y) for y in places] for x in places])


def direction(generator):
    """An octonion of length one at right angles to 1."""
    return [0] + somewhere(generator, 7)[:7]


def seen_from(places, viewer, generator):
    """
    Turns everything such that the viewer stands at 1. The rotation consists of two steps, first v and
    then u, and a step is still a step after it. For the viewer x they have to give u (v x) = 1. This
    is so for u = - v x, if v is at right angles to 1 and to x.
    """
    x = places[viewer]
    imaginary_part = [0] + x[1:]
    trial = direction(generator)
    along_x = inner(trial, imaginary_part) / (inner(imaginary_part, imaginary_part) or 1)
    v = [p - along_x * q for p, q in zip(trial, imaginary_part)]
    u = [-entry for entry in doubled_product(v, x)]
    # Here v is not of length one, and u is as long as v. So the result is divided by v v.
    return [[entry / inner(v, v) for entry in doubled_product(u, doubled_product(v, place))]
            for place in places]


def closing_of_the_others(places, viewer, generator):
    """The degree to which the triangle of the three others closes if all is glued by the viewer."""
    seen = seen_from(places, viewer, generator)
    assert seen[viewer] == unit(0)
    a, b, c = (seen[n] for n in range(4) if n != viewer)
    from_a_to_b, from_b_to_c = doubled_product(b, conjugate(a)), doubled_product(c, conjugate(b))
    return inner(doubled_product(from_b_to_c, from_a_to_b), doubled_product(c, conjugate(a)))


def check_any_four():
    print("\n3. Any four perspectives")
    generator = random.Random(4)
    samples = [[somewhere(generator) for _ in range(4)] for _ in range(6)]
    unchanged = True
    for places in samples:
        u, v = direction(generator), direction(generator)
        moved = [doubled_product(u, doubled_product(v, x)) for x in places]
        unchanged = unchanged and seventh_number(moved) == seventh_number(places) and all(
            inner(moved[p], moved[q]) == inner(places[p], places[q]) for p, q in combinations(range(4), 2))
    check("six numbers for the pairs and a seventh for all four do not change under these rotations",
          unchanged)
    check("the seventh changes its sign if two of the four are exchanged, and it is not always zero",
          all(seventh_number([p[1], p[0], p[2], p[3]]) == -seventh_number(p) for p in samples)
          and any(seventh_number(p) for p in samples))
    check("the triangle of three closes, as seen by the fourth, to the degree 1 - 2 (V V - s s), with the "
          "volume V and the seventh number s, whoever is the fourth",
          all(closing_of_the_others(places, viewer, generator)
              == 1 - 2 * (volume_squared(places) - seventh_number(places) ** 2)
              for places in samples[:4] for viewer in range(4)))

    # How many numbers are there? Each of the four can be moved in seven directions, and the rotations
    # account for as many of the 28 as they really move.
    rotations = hidden_rotations(REALS)                 # spans the 21 dimensions
    acting = lambda table, x: [sum(p * q for p, q in zip(row, x)) for row in table]
    moved_by_rotations = rank([sum((acting(r, x) for x in samples[0]), []) for r in rotations])
    changes = []
    for number, place in product(range(4), range(8)):
        shift = [p - inner(unit(place), samples[0][number]) * q
                 for p, q in zip(unit(place), samples[0][number])]
        shifted = lambda n: shift if n == number else samples[0][n]
        # All seven numbers are linear in each place, so this is the exact rate of change.
        row = [inner(shifted(p), samples[0][q]) if p == number else
               inner(samples[0][p], shifted(q)) if q == number else 0
               for p, q in combinations(range(4), 2)]
        changes.append(row + [seventh_number([shifted(n) for n in range(4)])])
    check("the rotations move the four in 21 of 28 dimensions, and the seven numbers are independent: there "
          "are no others", moved_by_rotations == 21 and rank(changes) == 7)
    in_one_space = [[somewhere(generator, 4) for _ in range(4)] for _ in range(6)]
    check("if the four fit into one space the seventh number is the volume, up to its sign",
          all(volume_squared(p) == seventh_number(p) ** 2 for p in in_one_space)
          and all(volume_squared(p) > seventh_number(p) ** 2 for p in samples))
    independent = [unit(0), unit(2), unit(3), unit(4)]
    check("for four that are as different as possible the volume is 1, the seventh number 0, and the "
          "triangle contradicts itself completely",
          volume_squared(independent) == 1 and seventh_number(independent) == 0
          and all(closing_of_the_others(independent, n, generator) == -1 for n in range(4)))


# ---------------------------------------------------------------------------
# 4. If the grouping is free
# ---------------------------------------------------------------------------

SAME, OPPOSITE = 1, -1


def rule_from_ways_back(way_back):
    """
    way_back says for every pair whether the way back is the same as the way there, or its opposite.
    Let x[n] be the relation from perspective 0 to n, and let every value be a product of some of them
    in order. To combine two values, the x of the second are moved to their places one by one.
    """
    between = lambda p, q: way_back[frozenset((p, q))]
    square_of = lambda n: between(0, n)
    exchange_of = lambda m, n: between(0, m) * between(0, n) * between(m, n)

    def rule(first, second):
        sign = 1
        for m, n in product(first - {0}, second - {0}):
            if m > n:
                sign *= exchange_of(m, n)
            elif m == n:
                sign *= square_of(n)
        return sign
    return rule


def all_ways_back(number_of_perspectives):
    for choice in product((SAME, OPPOSITE), repeat=len(pairs(number_of_perspectives))):
        yield dict(zip(pairs(number_of_perspectives), choice))


def relation(rule, p, q):
    """From p to q: back from p to perspective 0, and on to q. Returned as (sign, value)."""
    if p == q:
        return 1, NOBODY
    there, on = frozenset((0, p)) if p else NOBODY, frozenset((0, q)) if q else NOBODY
    return square(rule, there) * rule(there, on), there ^ on


def chained(rule, first, second):
    (sign, a), (other_sign, b) = first, second
    return sign * other_sign * rule(a, b), a ^ b


def rank_of_signs(equations):
    """The rank of equations between signs, each given as a number whose binary digits are the unknowns."""
    pivots = {}
    for equation in equations:
        while equation:
            lead = equation.bit_length()
            if lead not in pivots:
                pivots[lead] = equation
                break
            equation ^= pivots[lead]
    return len(pivots)


def rules_with_free_grouping_up_to_names(number_of_perspectives):
    """
    Counts them without using the ways back. The unknowns are the signs of all products of two values.
    Free grouping is a set of equations between them. What only changes names does not count.
    """
    values = [v for v in even_groups(number_of_perspectives) if v]
    position = {pair: n for n, pair in enumerate(product(values, repeat=2))}
    entry = lambda a, b: 1 << position[a, b] if a and b else 0
    equations = [entry(a, b) ^ entry(a ^ b, c) ^ entry(b, c) ^ entry(a, b ^ c)
                 for a, b, c in product(values, repeat=3)]
    changes_of_names = []
    for value in values:
        changed = 0
        for a, b in position:
            if [a, b, a ^ b].count(value) % 2:
                changed ^= entry(a, b)
        changes_of_names.append(changed)
    return 2 ** (len(position) - rank_of_signs(equations) - rank_of_signs(changes_of_names))


def kind_of_numbers(number_of_perspectives):
    """
    What the rule with the opposite way back for all is made of: tables of real numbers R, complex
    numbers C or quaternions H, or two copies of such a table. Only nobody and all together can be
    silent here. If all together are silent, their square decides between C and two copies. Otherwise
    it is known how to tell R from H: by whether more values have the square 1 or the square -1.
    """
    values = even_groups(number_of_perspectives)
    rule = rule_from_ways_back({pair: OPPOSITE for pair in pairs(number_of_perspectives)})
    everyone = frozenset(range(number_of_perspectives))
    all_are_silent = everyone in values and number_of_perspectives > 1 and all(
        can_be_exchanged(rule, everyone, pair) for pair in pairs(number_of_perspectives))
    if all_are_silent and square(rule, everyone) == -1:
        return "C"
    kind = "R" if sum(square(rule, value) for value in values) > 0 else "H"
    return 2 * kind if all_are_silent else kind


def check_free_grouping():
    print("\n4. If the grouping is free")
    for n in (2, 3, 4):
        values = even_groups(n)
        rules = [(way_back, rule_from_ways_back(way_back)) for way_back in all_ways_back(n)]
        check(f"{n} perspectives: for all {len(rules)} ways to say for every pair whether the way back is "
              "the same or the opposite there is a rule with free grouping",
              all(grouping_is_free(rule, values) for _, rule in rules))
        check("        in it every triangle closes, and the ways back are as they were given",
              all(chained(rule, relation(rule, p, q), relation(rule, q, r)) == relation(rule, p, r)
                  for _, rule in rules for p, q, r in product(range(n), repeat=3))
              and all(relation(rule, q, p)[0] == way_back[frozenset((p, q))] * relation(rule, p, q)[0]
                      for way_back, rule in rules for p, q in combinations(range(n), 2)))
        check("        and there are no other rules with free grouping, up to names",
              rules_with_free_grouping_up_to_names(n) == len(rules))

    alike = lambda n, way: rule_from_ways_back({pair: way for pair in pairs(n)})
    check("the same way back for all: every value has the square 1 and all can be exchanged, as for voters",
          all(square(alike(4, SAME), a) == 1 and can_be_exchanged(alike(4, SAME), a, b)
              for a, b in product(even_groups(4), repeat=2)))
    check("the opposite way back for all: nothing is lost with one, two and three perspectives, but with four "
          "and five something is",
          [nothing_is_lost(alike(n, OPPOSITE), even_groups(n)) for n in (1, 2, 3, 4, 5)]
          == [True, True, True, False, False])
    check("with three this is the rule of the quaternions",
          same_up_to_names(alike(3, OPPOSITE), lossless_rules(even_groups(3))[1][0], even_groups(3)))
    balance, expected, power = [], [], (1, 0)
    for n in range(1, 12):
        balance.append(sum(square(alike(n, OPPOSITE), value) for value in even_groups(n)))
        power = (power[0] - power[1], power[0] + power[1])                  # one more factor 1 + i
        expected.append(power[0])
    check("the number of values with the square 1, less those with the square -1, is the real part of "
          "(1 + i)^n (n up to 11)", balance == expected)
    kinds = [kind_of_numbers(n) for n in range(1, 10)]
    check("the kinds of numbers for one to nine perspectives are " + ", ".join(kinds) + ": the ninth is the "
          "first again", kinds == ["R", "C", "H", "HH", "H", "C", "R", "RR", "R"])
    check("with three and with five who are all alike the whole does not fall apart",
          not any(falls_apart(alike(n, OPPOSITE), even_groups(n)) for n in (3, 5)))


# ---------------------------------------------------------------------------
# 5. One has to stand apart
# ---------------------------------------------------------------------------

def rule_with_weights(weights):
    """
    The smooth form. Every perspective has a number k, and the relation between m and n taken twice
    gives -k[m] k[n]. Returns the product of two values as a number.
    """
    def rule(first, second):
        result = 1
        for m, n in product(first, second):
            result *= -1 if m > n else weights[n] if m == n else 1
        return result
    return rule


def seen_at_both_ends(first, second):
    """
    What is seen in "Hidden from Below", as a rule: the steps 1, i, j, k at my end and 1, i at yours.
    The pairs among the perspectives 1, 2, 3 are the steps at my end, and all four together are the
    step at yours.
    """
    at_my_end = {NOBODY: 0, frozenset((2, 3)): 1, frozenset((3, 1)): 2, frozenset((1, 2)): 3}
    everyone = frozenset(range(4))
    split = lambda value: (at_my_end[value], 0) if 0 not in value else (at_my_end[value ^ everyone], 1)
    (a, p), (b, q) = split(first), split(second)
    return sum(doubled_product(unit(a, 4), unit(b, 4))) * (-1 if p and q else 1)


def check_one_stands_apart():
    print("\n5. One has to stand apart")
    values, everyone = even_groups(4), frozenset(range(4))
    rules = [(way_back, rule_from_ways_back(way_back)) for way_back in all_ways_back(4)]
    whole = [(w, rule) for w, rule in rules if not falls_apart(rule, values)]
    check(f"of the 64 rules with free grouping {len(whole)} do not fall apart", len(whole) == 28)

    def is_complex_quaternions(rule):
        """One silent value like i, and two values a, b with a a = b b = -1 and a b = -b a."""
        silent = [c for c in silent_values(rule, values) if c]
        return (len(silent) == 1 and square(rule, silent[0]) == -1
                and any(square(rule, a) == square(rule, b) == -1 and not can_be_exchanged(rule, a, b)
                        for a, b in combinations(values, 2)))
    check("all of them are the quaternions with complex coefficients",
          all(is_complex_quaternions(rule) for _, rule in whole))

    opposite_edges = [(pair, everyone ^ pair) for pair in pairs(4)]
    undisturbed = [(w, rule) for w, rule in rules
                   if all(can_be_exchanged(rule, p, q) for p, q in opposite_edges)]
    left = [(w, rule) for w, rule in undisturbed if not falls_apart(rule, values)]
    check("relations without a common member do not notice each other in 16 of the 64 rules, and 4 of these "
          "do not fall apart", (len(undisturbed), len(left)) == (16, 4))

    def stands_apart(way_back):
        """Everybody whose way back is the same to all others, while among these it is the opposite."""
        return [n for n in range(4) if all((way_back[pair] == SAME) == (n in pair) for pair in pairs(4))]
    check("in each of the 4 one perspective stands apart, each time another one",
          sorted(stands_apart(w) for w, _ in left) == [[0], [1], [2], [3]])
    time_is_0 = next(rule for w, rule in left if stands_apart(w) == [0])
    check("this is what is seen in Hidden from Below: three steps at my end and one at yours",
          same_up_to_names(time_is_0, seen_at_both_ends, values))
    boosts = [frozenset((0, n)) for n in (1, 2, 3)]
    generator = random.Random(5)
    lengths = True
    for _ in range(50):
        t, x = generator.randint(-9, 9), [generator.randint(-9, 9) for _ in range(3)]
        there = {NOBODY: t, **dict(zip(boosts, x))}
        back = {NOBODY: t, **dict(zip(boosts, [-entry for entry in x]))}
        rest = t * t - sum(entry * entry for entry in x)
        lengths = lengths and multiplied(time_is_0, there, back) == ({NOBODY: rest} if rest else {})
    check("something is lost, and it is what moves at the speed of light: (t + x)(t - x) = t t - x x for a "
          "mixture x of the three boosts", lengths and not nothing_is_lost(time_is_0, values))

    all_alike = rule_from_ways_back({pair: OPPOSITE for pair in pairs(4)})
    halves = []
    for sign in (1, -1):
        half = {NOBODY: Fraction(1, 2), everyone: Fraction(sign, 2)}
        i, j, k = (multiplied(all_alike, half, {frozenset((0, n)): 1}) for n in (1, 2, 3))
        product_of_two = multiplied(all_alike, i, j)
        opposite = {value: -number for value, number in k.items()}
        halves.append(1 if product_of_two == k else -1 if product_of_two == opposite else 0)
    check("if all four are alike the whole falls apart into two copies of one space, which are mirror images",
          falls_apart(all_alike, values) and sorted(halves) == [-1, 1])
    two_and_two = [w for w, rule in undisturbed if falls_apart(rule, values)
                   and not can_be_exchanged(rule, frozenset((0, 1)), frozenset((1, 2)))]
    check("so do two against two, and there is no further case in which the order matters",
          len(two_and_two) == 4 and sorted(sum(way == SAME for way in w.values()) for w in two_and_two)
          == [0, 4, 4, 4])

    weights = [Fraction(n) for n in (3, -2, 5, 7)]
    smooth = rule_with_weights(weights)
    check("the smooth form: the grouping is free for weights of any size, and all four taken twice give the "
          "product of the four weights",
          all(smooth(a, b) * smooth(a ^ b, c) == smooth(b, c) * smooth(a, b ^ c)
              for a, b, c in product(values, repeat=3))
          and all(smooth(pair, pair) == -weights[min(pair)] * weights[max(pair)] for pair in pairs(4))
          and smooth(everyone, everyone) == weights[0] * weights[1] * weights[2] * weights[3])

    # The same four, once with me as the one who stands apart and once with you.
    mine, yours = (next(rule for w, rule in left if stands_apart(w) == [n]) for n in (ME, YOU))
    check("what is a rotation for the one who stands apart and a boost for another: they agree on the "
          "relation between them and on the one between the two others, and on no other pair",
          all(square(mine, pair) * square(yours, pair) == sign_of_division([ME, YOU], pair)
              for pair in pairs(4)))


if __name__ == "__main__":
    check_ladder()
    check_tetrahedron()
    check_any_four()
    check_free_grouping()
    check_one_stands_apart()
    print("\nAll checks passed." if octonions.all_checks_passed else "\nSome checks FAILED.")
