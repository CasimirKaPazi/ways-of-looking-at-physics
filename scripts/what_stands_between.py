"""
What stands between: exact checks
=================================

Companion to the note "What Stands Between". All numbers are whole numbers or fractions, or
fractions together with one square root, so zero means exactly zero and not a small rounding error.
The only exception is the last check, which puts measured constants into a formula.

The exact linear algebra is taken from hidden_from_below.py, which has to lie in the same folder.
Nothing has to be installed. Run it with

    python3 what_stands_between.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* A voter is a whole number. Its binary digits are the answers, 1 for yes and 0 for no.
* A perspective with n looks has n + 1 possibilities: along a fixed direction k of the looks say yes,
  k = 0, ..., n. How it changes when it is turned is given by three tables: COUNT (yes minus no),
  UP (one more look says yes) and DOWN (one look less).
* What stands between a perspective with n looks and one with m looks is a table with n + 1 rows and
  m + 1 columns. A turn changes it at both ends, by  T X - X T'.
* A direction is given by two complex numbers (a, b), the state of a look that says yes along it.
  A complex number is a pair of fractions, the real part and the imaginary part.
"""

from fractions import Fraction
from itertools import product
from math import comb, pi
import random

import hidden_from_below as tools
from hidden_from_below import (
    check, commutator, doubled_product, flat, identity, is_zero, plus, rank, scaled, solutions, times,
    transposed,
)


# ---------------------------------------------------------------------------
# Voters
# ---------------------------------------------------------------------------

def between_voters(p, q):
    """The questions that p and q answer differently. This is a voter again."""
    return p ^ q


def number_of_yes(voter):
    return bin(voter).count("1")


def check_voters():
    print("\nVoters")
    questions = 5
    voters = range(2 ** questions)
    each_stands_between = nothing_if_same = any_reference = like_lengths = True
    for p, q in product(voters, repeat=2):
        r = between_voters(p, q)
        each_stands_between = each_stands_between and between_voters(q, r) == p and between_voters(r, p) == q
        nothing_if_same = nothing_if_same and (r == 0) == (p == q)
        a, b, c = number_of_yes(p), number_of_yes(q), number_of_yes(r)
        like_lengths = like_lengths and (a + b + c) % 2 == 0 and max(a, b, c) <= a + b + c - max(a, b, c)
        for reference in voters:
            seen_p, seen_q = between_voters(reference, p), between_voters(reference, q)
            any_reference = any_reference and between_voters(seen_p, seen_q) == r
    check("what stands between two voters is a voter, and each of the three stands between the two others",
          each_stands_between)
    check("nothing stands between two voters exactly if they are the same", nothing_if_same)
    check("any voter can be the one from which the others are described", any_reference)
    check("the three numbers of differences have an even sum, and none is larger than the two others together",
          like_lengths)


# ---------------------------------------------------------------------------
# Same or different: which groups fit
# ---------------------------------------------------------------------------

class WithRoot:
    """Numbers a + b * root(inside), with fractions a and b."""

    def __init__(self, a, b=0, inside=5):
        self.a, self.b, self.inside = Fraction(a), Fraction(b), inside

    def __add__(self, other):
        other = other if isinstance(other, WithRoot) else WithRoot(other, 0, self.inside)
        return WithRoot(self.a + other.a, self.b + other.b, self.inside)

    __radd__ = __add__

    def __mul__(self, other):
        other = other if isinstance(other, WithRoot) else WithRoot(other, 0, self.inside)
        return WithRoot(self.a * other.a + self.inside * self.b * other.b,
                        self.a * other.b + self.b * other.a, self.inside)

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + other * -1

    def __eq__(self, other):
        other = other if isinstance(other, WithRoot) else WithRoot(other, 0, self.inside)
        return (self.a, self.b) == (other.a, other.b)

    def __hash__(self):
        return hash((self.a, self.b))


def generated_group(generators):
    """All products of the given quaternions of length one."""
    one = tuple(0 * entry + int(position == 0) for position, entry in enumerate(generators[0]))
    found, newest = {one}, [one]
    while newest:
        products = {tuple(doubled_product(list(x), list(g))) for x in newest for g in generators}
        newest = [x for x in products if x not in found]
        found.update(newest)
    return found


def trace_on_looks(looks, turn):
    """The trace of a turn, given as a quaternion of length one, on a perspective with that many looks."""
    twice_the_real_part = turn[0] * 2
    before, current = 0 * turn[0], 0 * turn[0] + 1
    for _ in range(looks):
        before, current = current, twice_the_real_part * current - before
    return current


def stays_one_whole(looks, group):
    """The mean of the squared trace is the number of parts, if all parts are of different kinds."""
    total = sum((trace_on_looks(looks, turn) * trace_on_looks(looks, turn) for turn in group),
                0 * next(iter(group))[0])
    return total == len(group)


def number_of_kinds(group):
    """A finite group has as many kinds of wholes as it has classes of turns that differ by a turn."""
    def backwards(x):
        return tuple([x[0]] + [-entry for entry in x[1:]])
    remaining, classes = set(group), 0
    while remaining:
        x = next(iter(remaining))
        remaining -= {tuple(doubled_product(doubled_product(list(g), list(x)), list(backwards(g))))
                      for g in group}
        classes += 1
    return classes


def check_same_or_different():
    print("\nSame or different")
    fits = [d for d in range(1, 200)
            if d * (d - 1) // 2 > 0 and 1 in (d * (d - 1) // 2, d * (d + 1) // 2)]
    check("two alike leave one possibility besides nothing, and nothing has one dimension: only d = 2", fits == [2])
    closes = [d for d in range(1, 200) if d * (d - 1) // 2 in (1, d)]
    check("two alike, exchanged with a sign, come to nothing or to one of the same size: only d = 2 and d = 3",
          closes == [2, 3])

    generator = random.Random(1)
    opposite_comes_out = True
    for _ in range(50):
        table = [[Fraction(generator.randint(-4, 4)) for _ in range(3)] for _ in range(3)]
        # Two alike, exchanged with a sign: the part spanned by e2 e3, e3 e1, e1 e2.
        others = [(1, 2), (2, 0), (0, 1)]
        pair_table = [[table[a][c] * table[b][d] - table[a][d] * table[b][c] for c, d in others]
                      for a, b in others]
        determinant = sum(table[0][c] * pair_table[0][c] for c in range(3))
        opposite_comes_out = (opposite_comes_out
                              and times(transposed(table), pair_table) == scaled(determinant, identity(3)))
    check("for d = 3 the pair turns like the opposite, if the determinant is 1", opposite_comes_out)

    half = Fraction(1, 2)
    root2, root5 = lambda a, b: WithRoot(a, b, 2), lambda a, b: WithRoot(a, b, 5)
    quaternion_units = generated_group([(0, 1, 0, 0), (0, 0, 1, 0)])
    tetrahedron = generated_group([(Fraction(0), Fraction(1), Fraction(0), Fraction(0)), (half,) * 4])
    cube = generated_group([(root2(0, half), root2(0, half), root2(0, 0), root2(0, 0)),
                            tuple(root2(half, 0) for _ in range(4))])
    # The golden ratio is (1 + root 5) / 2, and its inverse is (root 5 - 1) / 2.
    icosahedron = generated_group([
        (root5(Fraction(1, 4), Fraction(1, 4)), root5(Fraction(-1, 4), Fraction(1, 4)), root5(half, 0), root5(0, 0)),
        tuple(root5(half, 0) for _ in range(4))])
    check("the turns of the tetrahedron, the cube and the icosahedron: 24, 48 and 120, with a full turn "
          "counted as different from none", [len(g) for g in (tetrahedron, cube, icosahedron)] == [24, 48, 120])
    longest = [[looks for looks in range(9) if stays_one_whole(looks, g)]
               for g in (tetrahedron, cube, icosahedron)]
    check("with them 2, 3 and 5 looks are the most that stay one whole",
          longest == [list(range(most + 1)) for most in (2, 3, 5)])
    check("they have 7, 8 and 9 kinds, so the kinds run out",
          [number_of_kinds(g) for g in (tetrahedron, cube, icosahedron)] == [7, 8, 9])
    check("a group that keeps an axis does not fit: two looks do not stay one whole",
          stays_one_whole(1, quaternion_units) and not stays_one_whole(2, quaternion_units))


# ---------------------------------------------------------------------------
# Looks
# ---------------------------------------------------------------------------

def turning(looks):
    """The three tables COUNT, UP and DOWN for a perspective with that many looks."""
    size = looks + 1
    count = [[(2 * k - looks) * int(k == row) for k in range(size)] for row in range(size)]
    up = [[(looks - k) * int(row == k + 1) for k in range(size)] for row in range(size)]
    down = [[k * int(row == k - 1) for k in range(size)] for row in range(size)]
    return count, up, down


def side_by_side(first, second):
    """The table that acts with `first` on the one and with `second` on the other."""
    return [[a * b for a in row_a for b in row_b] for row_a in first for row_b in second]


def change_between(at_p, at_q):
    """The table of the map  X -> at_p X - X at_q  on what stands between p and q."""
    return plus(side_by_side(at_p, identity(len(at_q))), side_by_side(identity(len(at_p)), transposed(at_q)), -1)


def allowed(n, m, largest=None):
    """The rule of the note: how many looks can stand between n and m looks."""
    most = n + m if largest is None else min(n + m, 2 * largest - n - m)
    return list(range(abs(n - m), most + 1, 2))


def looks_between(n, m):
    """
    Finds from the turns alone which perspectives stand between n and m looks, as {looks: how often}.
    Each of them has exactly one state in which all its looks say yes. It is the one from which UP
    leads nowhere, and COUNT gives the number of looks.
    """
    count = change_between(turning(n)[0], turning(m)[0])
    up = change_between(turning(n)[1], turning(m)[1])
    size = (n + 1) * (m + 1)
    found = {}
    for looks in range(n + m + 1):
        often = size - rank(up + plus(count, identity(size), -looks))
        if often:
            found[looks] = often
    return found


def pairs_with_difference(n, m, difference):
    """In how many ways yes minus no can differ by this amount between n and m looks."""
    return sum(1 for a in range(-n, n + 1, 2) for b in range(-m, m + 1, 2) if a - b == difference)


def wholes_of_three(n, m, r):
    """In how many ways three perspectives form one whole on which no turn has any effect."""
    tables = [turning(looks) for looks in (n, m, r)]
    states = list(product(range(n + 1), range(m + 1), range(r + 1)))
    balanced = [s for s in states if 2 * sum(s) == n + m + r]
    equations = {}
    for column, state in enumerate(balanced):
        for which in range(3):
            up = tables[which][1]
            for row in range(len(up)):
                if up[row][state[which]]:
                    target = state[:which] + (row,) + state[which + 1:]
                    equations.setdefault(target, [0] * len(balanced))[column] += up[row][state[which]]
    return len(balanced) - rank(list(equations.values()))


def check_looks():
    print("\nThe least and the most")
    sizes = range(6)
    turns_fit = one_whole = True
    for looks in sizes:
        count, up, down = turning(looks)
        turns_fit = (turns_fit and commutator(up, down) == count and commutator(count, up) == scaled(2, up)
                     and commutator(count, down) == scaled(-2, down))
        same_from_everywhere = solutions(sum((change_between(t, t) for t in (count, up, down)), []),
                                         (looks + 1) ** 2)
        one_whole = one_whole and len(same_from_everywhere) == 1
    check("n looks that are all alike can be turned in three dimensions", turns_fit)
    check("they are one whole, and between two with the same number there can stand nothing, in one way", one_whole)
    check("between n and m looks there stand |n - m|, |n - m| + 2, ..., n + m, each in one way",
          all(looks_between(n, m) == {r: 1 for r in allowed(n, m)} for n in sizes for m in sizes))
    check("counting gives the same: the ways to differ by r, less the ways to differ by r + 2",
          all(pairs_with_difference(n, m, r) - pairs_with_difference(n, m, r + 2)
              == int(r in allowed(n, m)) for n in range(9) for m in range(9) for r in range(20)))
    check("the list has one entry more than the smaller of the two numbers",
          all(len(allowed(n, m)) == min(n, m) + 1 for n in range(9) for m in range(9)))
    three = range(5)
    check("three form one whole, in one way, exactly if the sum is even and none is larger than the others together",
          all(wholes_of_three(n, m, r) == int((n + m + r) % 2 == 0 and 2 * max(n, m, r) <= n + m + r)
              for n in three for m in three for r in three))
    check("voters follow the same rule",
          all({number_of_yes(between_voters(p, q)) for p in range(64) for q in range(64)
               if (number_of_yes(p), number_of_yes(q)) == (n, m)} == set(allowed(n, m))
              for n in range(4) for m in range(4) if n + m <= 6))
    check("between me (one look) and you (none) stands one look; between two of these none or two; "
          "between two with two looks none, two or four",
          [allowed(1, 0), allowed(1, 1), allowed(2, 2)] == [[1], [0, 2], [0, 2, 4]])


def check_closed_off():
    """If nothing stands between p and q, then p says nothing about q alone, which is equally open to everything."""
    open_to_everything = True
    for n, m in product(range(1, 4), repeat=2):
        at_q, at_r = turning(n), turning(m)
        count, up, down = (plus(side_by_side(a, identity(m + 1)), side_by_side(identity(n + 1), b))
                           for a, b in zip(at_q, at_r))
        # This table has the value  r (r + 2) / 2  on the part where r looks stand between the two.
        size = plus(plus(times(up, down), times(down, up)), scaled(Fraction(1, 2), times(count, count)))
        value = {r: Fraction(r * (r + 2), 2) for r in allowed(n, m)}
        everything = identity((n + 1) * (m + 1))
        for r in allowed(n, m):
            part = everything
            for other in allowed(n, m):
                if other != r:
                    part = scaled(1 / (value[r] - value[other]), times(part, plus(size, everything, -value[other])))
            # q can be anything with the same chance, and the third is in any state.
            chance = [[sum(part[a * (m + 1) + b][a * (m + 1) + c] for a in range(n + 1)) / Fraction(n + 1)
                       for c in range(m + 1)] for b in range(m + 1)]
            open_to_everything = (open_to_everything
                                  and chance == scaled(Fraction(r + 1, (n + 1) * (m + 1)), identity(m + 1)))
    check("if nothing stands between p and q, then between q and a third stand r looks with a chance in "
          "proportion to r + 1, whatever the third is like", open_to_everything)


# ---------------------------------------------------------------------------
# Directions
# ---------------------------------------------------------------------------

def c_times(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def c_plus(x, y):
    return (x[0] + y[0], x[1] + y[1])


def c_backwards(x):
    return (x[0], -x[1])


def c_power(x, exponent):
    result = (Fraction(1), Fraction(0))
    for _ in range(exponent):
        result = c_times(result, x)
    return result


def length_squared(state):
    return sum(re * re + im * im for re, im in state)


def overlap(first, second):
    """To which degree, and with which phase, two looks agree."""
    total = (Fraction(0), Fraction(0))
    for x, y in zip(first, second):
        total = c_plus(total, c_times(c_backwards(x), y))
    return total


def direction_of(state):
    """The direction in which a look in this state says yes for certain."""
    a, b = state
    mixed = c_times(c_backwards(a), b)
    size = length_squared(state)
    return (2 * mixed[0] / size, 2 * mixed[1] / size,
            (a[0] ** 2 + a[1] ** 2 - b[0] ** 2 - b[1] ** 2) / size)


def inner(u, v):
    return sum(x * y for x, y in zip(u, v))


def volume(u, v, w):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) + u[1] * (v[2] * w[0] - v[0] * w[2])
            + u[2] * (v[0] * w[1] - v[1] * w[0]))


def many_alike(state, looks):
    """The state of that many looks which all say yes in the direction of `state`."""
    a, b = state
    return [c_times(c_power(a, k), c_power(b, looks - k)) for k in range(looks + 1)]


def overlap_of_many(first, second, looks):
    total = (Fraction(0), Fraction(0))
    for k in range(looks + 1):
        term = c_times(c_backwards(first[k]), second[k])
        total = c_plus(total, (comb(looks, k) * term[0], comb(looks, k) * term[1]))
    return total


def random_state(generator):
    while True:
        state = [(Fraction(generator.randint(-4, 4)), Fraction(generator.randint(-4, 4))) for _ in range(2)]
        if length_squared(state):
            return state


def read_off(turns):
    """What is off around a triangle is seen only up to full turns, as less than half a turn either way."""
    rest = turns - (turns.numerator // turns.denominator)
    return None if rest == Fraction(1, 2) else (rest if rest < Fraction(1, 2) else rest - 1)


def check_directions():
    print("\nThe Liar in two sizes")
    generator = random.Random(2)
    half_the_area = phases_multiply = True
    for _ in range(200):
        x, y, z = (random_state(generator) for _ in range(3))
        u, v, w = direction_of(x), direction_of(y), direction_of(z)
        around = c_times(c_times(overlap(x, y), overlap(y, z)), overlap(z, x))
        size = length_squared(x) * length_squared(y) * length_squared(z)
        # The area a of the triangle has  tan(a / 2) = u.(v x w) / (1 + u.v + v.w + w.u).
        expected = (1 + inner(u, v) + inner(v, w) + inner(w, u), volume(u, v, w))
        half_the_area = half_the_area and tuple(4 * part / size for part in around) == expected
        for looks in range(5):
            many = overlap_of_many(many_alike(x, looks), many_alike(y, looks), looks)
            phases_multiply = phases_multiply and many == c_power(overlap(x, y), looks)
    check("around a triangle of directions one look is off by half the area", half_the_area)
    check("n looks that are all alike are off n times as much", phases_multiply)

    # If all looks of p and of q say yes in a direction, the least that stands between them says yes too.
    fits = True
    for n, m in product(range(5), repeat=2):
        if n >= m:
            count, up = (change_between(turning(n)[which], turning(m)[which]) for which in (0, 1))
            all_yes = [int((row, column) == (n, m)) for row in range(n + 1) for column in range(m + 1)]
            difference = sum(count[position][position] * entry for position, entry in enumerate(all_yes))
            down = change_between(turning(n)[2], turning(m)[2])
            # It has a part in the least exactly if it is not reached by going down from more looks.
            reached = rank(transposed(down))
            fits = fits and difference == n - m and rank(transposed(down) + [all_yes]) == reached + 1
    check("in a single direction two perspectives agree, also if the least stands between them", fits)

    quarter = Fraction(1, 4)
    tetrahedron = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]        # each of length root 3
    u, v, w = tetrahedron[:3]
    check("in the four directions of a tetrahedron each triangle is off by a quarter turn",
          3 + inner(u, v) + inner(v, w) + inner(w, u) == 0 and volume(u, v, w) != 0)

    print("\nWho sees an obstruction")
    seen = {left_over: [read_off(left_over * quarter)] * 4 for left_over in range(1, 6)}
    totals = {left_over: None if None in parts else sum(parts) for left_over, parts in seen.items()}
    check("there 1 look left over is seen as 1, 3 as -1, 4 as 0 and 5 as 1, and for 2 it cannot be told",
          totals == {1: 1, 2: None, 3: -1, 4: 0, 5: 1})
    enough = True
    for left_over in range(2, 40):
        directions = left_over + 3                       # two poles and the others around the equator
        triangles = 2 * directions - 4
        each = left_over * Fraction(1, 2 * (directions - 2))
        enough = enough and triangles * each == left_over and read_off(each) == each
    check("k + 3 directions are enough for k looks left over", enough)
    half_the_angle = True
    for _ in range(100):
        t, s = (Fraction(generator.randint(-9, 9), generator.randint(1, 9)) for _ in range(2))
        first, second = (((1 - r * r) / (1 + r * r), 2 * r / (1 + r * r)) for r in (t, s))
        one = (Fraction(1), Fraction(0))
        pole, a, b = [one, (0, 0)], [one, first], [one, second]
        around = c_times(c_times(overlap(pole, a), overlap(a, b)), overlap(b, pole))
        # The square of a number has twice its phase.
        angle = c_times(c_backwards(first), second)
        half_the_angle = half_the_angle and c_times(c_power(around, 2), c_backwards(angle))[1] == 0
    check("a triangle of the pole and two directions on the equator is off by half the angle between them",
          half_the_angle)
    parts_of_a_turn = 7
    possible = range(-(parts_of_a_turn // 2), parts_of_a_turn // 2 + 1)
    bound_holds = True
    for directions in (4, 5):
        triangles = 2 * directions - 4
        whole = {sum(m) // parts_of_a_turn for m in product(possible, repeat=triangles)
                 if sum(m) % parts_of_a_turn == 0}
        bound_holds = bound_holds and max(whole) == directions - 3 and min(whole) == 3 - directions
    check("with V directions at most V - 3 looks left over are seen, for V = 4 and V = 5", bound_holds)
    check("somebody from whom p has s looks and q has t looks can only tell that at least |s - t| stand between them",
          all(abs(s - t) <= r for s in range(8) for t in range(8) for r in allowed(s, t))
          and all(abs(s - t) in allowed(s, t) for s in range(8) for t in range(8)))


def check_noticing():
    """n looks notice a turn by the angle t for certain exactly if n t is at least half a turn."""
    generator = random.Random(3)
    not_certain = certain = True
    for _ in range(300):
        s = Fraction(generator.randint(1, 12), generator.randint(1, 40))
        turn = ((1 - s * s) / (1 + s * s), 2 * s / (1 + s * s))      # a turn by less than a half
        for looks in range(1, 7):
            phases = [c_power(turn, k) for k in range(looks + 1)]
            too_small = all(phase[1] > 0 for phase in phases[1:])
            if too_small:
                weights = [generator.randint(0, 5) for _ in phases]
                weights = weights if any(weights) else [1] * len(phases)
                mean = tuple(sum(w * phase[part] for w, phase in zip(weights, phases)) / Fraction(sum(weights))
                             for part in (0, 1))
                smallest = (1 + phases[-1][0]) / 2
                not_certain = not_certain and smallest > 0 and mean[0] ** 2 + mean[1] ** 2 >= smallest
            else:
                # The first phase beyond half a turn, the one before it, and 1 have a mixture that is zero.
                beyond = next(k for k in range(1, looks + 1) if phases[k][1] <= 0)
                before = phases[beyond - 1]
                weight_before, weight_beyond = -phases[beyond][1], before[1]
                if beyond == 1 or weight_before == 0:
                    weight_before, weight_beyond = Fraction(0), Fraction(1)
                rest = -(weight_before * before[0] + weight_beyond * phases[beyond][0])
                sideways = weight_before * before[1] + weight_beyond * phases[beyond][1]
                certain = certain and rest >= 0 and weight_before >= 0 and weight_beyond >= 0 and sideways == 0
    check("if n times the angle is less than half a turn, no use of n looks notices it for certain", not_certain)
    check("if it is half a turn or more, some use of n looks does", certain)


# ---------------------------------------------------------------------------
# A largest number of looks
# ---------------------------------------------------------------------------

def check_largest_number():
    print("\nA largest number")
    few_and_many = same_as_voters = perimeter = grouping_free = opposite_place = True
    for largest in range(1, 7):
        numbers = range(largest + 1)
        found = {}
        for p, q in product(range(2 ** largest), repeat=2):
            found.setdefault((number_of_yes(p), number_of_yes(q)), set()).add(number_of_yes(between_voters(p, q)))
        for n, m in product(numbers, repeat=2):
            rule = allowed(n, m, largest)
            same_as_voters = same_as_voters and found[n, m] == set(rule)
            few_and_many = few_and_many and rule == allowed(largest - n, largest - m, largest)
            perimeter = perimeter and rule == [r for r in allowed(n, m) if n + m + r <= 2 * largest]
            for other in numbers:
                one_way = sorted(r for s in allowed(n, m, largest) for r in allowed(s, other, largest))
                other_way = sorted(r for s in allowed(m, other, largest) for r in allowed(n, s, largest))
                grouping_free = grouping_free and one_way == other_way
        opposite_place = opposite_place and all(allowed(largest, n, largest) == [largest - n] for n in numbers)
    check("voters with k questions: between n and m there are |n - m| up to n + m or 2k - n - m, "
          "whichever is less", same_as_voters)
    check("this is the rule without a largest number, for triangles with n + m + r at most 2k", perimeter)
    check("the grouping stays free", grouping_free)
    check("it stays the same if every n is replaced by k - n", few_and_many)
    check("from the opposite place n looks are k - n looks", opposite_place)

    runs_out = {}
    for size_of_one_look in range(1, 12):
        sizes = [1, size_of_one_look]
        while len(sizes) < 40:
            sizes.append(size_of_one_look * sizes[-1] - sizes[-2])
        runs_out[size_of_one_look] = sizes.index(0) - 1 if 0 in sizes else None
    check("if one look has a whole number of dimensions, there is no largest number k except k = 1",
          runs_out == {d: (1 if d == 1 else None) for d in range(1, 12)})


# ---------------------------------------------------------------------------
# The Planck scale
# ---------------------------------------------------------------------------

def check_planck():
    print("\nThe Planck scale")
    generator = random.Random(4)
    line, surface = True, True
    for _ in range(50):
        gravity, action, light, mass, looks, time = (Fraction(generator.randint(1, 9), generator.randint(1, 9))
                                                     for _ in range(6))
        # All angles and phases are in units of pi.
        # Two dimensions of space: the missing angle is 8 pi G m / c^2, and the path is counted in looks.
        missing = 8 * gravity * mass / light ** 2
        length_of_a_look = 4 * gravity * action / light ** 3                             # in units of pi
        time_taken = looks * length_of_a_look / light                                    # in units of pi
        clock = mass * light ** 2 * time_taken / action
        line = line and looks * missing / 2 == clock
        # Three dimensions: area times missing angle adds up to 4 pi G m t / c.
        area_times_angle = 4 * gravity * mass * time / light                             # in units of pi
        area_of_a_look = 2 * gravity * action / light ** 3                               # in units of pi
        surface = surface and area_times_angle / area_of_a_look / 2 == mass * light ** 2 * time / action
    check("two dimensions of space: with 4 pi Planck lengths for a look, half the missing angle for each look "
          "is the turn of the clock", line)
    check("three dimensions: with 2 pi Planck areas for a look it is the same", surface)

    speed_of_light, planck_h = 299792458.0, 6.62607015e-34
    gravity, electron = 6.67430e-11, 9.1093837e-31
    reduced = planck_h / (2 * pi)
    quarter_turn = (pi / 2) * reduced / (electron * speed_of_light ** 2)
    planck_time = (reduced * gravity / speed_of_light ** 5) ** 0.5
    check(f"a quarter turn of the clock of an electron takes {quarter_turn:.1e} seconds, "
          f"which is {quarter_turn / planck_time:.0e} Planck times",
          2.0e-21 < quarter_turn < 2.1e-21 and 1e22 < quarter_turn / planck_time < 1e23)


if __name__ == "__main__":
    check_voters()
    check_same_or_different()
    check_looks()
    check_closed_off()
    check_directions()
    check_noticing()
    check_largest_number()
    check_planck()
    print("\nAll checks passed." if tools.all_checks_passed else "\nSome checks FAILED.")
